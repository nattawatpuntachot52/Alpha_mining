"""Margin Guardian: Automated Options -> Futures / Portfolio Margin collateral top-up."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
import threading
import time
from typing import Any

from .exchange_client import BinanceUmClient
from .ledger import Z1Ledger


@dataclass
class MarginGuardianConfig:
    enabled: bool = False
    dry_run: bool = True
    asset: str = "USDT"
    min_unimmr: float = 2.50
    min_available_usd: float = 100.0
    transfer_amount_usd: float = 100.0
    option_reserve_usd: float = 50.0
    max_daily_transfer_usd: float = 500.0
    cooldown_sec: float = 300.0

    def __post_init__(self) -> None:
        self.enabled = bool(self.enabled)
        self.dry_run = bool(self.dry_run)
        self.asset = str(self.asset or "USDT").strip().upper()
        if self.asset not in {"USDT", "USDC"}:
            raise ValueError(f"Unsupported guardian asset {self.asset!r}; use USDT or USDC")
        for fn in (
            "min_unimmr",
            "min_available_usd",
            "transfer_amount_usd",
            "option_reserve_usd",
            "max_daily_transfer_usd",
            "cooldown_sec",
        ):
            v = float(getattr(self, fn))
            if not math.isfinite(v) or v < 0.0:
                raise ValueError(f"{fn} must be finite and >= 0")
            setattr(self, fn, v)
        if self.transfer_amount_usd < 1.0:
            raise ValueError("transfer_amount_usd must be >= 1.0")
        if self.max_daily_transfer_usd < self.transfer_amount_usd:
            raise ValueError("max_daily_transfer_usd must be >= transfer_amount_usd")
        if self.cooldown_sec < 10.0:
            raise ValueError("cooldown_sec must be >= 10 seconds")

    def to_dict(self) -> dict[str, Any]:
        return {
            "enabled": self.enabled,
            "dry_run": self.dry_run,
            "asset": self.asset,
            "min_unimmr": self.min_unimmr,
            "min_available_usd": self.min_available_usd,
            "transfer_amount_usd": self.transfer_amount_usd,
            "option_reserve_usd": self.option_reserve_usd,
            "max_daily_transfer_usd": self.max_daily_transfer_usd,
            "cooldown_sec": self.cooldown_sec,
        }

    @classmethod
    def from_dict(cls, raw: dict[str, Any] | None) -> MarginGuardianConfig:
        if not isinstance(raw, dict):
            return cls()
        return cls(
            enabled=bool(raw.get("enabled", False)),
            dry_run=bool(raw.get("dry_run", True)),
            asset=str(raw.get("asset", "USDT")),
            min_unimmr=float(raw.get("min_unimmr", 2.50)),
            min_available_usd=float(raw.get("min_available_usd", 100.0)),
            transfer_amount_usd=float(raw.get("transfer_amount_usd", 100.0)),
            option_reserve_usd=float(raw.get("option_reserve_usd", 50.0)),
            max_daily_transfer_usd=float(raw.get("max_daily_transfer_usd", 500.0)),
            cooldown_sec=float(raw.get("cooldown_sec", 300.0)),
        )


class MarginGuardian:
    """Monitors Futures/PM margin health and safely transfers collateral from Binance Options wallet."""

    def __init__(self, *, client: BinanceUmClient, ledger: Z1Ledger) -> None:
        self.client = client
        self.ledger = ledger
        self._lock = threading.RLock()
        self.config = self._load_config()
        self._last_auto_mono: float | None = None
        self._last_opt_poll_mono: float | None = None
        self._option_balance: dict[str, Any] = {"asset": self.config.asset, "available": None, "equity": None, "error": ""}
        self._last_status: str = "IDLE"

    def _load_config(self) -> MarginGuardianConfig:
        raw = self.ledger.get_meta("guardian_config", "")
        if not raw:
            return MarginGuardianConfig()
        try:
            return MarginGuardianConfig.from_dict(json.loads(raw))
        except Exception:
            return MarginGuardianConfig()

    def update_config(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            merged = {**self.config.to_dict(), **payload}
            cfg = MarginGuardianConfig.from_dict(merged)
            self.config = cfg
            self.ledger.set_meta("guardian_config", json.dumps(cfg.to_dict()))
            mode = "DRY_RUN" if cfg.dry_run else "LIVE"
            state = "ENABLED" if cfg.enabled else "DISABLED"
            self.ledger.log_event(
                "GUARDIAN_CONFIG",
                f"Margin Guardian {state} ({mode}): asset={cfg.asset}, min_uniMMR={cfg.min_unimmr:.2f}, min_avail=${cfg.min_available_usd:.0f}, topup=${cfg.transfer_amount_usd:.0f}, daily_cap=${cfg.max_daily_transfer_usd:.0f}",
            )
            self._last_opt_poll_mono = None
            return self.snapshot()

    def refresh_options_balance(self, *, force: bool = False) -> dict[str, Any]:
        with self._lock:
            now = time.monotonic()
            if not force and self._last_opt_poll_mono is not None and (now - self._last_opt_poll_mono) < 20.0:
                return dict(self._option_balance)
            self._last_opt_poll_mono = now
            try:
                bal = self.client.fetch_options_balance(self.config.asset)
                self._option_balance = {**bal, "error": ""}
            except Exception as exc:  # noqa: BLE001
                self._option_balance = {
                    "asset": self.config.asset,
                    "available": None,
                    "equity": None,
                    "error": str(exc)[:180],
                }
            return dict(self._option_balance)

    def _get_pending_spot(self) -> dict[str, Any] | None:
        raw = self.ledger.get_meta("guardian_pending_spot", "")
        if not raw:
            return None
        try:
            d = json.loads(raw)
            return d if isinstance(d, dict) and float(d.get("amount", 0.0)) > 0 else None
        except Exception:
            return None

    def _set_pending_spot(self, data: dict[str, Any] | None) -> None:
        self.ledger.set_meta("guardian_pending_spot", json.dumps(data) if data else "")

    def evaluate_and_act(
        self,
        account: dict[str, Any],
        *,
        force_manual: bool = False,
        manual_amount: float | None = None,
    ) -> dict[str, Any]:
        """Evaluate margin health and execute (or simulate) Option -> Futures/PM collateral top-up."""
        with self._lock:
            cfg = self.config
            uni_mmr = float(account.get("uni_mmr") or 0.0)
            avail = float(account.get("available_balance") or 0.0)

            # 1. Resume incomplete 2-hop Spot -> PM transfer before doing anything else
            pending = self._get_pending_spot()
            if pending is not None and not cfg.dry_run:
                try:
                    res = self.client.transfer_option_to_futures(
                        asset=str(pending["asset"]),
                        amount=float(pending["amount"]),
                        resume_from_spot=True,
                    )
                    self._set_pending_spot(None)
                    self.ledger.record_guardian_transfer(
                        mode="LIVE",
                        route=res["route"],
                        asset=res["asset"],
                        amount=res["amount"],
                        trigger_reason="RESUME_HOP2_FROM_SPOT",
                        uni_mmr=uni_mmr,
                        available_before=avail,
                        tran_id_1=str(pending.get("tran_id_1") or ""),
                        tran_id_2=res["tran_id_2"],
                        status="OK",
                    )
                    self.ledger.log_event(
                        "GUARDIAN_HOP2_RESUMED",
                        f"Resumed Spot->PM transfer of {res['amount']:.2f} {res['asset']} (tranId={res['tran_id_2']})",
                    )
                    self._last_status = f"RESUMED +{res['amount']:.2f} {res['asset']}"
                    return {"action": "RESUMED_HOP2", **res}
                except Exception as exc:  # noqa: BLE001
                    self._last_status = f"HOP2_RETRY_ERR: {str(exc)[:100]}"
                    return {"action": "ERROR", "error": str(exc)}

            # 2. Check trigger conditions
            if force_manual:
                trigger_reason = "MANUAL_TOPUP"
            else:
                if not cfg.enabled:
                    self._last_status = "DISABLED"
                    return {"action": "DISABLED"}
                reasons: list[str] = []
                if cfg.min_unimmr > 0 and 0.0 < uni_mmr < cfg.min_unimmr:
                    reasons.append(f"uniMMR {uni_mmr:.2f} < {cfg.min_unimmr:.2f}")
                if cfg.min_available_usd > 0 and avail < cfg.min_available_usd:
                    reasons.append(f"avail ${avail:.2f} < ${cfg.min_available_usd:.2f}")
                if not reasons:
                    self._last_status = "HEALTHY"
                    return {"action": "HEALTHY"}
                now_mono = time.monotonic()
                if self._last_auto_mono is not None and (now_mono - self._last_auto_mono) < cfg.cooldown_sec:
                    rem = int(cfg.cooldown_sec - (now_mono - self._last_auto_mono))
                    self._last_status = f"COOLDOWN ({rem}s)"
                    return {"action": "COOLDOWN", "remaining_sec": rem}
                trigger_reason = " & ".join(reasons)

            # 3. Check persistent daily transfer cap (UTC day)
            today_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            used_today = self.ledger.guardian_daily_total_usd(today_utc)
            remaining_daily = max(0.0, cfg.max_daily_transfer_usd - used_today)
            if remaining_daily < 1.0:
                self._last_status = f"DAILY_CAP_REACHED (${used_today:.0f}/${cfg.max_daily_transfer_usd:.0f})"
                self.ledger.log_event("GUARDIAN_DAILY_CAP", f"Skipped top-up ({trigger_reason}): daily cap reached", level="WARN")
                return {"action": "DAILY_CAP_REACHED", "used_today": used_today}

            # 4. Read live Options wallet available balance
            opt = self.refresh_options_balance(force=True)
            if opt.get("error") or opt.get("available") is None:
                err_msg = opt.get("error") or "Unable to read Options balance"
                self._last_status = f"OPT_READ_ERR: {err_msg[:90]}"
                self.ledger.log_event("GUARDIAN_OPT_ERR", f"Cannot read Options wallet: {err_msg}", level="WARN")
                return {"action": "OPT_READ_ERR", "error": err_msg}

            opt_avail = float(opt["available"])
            transferable_opt = max(0.0, opt_avail - cfg.option_reserve_usd)
            req_amt = float(manual_amount if manual_amount is not None else cfg.transfer_amount_usd)
            actual_amt = math.floor(min(req_amt, remaining_daily, transferable_opt) * 100.0) / 100.0
            if actual_amt < 1.0:
                self._last_status = f"OPT_LOW_BAL (avail ${opt_avail:.2f}, reserve ${cfg.option_reserve_usd:.0f})"
                self.ledger.log_event("GUARDIAN_OPT_LOW", f"Skipped top-up ({trigger_reason}): {self._last_status}", level="WARN")
                return {"action": "OPT_LOW_BAL", "option_available": opt_avail}

            route = "OPTION->MAIN->PORTFOLIO_MARGIN" if self.client.account_type == "PORTFOLIO_MARGIN" else "OPTION->UMFUTURE"
            if not force_manual:
                self._last_auto_mono = time.monotonic()

            # 5. Execute DRY_RUN or LIVE Universal Transfer
            if cfg.dry_run:
                self.ledger.record_guardian_transfer(
                    mode="DRY_RUN",
                    route=route,
                    asset=cfg.asset,
                    amount=actual_amt,
                    trigger_reason=trigger_reason,
                    uni_mmr=uni_mmr,
                    available_before=avail,
                    status="SIMULATED",
                )
                self.ledger.log_event(
                    "GUARDIAN_DRY_RUN",
                    f"[DRY-RUN] Would transfer {actual_amt:.2f} {cfg.asset} via {route} (reason: {trigger_reason})",
                    level="WARN",
                )
                self._last_status = f"DRY_RUN +{actual_amt:.2f} {cfg.asset}"
                return {"action": "DRY_RUN", "amount": actual_amt, "asset": cfg.asset, "route": route, "reason": trigger_reason}

            try:
                res = self.client.transfer_option_to_futures(asset=cfg.asset, amount=actual_amt)
                self.ledger.record_guardian_transfer(
                    mode="LIVE",
                    route=res["route"],
                    asset=res["asset"],
                    amount=res["amount"],
                    trigger_reason=trigger_reason,
                    uni_mmr=uni_mmr,
                    available_before=avail,
                    tran_id_1=res["tran_id_1"],
                    tran_id_2=res["tran_id_2"],
                    status="OK",
                )
                self.ledger.log_event(
                    "GUARDIAN_TRANSFER_OK",
                    f"Transferred {res['amount']:.2f} {res['asset']} via {res['route']} (reason: {trigger_reason})",
                )
                self._last_status = f"LIVE +{res['amount']:.2f} {res['asset']}"
                return {"action": "TRANSFERRED", **res, "reason": trigger_reason}
            except Exception as exc:  # noqa: BLE001
                hop1_id = str(getattr(exc, "hop1_tran_id", "") or "")
                if hop1_id:
                    self._set_pending_spot({"asset": cfg.asset, "amount": actual_amt, "tran_id_1": hop1_id})
                self.ledger.record_guardian_transfer(
                    mode="LIVE",
                    route=route,
                    asset=cfg.asset,
                    amount=actual_amt,
                    trigger_reason=trigger_reason,
                    uni_mmr=uni_mmr,
                    available_before=avail,
                    tran_id_1=hop1_id,
                    status="HOP2_PENDING" if hop1_id else "ERROR",
                    error=str(exc)[:200],
                )
                self.ledger.log_event("GUARDIAN_TRANSFER_ERR", f"Transfer failed: {exc}", level="ERROR")
                self._last_status = f"ERROR: {str(exc)[:100]}"
                return {"action": "ERROR", "error": str(exc)}

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            today_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            return {
                "config": self.config.to_dict(),
                "option_balance": dict(self._option_balance),
                "used_today_usd": round(self.ledger.guardian_daily_total_usd(today_utc), 2),
                "pending_spot": self._get_pending_spot(),
                "last_status": self._last_status,
                "transfers": self.ledger.list_guardian_transfers(limit=25),
            }
