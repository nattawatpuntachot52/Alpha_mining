"""Isolated per-model storage, catalog, and Top-9 Cashflow->DD Ranking Board for daily Beta Mining.

Layout (`beta_mining/` under repository root):
- `catalog.json`                       Master index (`model_id -> folder, latest_run, trial_number`)
- `ranking_top9.json`                  Cumulative Top-N leaderboard (`realized_net_pnl` DESC, `max_drawdown_pct` ASC)
- `models/<model_id>/spec.json`        Immutable strategy/grid/signal specification & hypothesis
- `models/<model_id>/signal.py`        Optional standalone custom `build_signal(params)` plugin
- `models/<model_id>/latest_metrics.json` Latest backtest summary + crash stress metrics
- `models/<model_id>/runs/<run_id>.json`  Immutable full run audit record (pinned config SHA-256)
- `daily/<YYYY-MM-DD>/batch.json`      Daily batch (e.g., 5 models) side-by-side comparison
- `daily/<YYYY-MM-DD>/daily_summary.md` Concise Thai/English executive summary
- `daily/<YYYY-MM-DD>/dashboard.html`  Self-contained interactive HTML dashboard
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import re
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Sequence

from ..strategy.lgb154 import SignalProvider, create_signal_provider
from .backtest_lgb154 import BacktestResult, compute_beta_and_corr

SCHEMA_VERSION = "1.0"
DEFAULT_MAX_DD_GATE_PCT = 40.0
DEFAULT_MIN_ACTIVE_TRADING_PCT = 70.0
DEFAULT_TOP_N = 9
_MODEL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sha256_json(payload: Any) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return f"sha256:{hashlib.sha256(raw).hexdigest()}"


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def _atomic_write_json(path: Path, payload: Any) -> None:
    _atomic_write_text(path, json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def validate_model_id(model_id: str) -> str:
    if not isinstance(model_id, str) or not _MODEL_ID_RE.fullmatch(model_id):
        raise ValueError(
            f"invalid model_id {model_id!r}: must match ^[a-z0-9][a-z0-9_-]{{0,63}}$"
        )
    return model_id


def validate_date_str(date_str: str) -> str:
    if not isinstance(date_str, str) or not _DATE_RE.fullmatch(date_str):
        raise ValueError(f"invalid date {date_str!r}: expected YYYY-MM-DD")
    try:
        date.fromisoformat(date_str)
    except ValueError as exc:
        raise ValueError(f"invalid calendar date {date_str!r}: expected valid YYYY-MM-DD") from exc
    return date_str


@dataclass(frozen=True)
class LoadedBetaModel:
    """Self-contained view of one isolated beta model folder."""

    model_id: str
    model_dir: Path
    spec: dict[str, Any]
    latest_metrics: dict[str, Any]
    run_files: tuple[Path, ...]
    has_custom_signal_py: bool


class BetaModelStore:
    """Easy-access SDK for isolated per-model Beta Mining storage & Top-9 Cashflow->DD ranking."""

    def __init__(self, root_dir: Path) -> None:
        self.root_dir = root_dir.resolve()
        self.models_dir = self.root_dir / "models"
        self.daily_dir = self.root_dir / "daily"
        self.catalog_path = self.root_dir / "catalog.json"
        self.ranking_path = self.root_dir / "ranking_top9.json"
        self.daily_index_path = self.daily_dir / "index.json"
        self.portal_index_path = self.root_dir / "index.html"

    def _model_dir(self, model_id: str) -> Path:
        mid = validate_model_id(model_id)
        candidate = (self.models_dir / mid).resolve()
        try:
            candidate.relative_to(self.models_dir.resolve())
        except ValueError as exc:
            raise ValueError(f"model_id escapes models directory: {model_id!r}") from exc
        return candidate

    def ensure_initialized(self) -> None:
        self.models_dir.mkdir(parents=True, exist_ok=True)
        self.daily_dir.mkdir(parents=True, exist_ok=True)
        if not self.catalog_path.is_file():
            _atomic_write_json(
                self.catalog_path,
                {
                    "schema_version": SCHEMA_VERSION,
                    "updated_at_utc": _now_utc_iso(),
                    "total_trials": 0,
                    "models": {},
                },
            )

    def load_catalog(self) -> dict[str, Any]:
        if not self.catalog_path.is_file():
            return {
                "schema_version": SCHEMA_VERSION,
                "updated_at_utc": _now_utc_iso(),
                "total_trials": 0,
                "models": {},
            }
        return json.loads(self.catalog_path.read_text(encoding="utf-8"))

    def increment_trials(self, delta: int = 1) -> int:
        """Increment honest multiple-testing total_trials counter (e.g. failed pass-quota attempt)."""
        self.ensure_initialized()
        cat = self.load_catalog()
        cat["total_trials"] = int(cat.get("total_trials", 0)) + int(delta)
        cat["updated_at_utc"] = _now_utc_iso()
        _atomic_write_json(self.catalog_path, cat)
        return int(cat["total_trials"])

    def record_model_run(
        self,
        *,
        model_id: str,
        batch_date: str,
        signal_spec: str,
        result: BacktestResult,
        crash_result: BacktestResult | None = None,
        hypothesis: str = "",
        tags: Sequence[str] = (),
        evidence_status: str = "reproducible",
        config_snapshot: dict[str, Any] | None = None,
        run_id: str | None = None,
        recorded_at_utc: str | None = None,
        round_no: int | None = None,
        quanta: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Persist one model's spec, latest metrics, and immutable run record into its isolated folder."""
        self.ensure_initialized()
        mid = validate_model_id(model_id)
        bdate = validate_date_str(batch_date)
        ts = recorded_at_utc or _now_utc_iso()
        mdir = self._model_dir(mid)
        runs_dir = mdir / "runs"
        runs_dir.mkdir(parents=True, exist_ok=True)

        catalog = self.load_catalog()
        existing_entry = (catalog.get("models") or {}).get(mid)
        if existing_entry and isinstance(existing_entry.get("trial_number"), int):
            trial_num = int(existing_entry["trial_number"])
        else:
            trial_num = int(catalog.get("total_trials", 0)) + 1
            catalog["total_trials"] = trial_num

        summary = result.summary_dict()
        realized_cf = float(result.realized_net_pnl)
        init_cap = float(result.initial_capital)
        cashflow_pct = (realized_cf / init_cap * 100.0) if init_cap > 0.0 else 0.0
        cashflow_per_30d = (realized_cf / max(result.days_covered, 1.0)) * 30.0
        max_dd_pct = float(result.max_drawdown_pct)
        cf_dd_ratio = (cashflow_pct / max_dd_pct) if max_dd_pct > 1e-9 else 0.0

        spec_payload: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "model_id": mid,
            "trial_number": trial_num,
            "category": "beta",
            "signal_spec": signal_spec,
            "signal_name": result.signal_name,
            "symbol": result.symbol,
            "product_type": result.product_type,
            "settlement_unit": result.settlement_unit,
            "zone_high": result.zone_high,
            "zone_low": result.zone_low,
            "spacing_pct": result.spacing_pct,
            "spacing_spec": getattr(result, "spacing_spec", f"fixed_{result.spacing_pct:g}"),
            "spacing_mode": getattr(result, "spacing_mode", "fixed_pct"),
            "tp_mode_label": getattr(result, "tp_mode_label", "legacy_ppc"),
            "size_spec": getattr(result, "size_spec", "size_fixed_0.01"),
            "size_mode": getattr(result, "size_mode", "fixed_qty"),
            "grid_levels_count": result.grid_levels_count,
            "initial_capital": result.initial_capital,
            "fill_mode": result.fill_mode,
            "hypothesis": hypothesis.strip() or f"Evaluate pluggable signal {signal_spec!r} on LGB154 grid.",
            "tags": sorted({str(t).strip() for t in tags if str(t).strip()}),
            "evidence_status": evidence_status,
            "config_snapshot": config_snapshot or {},
            "created_batch_date": (existing_entry or {}).get("created_batch_date", bdate),
            "updated_at_utc": ts,
        }
        if quanta is not None:
            spec_payload["quanta"] = quanta
        spec_sha = _sha256_json(spec_payload)
        spec_payload["spec_sha256"] = spec_sha

        existing_runs = sorted(p.stem for p in runs_dir.glob("*.json"))
        resolved_run_id = run_id or f"{bdate}_run{len(existing_runs) + 1:02d}"

        crash_summary = crash_result.summary_dict() if crash_result is not None else None
        metrics_payload: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "model_id": mid,
            "trial_number": trial_num,
            "run_id": resolved_run_id,
            "batch_date": bdate,
            "recorded_at_utc": ts,
            "signal_spec": signal_spec,
            "signal_name": result.signal_name,
            "evidence_status": evidence_status,
            "spec_sha256": spec_sha,
            # Core ranking & dashboard fields
            "cashflow_net_usd": round(realized_cf, 6),
            "cashflow_pct": round(cashflow_pct, 4),
            "cashflow_per_30d_usd": round(cashflow_per_30d, 4),
            "max_drawdown_pct": round(max_dd_pct, 4),
            "max_drawdown_abs": round(float(result.max_drawdown_abs), 6),
            "cashflow_to_dd_ratio": round(cf_dd_ratio, 4),
            "would_liquidate": bool(result.would_liquidate),
            "liquidation_bar_utc": result.liquidation_bar_utc,
            # Full MTM & operational metrics
            "mtm_return_pct": round(float(result.total_mtm_return_pct), 4),
            "mtm_pnl_usd": round(float(result.total_mtm_pnl), 6),
            "unrealized_end_usd": round(float(result.unrealized_pnl_end), 6),
            "worst_unrealized_usd": round(float(result.worst_unrealized_pnl), 6),
            "total_fees_paid": round(float(result.total_fees_paid), 6),
            "total_funding_pnl": round(float(result.total_funding_pnl), 6),
            "sharpe_daily_ann": round(float(result.sharpe_daily_ann), 4),
            "sortino_daily_ann": round(float(result.sortino_daily_ann), 4),
            "calmar_ratio": round(float(result.calmar_ratio), 4),
            "buy_fills": int(result.buy_fills),
            "sell_fills": int(result.sell_fills),
            "closed_trades_count": int(result.closed_trades_count),
            "win_rate_pct": round(float(result.win_rate_pct), 2),
            "avg_hold_minutes": round(float(result.avg_hold_minutes), 2),
            "max_open_qty": round(float(result.max_open_qty), 6),
            "ending_open_qty": round(float(result.ending_open_qty), 6),
            "max_open_notional": round(float(result.max_open_notional), 2),
            "buy_volume_eth": round(float(result.buy_volume_eth), 6),
            "sell_volume_eth": round(float(result.sell_volume_eth), 6),
            "turnover_usd": round(float(result.turnover_usd), 2),
            "max_utilization_pct": round(float(result.max_utilization_pct), 2),
            "avg_weekly_cf_usd": round(float(result.avg_weekly_cf_usd), 4),
            "weekly_count": int(result.weekly_count),
            "weekly_positive_cf_pct": round(float(getattr(result, "weekly_positive_cf_pct", 0.0)), 2),
            "active_trading_pct": round(
                float(getattr(result, "active_trading_pct", getattr(result, "weekly_positive_cf_pct", 0.0))), 2
            ),
            "weekly_median_cf_usd": round(float(getattr(result, "weekly_median_cf_usd", 0.0)), 4),
            "weekly_cv": round(float(getattr(result, "weekly_cv", 0.0)), 4),
            "weekly_top5_tail_pct": round(float(getattr(result, "weekly_top5_tail_pct", 0.0)), 2),
            "total_volume_eth": round(
                float(
                    getattr(
                        result,
                        "total_volume_eth",
                        float(getattr(result, "buy_volume_eth", 0.0)) + float(getattr(result, "sell_volume_eth", 0.0)),
                    )
                ),
                4,
            ),
            "profit_factor": round(float(getattr(result, "profit_factor", 0.0)), 3),
            "ann_vol_pct": round(float(getattr(result, "ann_vol_pct", 0.0)), 2),
            "ulcer_index_pct": round(float(getattr(result, "ulcer_index_pct", 0.0)), 2),
            "equity_r2": round(float(getattr(result, "equity_r2", 0.0)), 3),
            "spacing_spec": str(getattr(result, "spacing_spec", f"fixed_{result.spacing_pct:g}")),
            "spacing_mode": str(getattr(result, "spacing_mode", "fixed_pct")),
            "effective_spacing_min_pct": round(float(getattr(result, "effective_spacing_min_pct", result.spacing_pct)), 4),
            "effective_spacing_avg_pct": round(float(getattr(result, "effective_spacing_avg_pct", result.spacing_pct)), 4),
            "effective_spacing_max_pct": round(float(getattr(result, "effective_spacing_max_pct", result.spacing_pct)), 4),
            "tp_mode_label": str(getattr(result, "tp_mode_label", "legacy_ppc")),
            "size_spec": str(getattr(result, "size_spec", "size_fixed_0.01")),
            "size_mode": str(getattr(result, "size_mode", "fixed_qty")),
            "effective_size_min_qty": round(float(getattr(result, "effective_size_min_qty", 0.01)), 6),
            "effective_size_avg_qty": round(float(getattr(result, "effective_size_avg_qty", 0.01)), 6),
            "effective_size_max_qty": round(float(getattr(result, "effective_size_max_qty", 0.01)), 6),
            "beta_to_eth": round(float(result.beta_to_eth), 4),
            "corr_to_eth": round(float(result.corr_to_eth), 4),
            "window_start_utc": result.start_utc,
            "window_end_utc": result.end_utc,
            "days_covered": float(result.days_covered),
            "bar_count": int(result.bar_count),
            "zone_high": float(result.zone_high),
            "zone_low": float(result.zone_low),
            "spacing_pct": float(result.spacing_pct),
            "initial_capital": float(result.initial_capital),
            "fill_mode": result.fill_mode,
            "symbol": result.symbol,
            "product_type": result.product_type,
            "settlement_unit": result.settlement_unit,
            "round_no": int(round_no) if round_no is not None else None,
            "crash_stress": (
                {
                    "window_start_utc": crash_summary["start_utc"],
                    "window_end_utc": crash_summary["end_utc"],
                    "zone_high": crash_summary["zone_high"],
                    "zone_low": crash_summary["zone_low"],
                    "mtm_return_pct": crash_summary["total_mtm_return_pct"],
                    "max_drawdown_pct": crash_summary["max_drawdown_pct"],
                    "max_drawdown_abs": crash_summary["max_drawdown_abs"],
                    "cashflow_net_usd": crash_summary["realized_net_pnl"],
                    "ending_open_qty": crash_summary["ending_open_qty"],
                    "would_liquidate": crash_summary["would_liquidate"],
                    "closed_trades_count": crash_summary["closed_trades_count"],
                }
                if crash_summary is not None
                else None
            ),
        }

        if quanta is not None:
            metrics_payload["quanta"] = quanta
        run_record = {
            "schema_version": SCHEMA_VERSION,
            "run_id": resolved_run_id,
            "model_id": mid,
            "batch_date": bdate,
            "recorded_at_utc": ts,
            "spec": spec_payload,
            "metrics": metrics_payload,
            "raw_summary": summary,
        }

        _atomic_write_json(mdir / "spec.json", spec_payload)
        _atomic_write_json(mdir / "latest_metrics.json", metrics_payload)
        if result.daily_series:
            _atomic_write_text(
                mdir / "latest_series.json",
                json.dumps(result.daily_series, separators=(",", ":"), ensure_ascii=False) + "\n",
            )
        _atomic_write_json(runs_dir / f"{resolved_run_id}.json", run_record)

        catalog.setdefault("models", {})[mid] = {
            "model_id": mid,
            "trial_number": trial_num,
            "folder": f"models/{mid}",
            "signal_spec": signal_spec,
            "signal_name": result.signal_name,
            "symbol": result.symbol,
            "product_type": result.product_type,
            "created_batch_date": spec_payload["created_batch_date"],
            "latest_batch_date": bdate,
            "latest_run_id": resolved_run_id,
            "evidence_status": evidence_status,
            "spec_sha256": spec_sha,
            "updated_at_utc": ts,
        }
        catalog["updated_at_utc"] = ts
        _atomic_write_json(self.catalog_path, catalog)
        return metrics_payload

    def list_model_ids(self) -> list[str]:
        if not self.models_dir.is_dir():
            return []
        return sorted(
            p.name
            for p in self.models_dir.iterdir()
            if p.is_dir() and (p / "spec.json").is_file() and (p / "latest_metrics.json").is_file()
        )

    def load_model(self, model_id: str) -> LoadedBetaModel:
        mdir = self._model_dir(model_id)
        spec_p = mdir / "spec.json"
        met_p = mdir / "latest_metrics.json"
        if not spec_p.is_file() or not met_p.is_file():
            raise FileNotFoundError(f"beta model {model_id!r} not found under {mdir}")
        runs_dir = mdir / "runs"
        run_files = tuple(sorted(runs_dir.glob("*.json"))) if runs_dir.is_dir() else ()
        return LoadedBetaModel(
            model_id=model_id,
            model_dir=mdir,
            spec=json.loads(spec_p.read_text(encoding="utf-8")),
            latest_metrics=json.loads(met_p.read_text(encoding="utf-8")),
            run_files=run_files,
            has_custom_signal_py=(mdir / "signal.py").is_file(),
        )

    def load_all_models(self) -> list[LoadedBetaModel]:
        return [self.load_model(mid) for mid in self.list_model_ids()]

    def load_series(self, model_id: str) -> dict[str, Any]:
        """Load the isolated daily/weekly time series for a single model (empty dict if absent)."""
        mdir = self._model_dir(model_id)
        sp = mdir / "latest_series.json"
        if not sp.is_file():
            return {}
        return json.loads(sp.read_text(encoding="utf-8"))

    def load_batch_series(self, model_ids: Sequence[str]) -> dict[str, dict[str, Any]]:
        """Load isolated time series for a set of models."""
        out: dict[str, dict[str, Any]] = {}
        for mid in model_ids:
            s = self.load_series(mid)
            if s:
                out[mid] = s
        return out

    def load_all_stability_map(self) -> dict[str, dict[str, float]]:
        """Compute portfolio stability metrics (Vol/yr, Ulcer, R^2) for every isolated model on disk."""
        from .stability import stability_from_beta_series

        out: dict[str, dict[str, float]] = {}
        for mid in self.list_model_ids():
            s = self.load_series(mid)
            if s:
                out[mid] = stability_from_beta_series(s)
        return out

    def load_signal_provider(self, model_id: str) -> SignalProvider:
        """Load an isolated model's signal plugin (`models/<id>/signal.py` or built-in spec)."""
        loaded = self.load_model(model_id)
        custom_py = loaded.model_dir / "signal.py"
        if custom_py.is_file():
            mod_spec = importlib.util.spec_from_file_location(f"beta_signal_{loaded.model_id}", custom_py)
            if mod_spec is None or mod_spec.loader is None:
                raise ImportError(f"unable to load custom signal plugin: {custom_py}")
            mod = importlib.util.module_from_spec(mod_spec)
            mod_spec.loader.exec_module(mod)
            builder = getattr(mod, "build_signal", None)
            if not callable(builder):
                raise ValueError(f"{custom_py} must define callable build_signal(spec: dict) -> SignalProvider")
            return builder(loaded.spec)
        return create_signal_provider(str(loaded.spec["signal_spec"]))

    def compare_models(self, model_ids: Sequence[str] | None = None) -> list[dict[str, Any]]:
        ids = list(model_ids) if model_ids is not None else self.list_model_ids()
        return [self.load_model(mid).latest_metrics for mid in ids]

    @staticmethod
    def compute_weekly_consistency_stats(weekly_vals: Sequence[Any]) -> dict[str, float]:
        """Compute weekly median CF, CV (std/mean), and top-5% week tail share from a weekly CF series."""
        wk = [float(v) for v in (weekly_vals or []) if v is not None]
        if not wk:
            return {"weekly_median_cf_usd": 0.0, "weekly_cv": 0.0, "weekly_top5_tail_pct": 100.0}
        n = len(wk)
        mean_w = sum(wk) / n
        s_wk = sorted(wk)
        mid = n // 2
        med_w = s_wk[mid] if (n % 2 == 1) else 0.5 * (s_wk[mid - 1] + s_wk[mid])
        var_w = sum((x - mean_w) ** 2 for x in wk) / n
        cv_w = (math.sqrt(var_w) / mean_w) if mean_w > 1e-9 else (99.0 if var_w > 0 else 0.0)
        pos_sum = sum(x for x in wk if x > 0.0)
        top_k = max(1, int(math.ceil(n * 0.05)))
        top5_pct = (sum(sorted(wk, reverse=True)[:top_k]) / pos_sum * 100.0) if pos_sum > 1e-9 else 100.0
        return {
            "weekly_median_cf_usd": round(med_w, 4),
            "weekly_cv": round(cv_w, 4),
            "weekly_top5_tail_pct": round(top5_pct, 2),
        }

    @staticmethod
    def evaluate_hard_gates(
        m: dict[str, Any],
        *,
        max_dd_pct: float = DEFAULT_MAX_DD_GATE_PCT,
        min_active_trading_pct: float = DEFAULT_MIN_ACTIVE_TRADING_PCT,
        require_positive_mtm: bool = False,
        require_positive_cf: bool = False,
        require_no_loss_sell: bool = False,
        max_top5_tail_pct: float = 0.0,
    ) -> list[str]:
        reasons: list[str] = []
        if bool(m.get("would_liquidate")):
            reasons.append("LIQUIDATED")
        dd_val = float(m.get("max_drawdown_pct", 0.0))
        if dd_val > max_dd_pct:
            reasons.append(f"MAX_DD_EXCEEDS_{max_dd_pct:g}PCT")
        if require_positive_mtm and float(m.get("mtm_pnl_usd", 0.0)) <= 0.0:
            reasons.append("NEGATIVE_OR_ZERO_MTM_PNL")
        if require_positive_cf and float(m.get("cashflow_net_usd", 0.0)) <= 0.0:
            reasons.append("NON_POSITIVE_CASHFLOW")
        if require_no_loss_sell and int(m.get("closed_trades_count", 0)) > 0:
            win_r = float(m.get("win_rate_pct", 0.0))
            if win_r < 99.5:
                reasons.append("SOLD_BELOW_ENTRY")
        if max_top5_tail_pct > 0.0 and m.get("weekly_top5_tail_pct") is not None:
            tail_val = float(m.get("weekly_top5_tail_pct", 100.0))
            if int(m.get("weekly_count", 0)) >= 12 and tail_val > max_top5_tail_pct:
                reasons.append(f"TAIL_CONCENTRATION_EXCEEDS_{max_top5_tail_pct:g}PCT")
        if min_active_trading_pct > 0.0:
            act_val = float(m.get("active_trading_pct", m.get("weekly_positive_cf_pct", 0.0)))
            wk_cnt = int(m.get("weekly_count", 0))
            closed_cnt = int(m.get("closed_trades_count", 0))
            if (wk_cnt > 0 or closed_cnt == 0) and act_val < min_active_trading_pct:
                reasons.append(f"ACTIVE_TRADING_BELOW_{min_active_trading_pct:g}PCT")
        return reasons

    def compute_ranking(
        self,
        *,
        top_n: int = DEFAULT_TOP_N,
        max_dd_pct: float = DEFAULT_MAX_DD_GATE_PCT,
        min_active_trading_pct: float = DEFAULT_MIN_ACTIVE_TRADING_PCT,
        rank_by: str = "cashflow_dd",
        require_positive_mtm: bool = False,
        write_file: bool = True,
    ) -> dict[str, Any]:
        """Compute Top-N Ranking Board across cashflow_dd, robust_beta, efficiency, mtm, or consistent_profit modes.

        Hard Safety Gate: `not would_liquidate` AND `max_drawdown_pct <= max_dd_pct`
        AND `active_trading_pct >= min_active_trading_pct` (default 70%)
        (plus `mtm_pnl_usd > 0` when `require_positive_mtm=True` or `rank_by=='consistent_profit'`,
         and strict No-Loss-Sell `win_rate_pct >= 99.5%` + low tail concentration for `rank_by=='robust_beta'`).
        Disqualified models are preserved transparently in `disqualified` (never silently dropped).
        """
        if rank_by not in {"cashflow_dd", "robust_beta", "efficiency", "mtm", "consistent_profit"}:
            raise ValueError(
                f"unsupported rank_by {rank_by!r}; expected cashflow_dd, robust_beta, efficiency, mtm, or consistent_profit"
            )
        if top_n < 1:
            raise ValueError("top_n must be >= 1")

        enforce_pos_mtm = require_positive_mtm or (rank_by == "consistent_profit")
        enforce_no_loss = rank_by == "robust_beta"
        tail_cap = 45.0 if rank_by == "robust_beta" else 0.0
        all_metrics = [m.latest_metrics for m in self.load_all_models()]
        qualified: list[dict[str, Any]] = []
        disqualified: list[dict[str, Any]] = []

        for m in all_metrics:
            entry = dict(m)
            if "weekly_median_cf_usd" not in entry or "weekly_top5_tail_pct" not in entry:
                ser = self.load_series(str(m.get("model_id", "")))
                if ser and ser.get("weekly"):
                    entry.update(self.compute_weekly_consistency_stats(ser["weekly"]))
            if "total_volume_eth" not in entry:
                entry["total_volume_eth"] = round(
                    float(entry.get("buy_volume_eth", 0.0)) + float(entry.get("sell_volume_eth", 0.0)), 4
                )
            reasons = self.evaluate_hard_gates(
                entry,
                max_dd_pct=max_dd_pct,
                min_active_trading_pct=min_active_trading_pct,
                require_positive_mtm=enforce_pos_mtm,
                require_no_loss_sell=enforce_no_loss,
                max_top5_tail_pct=tail_cap,
            )

            entry["active_trading_pct"] = round(
                float(entry.get("active_trading_pct", entry.get("weekly_positive_cf_pct", 0.0))), 2
            )
            entry["gate_passed"] = len(reasons) == 0
            entry["disqualify_reasons"] = reasons
            if entry["gate_passed"]:
                qualified.append(entry)
            else:
                disqualified.append(entry)

        def _sort_key(item: dict[str, Any]) -> tuple[Any, ...]:
            cf = float(item.get("cashflow_net_usd", 0.0))
            dd = float(item.get("max_drawdown_pct", 0.0))
            eff = float(item.get("cashflow_to_dd_ratio", 0.0))
            mtm = float(item.get("mtm_return_pct", 0.0))
            mtm_usd = float(item.get("mtm_pnl_usd", 0.0))
            wk_pos = float(item.get("weekly_positive_cf_pct", 0.0))
            act_pct = float(item.get("active_trading_pct", wk_pos))
            win_r = float(item.get("win_rate_pct", 0.0))
            med_w = float(item.get("weekly_median_cf_usd", item.get("avg_weekly_cf_usd", 0.0)))
            cv_w = max(0.0, float(item.get("weekly_cv", 1.0)))
            tail_w = max(0.0, min(100.0, float(item.get("weekly_top5_tail_pct", 25.0))))
            vol_eth = max(0.0, float(item.get("total_volume_eth", 0.0)))
            mid = str(item.get("model_id", ""))
            if rank_by == "robust_beta":
                # Owner Hierarchy: 1. Activity under fixed cap -> 2. Steady low-tail weekly CF -> 3. Volume turnover
                steady = (max(0.0, med_w) / (1.0 + cv_w)) * max(0.05, 1.0 - tail_w / 100.0)
                robust_score = ((act_pct / 100.0) ** 2) * steady * math.log1p(vol_eth)
                return (-round(robust_score, 6), -round(act_pct, 4), round(dd, 6), mid)
            if rank_by == "cashflow_dd":
                # Primary: Highest Cashflow DESC, Secondary: Lowest Max DD ASC
                return (-round(cf, 6), round(dd, 6), mid)
            if rank_by == "efficiency":
                return (-round(eff, 6), -round(cf, 6), round(dd, 6), mid)
            if rank_by == "consistent_profit":
                # Composite score balancing Realized Cashflow, Net MTM Profit, Weekly Activity & Consistency vs DD
                score = (
                    (0.45 * cf + 0.55 * mtm_usd)
                    * (0.5 + 0.5 * (wk_pos / 100.0))
                    * (0.5 + 0.5 * (act_pct / 100.0))
                    * (win_r / 100.0)
                    / max(5.0, dd)
                )
                return (-round(score, 6), -round(mtm_usd, 6), round(dd, 6), mid)
            return (-round(mtm, 6), round(dd, 6), mid)

        qualified.sort(key=_sort_key)
        disqualified.sort(key=_sort_key)

        ranked_top: list[dict[str, Any]] = []
        for idx, item in enumerate(qualified[:top_n], start=1):
            row = dict(item)
            row["rank"] = idx
            ranked_top.append(row)

        catalog = self.load_catalog()
        board: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "generated_at_utc": _now_utc_iso(),
            "ranking_rule": {
                "primary": "cashflow_net_usd DESC" if rank_by == "cashflow_dd" else rank_by,
                "secondary": "max_drawdown_pct ASC",
                "rank_by": rank_by,
                "top_n": top_n,
                "hard_gates": {
                    "forbid_liquidation": True,
                    "max_drawdown_pct_limit": max_dd_pct,
                    "min_active_trading_pct": min_active_trading_pct,
                },
            },
            "total_trials": int(catalog.get("total_trials", len(all_metrics))),
            "total_models": len(all_metrics),
            "qualified_count": len(qualified),
            "disqualified_count": len(disqualified),
            "top_ranked": ranked_top,
            "disqualified": disqualified,
        }
        if write_file:
            self.ensure_initialized()
            _atomic_write_json(self.ranking_path, board)
        return board

    def _daily_date_dir(self, batch_date: str) -> Path:
        bdate = validate_date_str(batch_date)
        candidate = (self.daily_dir / bdate).resolve()
        try:
            candidate.relative_to(self.daily_dir.resolve())
        except ValueError as exc:
            raise ValueError(f"batch_date escapes daily directory: {batch_date!r}") from exc
        return candidate

    def list_daily_dates(self) -> list[str]:
        """Return chronological (ascending) valid YYYY-MM-DD dates with saved daily batch artifacts."""
        if not self.daily_dir.is_dir():
            return []
        valid: list[str] = []
        for p in self.daily_dir.iterdir():
            if not p.is_dir() or not _DATE_RE.fullmatch(p.name):
                continue
            try:
                validate_date_str(p.name)
            except ValueError:
                continue
            if (p / "batch.json").is_file() or (p / "dashboard.html").is_file():
                valid.append(p.name)
        return sorted(valid)

    def load_daily_batch(self, batch_date: str) -> dict[str, Any] | None:
        """Load `daily/<YYYY-MM-DD>/batch.json` if present."""
        bp = self._daily_date_dir(batch_date) / "batch.json"
        if not bp.is_file():
            return None
        return json.loads(bp.read_text(encoding="utf-8"))

    def load_daily_batch_models(self, batch_date: str) -> list[dict[str, Any]]:
        """Return models already saved in `daily/<YYYY-MM-DD>/batch.json` (empty list when absent)."""
        batch = self.load_daily_batch(batch_date)
        if not isinstance(batch, dict):
            return []
        return [dict(m) for m in (batch.get("models") or []) if isinstance(m, dict) and m.get("model_id")]

    def load_daily_batches_summary(self, *, max_dd_pct: float = DEFAULT_MAX_DD_GATE_PCT) -> list[dict[str, Any]]:
        """Summarize every saved daily batch (sorted newest-first) for archive indexes and date switchers."""
        summaries: list[dict[str, Any]] = []
        for bdate in reversed(self.list_daily_dates()):
            ddir = self._daily_date_dir(bdate)
            batch = self.load_daily_batch(bdate) or {}
            raw_models = batch.get("models") if isinstance(batch, dict) else []
            models = [m for m in (raw_models or []) if isinstance(m, dict)]
            model_ids = [str(m["model_id"]) for m in models if m.get("model_id")]
            qualified_count = sum(
                1
                for m in models
                if not bool(m.get("would_liquidate"))
                and float(m.get("max_drawdown_pct", 0.0)) <= max_dd_pct
            )
            best_cf = max(models, key=lambda m: float(m.get("cashflow_net_usd", float("-inf")))) if models else None
            low_dd = min(models, key=lambda m: float(m.get("max_drawdown_pct", float("inf")))) if models else None
            first_m = models[0] if models else {}
            summaries.append(
                {
                    "batch_date": bdate,
                    "generated_at_utc": str(batch.get("generated_at_utc", "")) if isinstance(batch, dict) else "",
                    "model_count": len(models),
                    "qualified_count": qualified_count,
                    "model_ids": model_ids,
                    "best_cashflow_model_id": str(best_cf.get("model_id", "")) if best_cf else "",
                    "best_cashflow_usd": round(float(best_cf.get("cashflow_net_usd", 0.0)), 2) if best_cf else 0.0,
                    "lowest_dd_model_id": str(low_dd.get("model_id", "")) if low_dd else "",
                    "lowest_dd_pct": round(float(low_dd.get("max_drawdown_pct", 0.0)), 2) if low_dd else 0.0,
                    "window_start_utc": str(first_m.get("window_start_utc", "")),
                    "window_end_utc": str(first_m.get("window_end_utc", "")),
                    "days_covered": float(first_m.get("days_covered", 0.0)),
                    "has_dashboard": (ddir / "dashboard.html").is_file(),
                    "has_summary": (ddir / "daily_summary.md").is_file(),
                    "dashboard_rel_path": f"daily/{bdate}/dashboard.html",
                    "summary_rel_path": f"daily/{bdate}/daily_summary.md",
                }
            )
        return summaries

    def write_daily_index(
        self,
        *,
        latest_date: str | None = None,
        max_dd_pct: float = DEFAULT_MAX_DD_GATE_PCT,
    ) -> dict[str, Any]:
        """Write `beta_mining/daily/index.json` listing all historical daily batches (newest-first)."""
        self.ensure_initialized()
        days = self.load_daily_batches_summary(max_dd_pct=max_dd_pct)
        resolved_latest = validate_date_str(latest_date) if latest_date else (days[0]["batch_date"] if days else "")
        payload: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "generated_at_utc": _now_utc_iso(),
            "latest_date": resolved_latest,
            "total_days": len(days),
            "dates": [d["batch_date"] for d in days],
            "days": days,
        }
        _atomic_write_json(self.daily_index_path, payload)
        return payload

    def write_portal_index(self, portal_html: str) -> Path:
        """Write the zero-CDN landing hub `beta_mining/index.html` linking to all daily dashboards."""
        self.ensure_initialized()
        _atomic_write_text(self.portal_index_path, portal_html)
        return self.portal_index_path

    def save_daily_batch(
        self,
        *,
        batch_date: str,
        batch_metrics: Sequence[dict[str, Any]],
        ranking_board: dict[str, Any],
        summary_markdown: str,
        dashboard_html: str,
        loader_meta: dict[str, Any] | None = None,
        portal_html: str | None = None,
    ) -> Path:
        """Write immutable daily comparison JSON, Markdown summary, interactive HTML dashboard, and refresh daily index."""
        bdate = validate_date_str(batch_date)
        ddir = self._daily_date_dir(bdate)
        ddir.mkdir(parents=True, exist_ok=True)

        top_rank_map = {r["model_id"]: r["rank"] for r in ranking_board.get("top_ranked", [])}
        batch_rows = []
        for m in batch_metrics:
            row = dict(m)
            row["current_top9_rank"] = top_rank_map.get(m["model_id"])
            batch_rows.append(row)

        batch_payload = {
            "schema_version": SCHEMA_VERSION,
            "batch_date": bdate,
            "generated_at_utc": _now_utc_iso(),
            "model_count": len(batch_rows),
            "rounds": sorted({int(r["round_no"]) for r in batch_rows if r.get("round_no") is not None}),
            "loader": loader_meta or {},
            "models": batch_rows,
            "ranking_snapshot_top_n": ranking_board.get("ranking_rule", {}).get("top_n", DEFAULT_TOP_N),
        }
        _atomic_write_json(ddir / "batch.json", batch_payload)
        _atomic_write_text(ddir / "daily_summary.md", summary_markdown)
        _atomic_write_text(ddir / "dashboard.html", dashboard_html)
        dd_cap = float(ranking_board.get("ranking_rule", {}).get("hard_gates", {}).get("max_drawdown_pct_limit", DEFAULT_MAX_DD_GATE_PCT))
        self.write_daily_index(max_dd_pct=dd_cap)
        if portal_html is not None:
            self.write_portal_index(portal_html)
        return ddir


