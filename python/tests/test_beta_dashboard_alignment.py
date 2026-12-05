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
