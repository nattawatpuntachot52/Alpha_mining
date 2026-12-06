"""Regression tests for Beta dashboard calendar-date and ISO-week series alignment."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from alpha_mining.research.beta_dashboard import _compact_series_for_html


def test_compact_series_aligns_shorter_window_by_calendar_date_and_week() -> None:
    ref_dates = ["2024-03-05", "2024-06-01", "2024-10-01", "2026-04-04", "2026-10-31", "2026-11-29"]
    ref_weeks = ["2024-W10", "2024-W22", "2024-W40", "2026-W14", "2026-W44", "2026-W48"]

    short_dates = ["2024-10-01", "2026-04-04", "2026-10-31"]
    short_weeks = ["2024-W40", "2026-W14", "2026-W44"]

    batch_series = {
        "beta_old_long": {
            "dates": ref_dates,
            "eth_return": [0.0, 10.0, -5.0, -20.0, -35.0, -45.0],
            "weeks": ref_weeks,
            "equity": [0.0, 5.0, 8.0, 12.0, 15.0, 14.0],
            "cf": [0.0, 100.0, 200.0, 500.0, 800.0, 850.0],
            "dd": [0.0, -1.0, -2.0, -3.0, -4.0, -5.0],
            "inventory": [0.0, 0.1, 0.2, 0.3, 0.4, 0.5],
            "capital": [0.0, 300.0, 600.0, 900.0, 1200.0, 1500.0],
            "weekly": [10.0, 20.0, 30.0, 40.0, 50.0, 60.0],
        },
        "beta_new_761d": {
            "dates": short_dates,
            "eth_return": [0.0, -15.0, -30.0],
            "weeks": short_weeks,
            "equity": [0.0, 11.5, 22.5],
            "cf": [0.0, 1500.0, 3168.35],
            "dd": [0.0, -8.0, -12.0],
            "inventory": [0.0, 0.25, 0.50],
            "capital": [0.0, 750.0, 1400.0],
            "weekly": [45.0, 55.0, 65.0],
        },
    }

    bundle = _compact_series_for_html(["beta_old_long", "beta_new_761d"], batch_series)

    assert bundle["dates"] == ref_dates
    assert bundle["weeks"] == ref_weeks

    short = bundle["by_model"]["beta_new_761d"]
    assert short["cf"] == [None, None, 0.0, 1500.0, 3168.35, None]
    assert short["equity"] == [None, None, 0.0, 11.5, 22.5, None]
    assert short["dd"] == [None, None, 0.0, -8.0, -12.0, None]
    assert short["inventory"] == [None, None, 0.0, 0.25, 0.50, None]
    assert short["capital"] == [None, None, 0.0, 750.0, 1400.0, None]
    assert short["weekly"] == [None, None, 45.0, 55.0, 65.0, None]


def test_daily_alpha_and_beta_dashboards_emit_iframe_auto_height_and_valid_js() -> None:
    import re
    import shutil
    import subprocess
    import tempfile
    from alpha_mining.research import alpha_dashboard, beta_dashboard

    beta_html = beta_dashboard.render_dashboard_html(
        batch_date="2026-12-06",
        batch_metrics=[],
        batch_series={},
        ranking_board={"top_ranked": [], "disqualified": [], "ranking_rule": {}},
        all_models_metrics=[],
    )
    alpha_html = alpha_dashboard.render_dashboard_html(
        batch_date="2026-12-06",
        batch_metrics=[],
        all_models_metrics=[],
        ranking_board={"top_ranked": [], "disqualified": [], "ranking_rule": {}},
        batch_series={},
    )

    for label, doc in (("beta_daily", beta_html), ("alpha_daily", alpha_html)):
        assert "writetime-lab-height" in doc, f"{label} missing writetime-lab-height postMessage"
        assert "ResizeObserver" in doc, f"{label} missing ResizeObserver"
        assert "MutationObserver" in doc, f"{label} missing MutationObserver"
        node_bin = shutil.which("node")
        if node_bin:
            scripts = re.findall(r"<script[^>]*>([\s\S]*?)</script>", doc)
            assert scripts, f"{label} missing <script>"
            with tempfile.TemporaryDirectory() as tmp:
                for idx, code in enumerate(scripts):
                    js_file = Path(tmp) / f"{label}_{idx}.js"
                    js_file.write_text(code, encoding="utf-8")
                    res = subprocess.run([node_bin, "--check", str(js_file)], capture_output=True, text=True, check=False)
                    assert res.returncode == 0, f"{label} script[{idx}] syntax error: {res.stderr}"

