"""Static invariant & mathematical parity tests for mt5/Experts/Z1_B218_GridEA.mq5."""

from __future__ import annotations

import math
from pathlib import Path
import sys
import unittest

_PYTHON_SRC = Path(__file__).resolve().parents[1]
if str(_PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(_PYTHON_SRC))

from alpha_mining.strategy.lgb154 import (
    Bar,
    InventoryHybridSpacing,
    SpringHookeSignal,
    within_spacing,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
EA_PATH = REPO_ROOT / "mt5" / "Experts" / "Z1_B218_GridEA.mq5"


class TestMt5Z1B218Ea(unittest.TestCase):
    def test_ea_source_invariants_fixed_tf_buy_limit_and_managed_only(self) -> None:
        self.assertTrue(EA_PATH.is_file(), f"missing {EA_PATH}")
        src = EA_PATH.read_text(encoding="utf-8")

        # Fixed TF (never dependent on chart _Period / PERIOD_CURRENT)
        self.assertIn("InpSignalTF          = PERIOD_M15", src)
        self.assertIn("InpVolTF             = PERIOD_M1", src)
        self.assertNotIn("PERIOD_CURRENT", src)
        self.assertNotIn("_Period", src)
        self.assertIn("CopyRates(_Symbol, InpSignalTF, 1,", src)
        self.assertIn("CopyClose(_Symbol, InpVolTF, 1,", src)

        # Exact B-218 defaults
        for token in (
            "InpZoneLow           = 1000.0",
            "InpZoneHigh          = 2000.0",
            "InpMaxOpenLots       = 0.20",
            "InpOrdersPerBatch    = 3",
            "InpHookePeriod       = 45",
            "InpHookeZBuy         = -0.5",
            "InpHookeZSell        = 0.6",
            "InpBaseSpacingPct    = 0.20",
            "InpVolMult           = 3.50",
            "InpInvGain           = 2.00",
            "InpMinSpacingPct     = 0.10",
            "InpMaxSpacingPct     = 2.00",
            "InpTpNetPct          = 1.50",
        ):
            self.assertIn(token, src)

        # Buy Limit + native broker TP + MANAGED_ONLY magic number isolation + Backtest batch parity
        self.assertIn("g_trade.BuyLimit(", src)
        self.assertIn("EnsureManagedPositionsHaveTP()", src)
        self.assertIn("g_batchSent", src)
        self.assertIn("BATCH_SENT_WAIT_NEXT_CYCLE", src)
        self.assertIn("POSITION_MAGIC) != InpMagicNumber", src)
        self.assertIn("ORDER_MAGIC) != InpMagicNumber", src)
        self.assertIn("DEAL_MAGIC) != InpMagicNumber", src)
        self.assertNotIn("ACCOUNT_MARGIN_LEVEL", src)

    def test_mql5_hooke_and_inv_spacing_math_parity_with_lgb154(self) -> None:
        bars = [
            Bar(
                open_time_ms=1_700_000_000_000 + i * 60_000,
                open=1500.0 + 30.0 * math.sin(i / 7.0),
                high=1504.0 + 30.0 * math.sin(i / 7.0),
                low=1496.0 + 30.0 * math.sin(i / 7.0),
                close=1501.0 + 30.0 * math.sin(i / 7.0) - (0.3 * (i % 5)),
                volume=100.0,
                close_time_ms=1_700_000_059_999 + i * 60_000,
            )
            for i in range(120)
        ]

        # 1) SpringHookeSignal parity
        py_sig = SpringHookeSignal(period=45, z_buy=-0.5, z_sell=0.6)
        alpha = 2.0 / (45.0 + 1.0)
        ema = atr = prev_c = 0.0
        mql_state = 1
        for i, b in enumerate(bars):
            py_state = py_sig.on_closed_bar(b)
            tr = (b.high - b.low) if i == 0 else max(b.high - b.low, abs(b.high - prev_c), abs(b.low - prev_c))
            prev_c = b.close
            ema = b.close if i == 0 else (alpha * b.close + (1.0 - alpha) * ema)
            atr = tr if i == 0 else (alpha * tr + (1.0 - alpha) * atr)
            if atr > 1e-12:
                disp = (b.close - ema) / atr
                if disp <= -0.5:
                    mql_state = 1
                elif disp >= 0.6:
                    mql_state = -1
            self.assertEqual(py_state, mql_state)

        # 2) InventoryHybridSpacing parity on 60-bar rolling window
        py_sp = InventoryHybridSpacing(base_pct=0.20, vol_mult=3.5, inv_gain=2.0, window=60, min_pct=0.10, max_pct=2.0)
        for b in bars:
            py_sp.on_closed_bar(b)

        closes = [b.close for b in bars[-61:]]
        s1 = s2 = 0.0
        for i in range(1, len(closes)):
            r = math.log(closes[i] / closes[i - 1])
            s1 += r
            s2 += r * r
        n = len(closes) - 1
        var = max(0.0, (s2 - (s1 * s1) / n) / max(1, n - 1))
        vol_comp = max(0.02, min(25.0, 3.5 * 100.0 * math.sqrt(var)))

        for rho in (0.0, 0.25, 0.5, 0.85, 1.0):
            mql_sp = max(0.10, min(2.0, max(0.20, vol_comp) * (1.0 + 2.0 * (rho ** 1.25))))
            self.assertAlmostEqual(py_sp.current_spacing_pct(rho), mql_sp, places=11)

        # 3) within_spacing parity
        for a, b_px, sp in ((1500.0, 1502.0, 0.20), (1500.0, 1504.0, 0.20), (1800.0, 1810.0, 0.50)):
            lower = min(a, b_px)
            mql_within = (lower <= 0.0) or (abs(a - b_px) < (lower * sp / 100.0 - 0.01 * 0.01))
            self.assertEqual(within_spacing(a, b_px, sp, 0.01), mql_within)


if __name__ == "__main__":
    unittest.main()
