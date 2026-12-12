"""Exercise the hosted Beta CLI path on flat synthetic bars and a disposable store."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import beta_mining as cli  # noqa: E402


def _novel(first: int) -> list[dict]:
    return [
        {
            "model_id": f"beta_{i:03d}_fixture",
            "signal_spec": f"tf5m:ema_{i}_{i + 42}@fixed_0.2@net_fixed_1.0@size_prog_0.015_0.05",
            "tags": ["beta_mining"],
            "hypothesis": "Synthetic control",
        }
        for i in range(first, first + 3)
    ]


class TestQuantaDaily(unittest.TestCase):
    def test_manual_override_then_one_pair_per_day_even_when_gates_reject(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = root / "store"
            bars = root / "bars.csv"
            bars.write_text(
                "open_time_ms,open,high,low,close,volume\n"
                + "".join(f"{1760000040000 + i * 60000},2500,2500,2500,2500,50\n" for i in range(120)),
                encoding="utf-8",
            )
            queue = root / "queue.json"
            self.enterContext(patch.object(cli, "DAILY_QUEUE", queue))
            config = json.loads((ROOT / "config/beta_mining/daily_queue.json").read_bytes())
            config["candidates"] = [{"signal_spec": "tf5m:ema_9_21@fixed_0.2@net_fixed_1.0@size_fixed_0.01"}]
            queue.write_text(json.dumps(config), encoding="utf-8")

            def run(day: str, *extra: str) -> list[dict]:
                args = [
                    "--store-dir", str(store), "run-daily", "--date", day, "--queue-file", str(queue),
                    "--profile", "usdm", "--symbol", "ETHUSDT", "--source", "local",
                    "--local-path", str(bars), "--stress-crash-days", "0",
                    "--require-gate-pass", "--batch-size", "2", "--max-attempts", "3", *extra,
                ]
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(cli.main(args), 0)
                return json.loads((store / "daily" / day / "batch.json").read_bytes())["models"]

            with patch.object(cli, "generate_novel_beta_batch", side_effect=[_novel(13), _novel(20)]) as generate:
                run("2026-12-09")  # Exhaust the curated queue before trying a manual override.
                manual = _novel(9)[0]["signal_spec"]
                seed = run("2026-12-10", "--signals", manual)
                generate.assert_not_called()
                self.assertEqual([m["signal_spec"] for m in seed], [manual])
                self.assertNotIn("quanta", seed[0])
                day = "2026-12-11"
                rows = run(day, "--round", "1")
                self.assertEqual(len(rows), 3)  # Rejected attempts still consume the original cap.
                base, trial, other = rows
                self.assertEqual(base["signal_spec"], _novel(13)[0]["signal_spec"])
                self.assertEqual(trial["signal_spec"], base["signal_spec"] + "_1.30")
                self.assertNotIn("quanta", other)
                pair_id = base["quanta"]["pair_id"]
                self.assertRegex(pair_id, r"^[0-9a-f]{64}$")
                for row, role in ((base, "control"), (trial, "challenger")):
                    self.assertEqual(row["closed_trades_count"], 0)
                    self.assertEqual(row["quanta"]["pair_id"], pair_id)
                    self.assertEqual(row["quanta"]["role"], role)
                    self.assertEqual(row["quanta"]["forward_status"], "unverified")
                    folder = store / "models" / row["model_id"]
                    spec = json.loads((folder / "spec.json").read_bytes())
                    self.assertEqual(spec["quanta"], row["quanta"])
                    self.assertIn("quanta_brain", spec["tags"])
                    self.assertIn(f"quanta_{role}", spec["tags"])
                    latest = json.loads((folder / "latest_metrics.json").read_bytes())
                    self.assertEqual(latest["quanta"], row["quanta"])
                combined = run(day, "--round", "2")
                self.assertEqual(len(combined), 6)
                self.assertEqual([r for r in combined if r.get("quanta")], [base, trial])
                self.assertEqual(json.loads((store / "catalog.json").read_bytes())["total_trials"], 8)
                for report in ("daily_summary.md", "dashboard.html"):
                    text = (store / "daily" / day / report).read_text(encoding="utf-8")
                    for arm in ("A", "B"):
                        self.assertIn(f"Quanta {arm} · {pair_id[:8]}", text)