def merge_batch_models(
    existing: Sequence[dict[str, Any]],
    new_models: Sequence[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Accumulate a later round into the same-day batch (Round 1 + Round 2 -> full daily batch).

    Existing models keep their original order; a model re-mined in the new round replaces its
    old row in place; genuinely new models are appended in mined order.
    """
    merged: list[dict[str, Any]] = [dict(m) for m in existing]
    index = {str(m["model_id"]): i for i, m in enumerate(merged)}
    for m in new_models:
        mid = str(m["model_id"])
        if mid in index:
            merged[index[mid]] = dict(m)
        else:
            index[mid] = len(merged)
            merged.append(dict(m))
    return merged


def compute_return_correlation_matrix(
    model_ids: Sequence[str],
    series_by_id: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Compute pairwise Pearson correlation matrix across all daily batch models + ETH benchmark."""
    ordered_ids = [mid for mid in model_ids if mid in series_by_id and series_by_id[mid].get("daily_returns")]
    if not ordered_ids:
        return {"labels": [], "matrix": []}

    vectors: list[tuple[str, list[float]]] = [
        (mid, [float(x) for x in series_by_id[mid]["daily_returns"]]) for mid in ordered_ids
    ]
    eth_vec = [float(x) for x in (series_by_id[ordered_ids[0]].get("eth_daily_returns") or [])]
    if eth_vec:
        vectors.append(("ETH", eth_vec))

    labels = [name for name, _ in vectors]
    matrix: list[list[float]] = []
    for i, (_, vi) in enumerate(vectors):
        row: list[float] = []
        for j, (_, vj) in enumerate(vectors):
            if i == j:
                row.append(1.0)
            else:
                _, corr = compute_beta_and_corr(vi, vj)
                row.append(round(corr, 3))
        matrix.append(row)
    return {"labels": labels, "matrix": matrix}
