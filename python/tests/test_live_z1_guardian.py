"""Offline unit tests for Plan Z1 Margin Guardian (Option -> Futures / Portfolio Margin)."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import urllib.parse

_PYTHON_SRC = Path(__file__).resolve().parents[1]
if str(_PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(_PYTHON_SRC))

from alpha_mining.live_z1.exchange_client import BinanceUmClient
from alpha_mining.live_z1.ledger import Z1Ledger
from alpha_mining.live_z1.margin_guardian import MarginGuardian


class MockGuardianExchange:
    def __init__(self, *, option_avail: float = 400.0, fail_next_hop2: bool = False) -> None:
        self.option_avail = option_avail
        self.fail_next_hop2 = fail_next_hop2
        self.transfers: list[dict[str, str]] = []
        self._tran_seq = 9000

    def transport(self, method: str, url: str, headers: dict, timeout: float) -> tuple[int, str]:
        p = urllib.parse.urlsplit(url)
        q = {k: v[0] for k, v in urllib.parse.parse_qs(p.query).items()}
        if p.path == "/eapi/v1/account":
            return 200, json.dumps(
                {
                    "asset": [
                        {
                            "asset": "USDT",
                            "available": f"{self.option_avail:.2f}",
                            "equity": f"{self.option_avail:.2f}",
                            "marginBalance": f"{self.option_avail:.2f}",
                            "unrealizedPNL": "0.0",
                        }
                    ]
                }
            )
        if p.path == "/sapi/v1/asset/transfer" and method == "POST":
            ttype = q["type"]
            amt = float(q["amount"])
            if ttype == "MAIN_PORTFOLIO_MARGIN" and self.fail_next_hop2:
                self.fail_next_hop2 = False
                return 500, json.dumps({"code": -1001, "msg": "Transient PM transfer timeout"})
            self._tran_seq += 1
            if ttype in {"OPTION_MAIN", "OPTION_UMFUTURE"}:
                self.option_avail = max(0.0, self.option_avail - amt)
            self.transfers.append({"type": ttype, "asset": q["asset"], "amount": q["amount"], "tranId": str(self._tran_seq)})
            return 200, json.dumps({"tranId": self._tran_seq})
        return 404, json.dumps({"code": -404, "msg": f"unhandled {method} {p.path}"})


class MarginGuardianTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="z1_guardian_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _make(self, account_type: str, ex: MockGuardianExchange) -> tuple[MarginGuardian, Z1Ledger]:
        client = BinanceUmClient(
            api_key="k", api_secret="s", account_type=account_type, symbol="ETHUSDC", transport=ex.transport
        )
        ledger = Z1Ledger(self.tmp / f"{account_type.lower()}.db")
        self.addCleanup(ledger.close)
        return MarginGuardian(client=client, ledger=ledger), ledger

    def test_disabled_by_default_and_dry_run_never_calls_transfer(self) -> None:
        ex = MockGuardianExchange(option_avail=300.0)
        mg, _ = self._make("PORTFOLIO_MARGIN", ex)
        # Default disabled -> never transfers even under severe uniMMR
        r0 = mg.evaluate_and_act({"uni_mmr": 1.35, "available_balance": 20.0})
        self.assertEqual(r0["action"], "DISABLED")
        self.assertEqual(ex.transfers, [])

        # Enable DRY_RUN -> simulates transfer without touching Binance transfer endpoint
        mg.update_config({"enabled": True, "dry_run": True, "min_unimmr": 2.5, "transfer_amount_usd": 100.0})
        r1 = mg.evaluate_and_act({"uni_mmr": 1.80, "available_balance": 50.0})
        self.assertEqual(r1["action"], "DRY_RUN")
        self.assertAlmostEqual(r1["amount"], 100.0)
        self.assertEqual(ex.transfers, [])
        self.assertEqual(len(mg.snapshot()["transfers"]), 1)
        self.assertEqual(mg.snapshot()["transfers"][0]["status"], "SIMULATED")

    def test_live_pm_two_hop_respects_reserve_cooldown_and_daily_cap(self) -> None:
        ex = MockGuardianExchange(option_avail=180.0)
        mg, _ = self._make("PORTFOLIO_MARGIN", ex)
        mg.update_config(
            {
                "enabled": True,
                "dry_run": False,
                "min_unimmr": 2.5,
                "transfer_amount_usd": 100.0,
                "option_reserve_usd": 50.0,
                "max_daily_transfer_usd": 150.0,
                "cooldown_sec": 300.0,
            }
        )
        r1 = mg.evaluate_and_act({"uni_mmr": 1.90, "available_balance": 40.0})
        self.assertEqual(r1["action"], "TRANSFERRED")
        self.assertEqual([t["type"] for t in ex.transfers], ["OPTION_MAIN", "MAIN_PORTFOLIO_MARGIN"])
        self.assertAlmostEqual(ex.option_avail, 80.0)

        # Immediate second tick blocked by cooldown
        r2 = mg.evaluate_and_act({"uni_mmr": 1.85, "available_balance": 40.0})
        self.assertEqual(r2["action"], "COOLDOWN")

        # After cooldown, option_avail=80 with reserve=50 -> capped to $30 (not $100!)
        mg._last_auto_mono = None
        r3 = mg.evaluate_and_act({"uni_mmr": 1.85, "available_balance": 40.0})
        self.assertEqual(r3["action"], "TRANSFERRED")
        self.assertAlmostEqual(r3["amount"], 30.0)
        self.assertAlmostEqual(ex.option_avail, 50.0)

        # Next attempt leaves exact $50 reserve untouched -> OPT_LOW_BAL
        mg._last_auto_mono = None
        r4 = mg.evaluate_and_act({"uni_mmr": 1.85, "available_balance": 40.0})
        self.assertEqual(r4["action"], "OPT_LOW_BAL")

    def test_live_standard_single_hop_and_hop2_resume_recovery(self) -> None:
        # 1. Standard USD-M uses 1-hop OPTION_UMFUTURE
        ex_std = MockGuardianExchange(option_avail=300.0)
        mg_std, _ = self._make("STANDARD", ex_std)
        mg_std.update_config({"enabled": True, "dry_run": False, "min_available_usd": 100.0, "transfer_amount_usd": 75.0})
        r_std = mg_std.evaluate_and_act({"uni_mmr": 0.0, "available_balance": 40.0})
        self.assertEqual(r_std["action"], "TRANSFERRED")
        self.assertEqual([t["type"] for t in ex_std.transfers], ["OPTION_UMFUTURE"])

        # 2. Portfolio Margin Hop-2 failure persists Spot recovery & resumes without re-pulling Options
        ex_pm = MockGuardianExchange(option_avail=300.0, fail_next_hop2=True)
        mg_pm, _ = self._make("PORTFOLIO_MARGIN", ex_pm)
        mg_pm.update_config({"enabled": True, "dry_run": False, "min_unimmr": 2.5, "transfer_amount_usd": 100.0})
        r_fail = mg_pm.evaluate_and_act({"uni_mmr": 1.70, "available_balance": 20.0})
        self.assertEqual(r_fail["action"], "ERROR")
        self.assertEqual([t["type"] for t in ex_pm.transfers], ["OPTION_MAIN"])
        self.assertAlmostEqual(ex_pm.option_avail, 200.0)

        # Next evaluation resumes Hop-2 ONLY (no second OPTION_MAIN pull!)
        r_res = mg_pm.evaluate_and_act({"uni_mmr": 1.70, "available_balance": 20.0})
        self.assertEqual(r_res["action"], "RESUMED_HOP2")
        self.assertEqual([t["type"] for t in ex_pm.transfers], ["OPTION_MAIN", "MAIN_PORTFOLIO_MARGIN"])
        self.assertAlmostEqual(ex_pm.option_avail, 200.0)


if __name__ == "__main__":
    unittest.main()
