#!/usr/bin/env python3
"""Export the live War Room HTML UI as an embeddable template for the standalone Rust `z1-engine` binary."""

from __future__ import annotations

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "python"))

from alpha_mining.live_z1.dashboard_ui import render_dashboard_html  # noqa: E402

CSRF_PLACEHOLDER = "__Z1_CSRF_TOKEN__"


def main() -> int:
    html = render_dashboard_html(CSRF_PLACEHOLDER)
    assert CSRF_PLACEHOLDER in html, "CSRF placeholder missing from rendered War Room HTML"
    out_path = REPO_ROOT / "rust" / "crates" / "z1-runtime" / "assets" / "warroom_ui.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(f"Exported embedded War Room UI asset -> {out_path} ({len(html):,} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
