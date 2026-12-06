"""ML Research Loop CLI — Phase 1 Bayesian Ridge Surrogate Audit & Next-Batch Preview.

Evaluates chronological walk-forward lift on the Beta and Alpha Experiment Catalogs,
lists learned winning/losing structural features, previews ML-UCB next unmined batches,
and writes an inspectable JSON report (`workflows/memory/ml_surrogate_report.json`).
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "python"))

from alpha_mining.ml.surrogate_search import (  # noqa: E402
    build_alpha_surrogate_from_store,
    build_beta_surrogate_from_store,
    extract_alpha_features,
)
from alpha_mining.research.alpha_innovator import generate_novel_alpha_specs  # noqa: E402
from alpha_mining.research.alpha_store import AlphaModelStore  # noqa: E402
from alpha_mining.research.beta_innovator import generate_novel_beta_batch  # noqa: E402
from alpha_mining.research.beta_store import BetaModelStore  # noqa: E402


def build_ml_surrogate_report(
    beta_dir: Path,
    alpha_dir: Path,
    *,
    preview_beta: int = 10,
    preview_alpha_per_symbol: int = 5,
    alpha_symbols: tuple[str, ...] = ("XAUUSD", "ETHUSDT", "NASDAQ"),
) -> dict[str, Any]:
    beta_store = BetaModelStore(beta_dir)
    b_ranker, b_f, b_q, b_p = build_beta_surrogate_from_store(beta_store)
    b_diag = b_ranker.evaluate_walk_forward(b_f, b_q, b_p, min_train=40, refit_step=15)
    b_next = generate_novel_beta_batch(beta_store, preview_beta, use_surrogate=True)

    alpha_store = AlphaModelStore(alpha_dir)
    a_ranker, a_f, a_q, a_p = build_alpha_surrogate_from_store(alpha_store)
    a_diag = a_ranker.evaluate_walk_forward(a_f, a_q, a_p, min_train=80, refit_step=40)

    a_next_by_sym: dict[str, list[dict[str, Any]]] = {}
    for sym in alpha_symbols:
        specs = generate_novel_alpha_specs(alpha_store, sym, preview_alpha_per_symbol, use_surrogate=True)
        rows: list[dict[str, Any]] = []
        for sp in specs:
            pred = a_ranker.predict(extract_alpha_features(sp))
            rows.append(
                {
                    "symbol": sp.symbol,
                    "timeframe": sp.timeframe,
                    "family": sp.family,
                    "direction": sp.direction,
                    "theme": sp.theme,
                    "ml_surrogate": {
                        "mu_quality": round(pred.mu_quality, 4),
                        "sigma_quality": round(pred.sigma_quality, 4),
                        "p_pass": round(pred.p_pass, 4),
                        "ucb_score": round(pred.ucb_score, 4),
                    },
                }
            )
        a_next_by_sym[sym] = rows

    return {
        "schema_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "phase": "phase1_bayesian_ridge_ucb_surrogate",
        "beta": {
            "diagnostics": b_diag.to_dict(),
            "recommended_next_batch": [
                {
                    "model_id": item["model_id"],
                    "signal_spec": item["signal_spec"],
                    "tags": item.get("tags", []),
                    "ml_surrogate": item.get("ml_surrogate"),
                }
                for item in b_next
            ],
        },
        "alpha": {
            "diagnostics": a_diag.to_dict(),
            "recommended_next_by_symbol": a_next_by_sym,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Phase-1 ML Surrogate Search diagnostics & preview.")
    parser.add_argument("--beta-dir", type=Path, default=REPO_ROOT / "beta_mining")
    parser.add_argument("--alpha-dir", type=Path, default=REPO_ROOT / "alpha_mining")
    parser.add_argument("--preview-beta", type=int, default=10)
    parser.add_argument("--preview-alpha", type=int, default=5)
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON report output path.")
    args = parser.parse_args(argv)

    report = build_ml_surrogate_report(
        args.beta_dir,
        args.alpha_dir,
        preview_beta=args.preview_beta,
        preview_alpha_per_symbol=args.preview_alpha,
    )
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    b = report["beta"]["diagnostics"]
    a = report["alpha"]["diagnostics"]
    print(
        f"[Beta  ML Surrogate] n={b['n_samples']} | WF Spearman={b['wf_spearman_corr']:+.3f} | "
        f"Top-Q Pass={b['wf_top_quartile_pass_rate']:.1%} (Lift {b['wf_pass_rate_lift']:.2f}x) | "
        f"Q-Lift={b['wf_quality_lift']:+.3f}"
    )
    print(
        f"[Alpha ML Surrogate] n={a['n_samples']} | WF Spearman={a['wf_spearman_corr']:+.3f} | "
        f"Top-Q Pass={a['wf_top_quartile_pass_rate']:.1%} (Lift {a['wf_pass_rate_lift']:.2f}x) | "
        f"Q-Lift={a['wf_quality_lift']:+.3f}"
    )
    if args.out is not None:
        print(f"Wrote ML surrogate report: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
