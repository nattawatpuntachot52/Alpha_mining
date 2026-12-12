#!/usr/bin/env python3
"""Build the unified central GitHub Pages portal (`index.html`) separating Alpha & Beta tracks."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PYTHON_SRC = REPO_ROOT / "python"
if str(PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(PYTHON_SRC))

from alpha_mining.research.model_library import (  # noqa: E402
    collect_model_library_payload,
    render_model_library_html,
)
from alpha_mining.research.portal_hub import (  # noqa: E402
    BETA_SIZING_DIR,
    BETA_SIZING_FILES,
    collect_unified_portal_payload,
    render_unified_portal_html,
)


def _stage_sizing_study(beta_dir: Path, site_root: Path) -> None:
    """Publish only the validated study pair. Never use URL prefixes as filesystem paths."""
    source = beta_dir / BETA_SIZING_DIR
    target = site_root.resolve() / "beta" / BETA_SIZING_DIR
    if target.resolve() != target:
        raise ValueError(f"Unexpected link in Beta sizing study output path: {target}")
    target.mkdir(parents=True, exist_ok=True)
    for name in BETA_SIZING_FILES:
        dest = target / name
        if dest.is_symlink() or (dest.exists() and not dest.is_file()):
            raise ValueError(f"Invalid Beta sizing study output file: {dest}")
        shutil.copyfile(source / name, dest)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build unified Alpha + Beta central portal index.html (and optional Model Library) for GitHub Pages."
    )
    parser.add_argument("--alpha-dir", type=Path, default=REPO_ROOT / "alpha_mining")
    parser.add_argument("--beta-dir", type=Path, default=REPO_ROOT / "beta_mining")
    parser.add_argument("--alpha-prefix", default="alpha")
    parser.add_argument("--beta-prefix", default="beta")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--library-out", type=Path, default=None)
    args = parser.parse_args(argv)

    payload = collect_unified_portal_payload(
        alpha_dir=args.alpha_dir,
        beta_dir=args.beta_dir,
        alpha_prefix=args.alpha_prefix,
        beta_prefix=args.beta_prefix,
    )
    if payload["beta"]["sizing_study_href"]:
        _stage_sizing_study(args.beta_dir, args.out.parent)
        if args.library_out is not None and args.library_out.parent.resolve() != args.out.parent.resolve():
            _stage_sizing_study(args.beta_dir, args.library_out.parent)
    html_text = render_unified_portal_html(payload)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html_text, encoding="utf-8", newline="\n")
    logo_src = PYTHON_SRC / "alpha_mining" / "research" / "assets" / "writetime_logo.png"
    if logo_src.is_file():
        shutil.copyfile(logo_src, args.out.parent / "writetime_logo.png")
    print(
        f"Built unified portal {args.out} "
        f"(Alpha: {payload['alpha']['total_models']} models / {payload['alpha']['total_days']}d, "
        f"Beta: {payload['beta']['total_models']} models / {payload['beta']['total_days']}d)"
    )

    if args.library_out is not None:
        lib_payload = collect_model_library_payload(
            alpha_dir=args.alpha_dir,
            beta_dir=args.beta_dir,
            alpha_prefix=args.alpha_prefix,
            beta_prefix=args.beta_prefix,
        )
        lib_html = render_model_library_html(lib_payload)
        args.library_out.parent.mkdir(parents=True, exist_ok=True)
        args.library_out.write_text(lib_html, encoding="utf-8", newline="\n")
        print(
            f"Built model library {args.library_out} "
            f"(Total: {lib_payload['total_models']} models; "
            f"Alpha: {lib_payload['alpha_count']}, Beta: {lib_payload['beta_count']})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
