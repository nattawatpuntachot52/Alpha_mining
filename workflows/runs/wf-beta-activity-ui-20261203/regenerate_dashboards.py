"""Refresh archived UI while preserving each page's original research payload."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "python"))

from alpha_mining.research.beta_dashboard import _safe_inline_json, render_dashboard_html

PAYLOAD = re.compile(r"(?m)^[ \t]*const PAYLOAD = (.+);[ \t]*\r?$")


def extract(text: str) -> tuple[re.Match[str], dict]:
    matches = list(PAYLOAD.finditer(text))
    assert len(matches) == 1, "Expected exactly one embedded payload"
    return matches[0], json.loads(matches[0].group(1))


def research_digest(payload: dict) -> str:
    original = {k: v for k, v in payload.items() if k != "default_min_active_pct"}
    encoded = json.dumps(original, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def non_html_hashes() -> dict[str, str]:
    return {
        p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (ROOT / "beta_mining").rglob("*")
        if p.is_file() and p.suffix != ".html"
    }


def main() -> None:
    before = non_html_hashes()
    pending: list[tuple[Path, str]] = []
    receipts = []
    for page in sorted((ROOT / "beta_mining/daily").glob("*/dashboard.html")):
        _, original = extract(page.read_text(encoding="utf-8"))
        assert original["batch_date"] == page.parent.name
        threshold = original.get("default_min_active_pct", 70.0)
        assert threshold == 70.0, "This repair preserves the existing 70% default"
        board = {
            "generated_at_utc": original["generated_at_utc"],
            "total_trials": original["total_trials"],
            "ranking_rule": {
                "top_n": original["top_n"],
                "hard_gates": {
                    "max_drawdown_pct_limit": original["default_dd_cap"],
                    "min_active_trading_pct": threshold,
                },
            },
            "top_ranked": [{"model_id": mid} for mid in original["top_ranked_ids"]],
        }
        rendered = render_dashboard_html(
            batch_date=original["batch_date"],
            batch_metrics=original["batch_models"],
            all_models_metrics=original["models"],
            ranking_board=board,
            default_tab=original["default_tab"],
            available_dates=original["available_dates"],
            corr_matrix=original["corr_matrix"],
        )
        match, _ = extract(rendered)
        preserved = dict(original, default_min_active_pct=threshold)
        rendered = (
            rendered[:match.start()]
            + "    const PAYLOAD = " + _safe_inline_json(preserved) + ";"
            + rendered[match.end():]
        )
        _, actual = extract(rendered)
        assert all(actual[key] == value for key, value in original.items())
        assert set(actual) - set(original) <= {"default_min_active_pct"}
        assert research_digest(actual) == research_digest(original)
        pending.append((page, rendered))
        receipts.append({
            "date": original["batch_date"],
            "batch_models": len(original["batch_models"]),
            "research_payload_sha256": research_digest(original),
        })
    assert len(pending) == 11, "Review any additional date before expanding this repair"
    for page, rendered in pending:
        page.write_text(rendered, encoding="utf-8", newline="\n")
    assert non_html_hashes() == before, "A non-HTML research file changed"
    result = {
        "pages_refreshed": len(pending),
        "original_payload_values_preserved": True,
        "non_html_files_unchanged": len(before),
        "allowed_payload_addition": {"default_min_active_pct": 70.0},
        "pages": receipts,
    }
    (Path(__file__).parent / "regeneration-check.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in result.items() if k != "pages"}))


if __name__ == "__main__":
    main()
