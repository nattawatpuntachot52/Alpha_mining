"""Pure-Python Bayesian Ridge Surrogate + UCB Acquisition for Alpha & Beta Mining.

Phase 1 of the ML Research Loop:
- Trains on the full historical Experiment Catalog (both gate-passing AND gate-failing
  trials) without third-party ML dependencies so GitHub Actions CI & daily crons stay
  fast, deterministic, and zero-cost.
- Fits two regularized Bayesian linear models via exact Cholesky decomposition:
    1. Quality Surrogate: predicts risk-adjusted performance + posterior uncertainty sigma(x).
    2. Gate-Pass Surrogate: predicts probability of clearing hard mining gates.
- Ranks unmined candidates via Upper Confidence Bound (UCB) acquisition:
    acq(x) = (mu_quality(x) + kappa * sigma_quality(x)) + pass_weight * (p_pass(x) - base_rate)
- Evaluates itself strictly out-of-sample using chronological walk-forward validation
  (train on trials 0..t-1, predict trial t..t+step) to prevent any look-ahead leakage.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
import math
from typing import Any, Callable, Sequence

from ..research.alpha_spec import AlphaSpec
from ..strategy.lgb154 import parse_beta_model_spec_full


@dataclass(frozen=True)
class SurrogatePrediction:
    """Bayesian surrogate prediction for one unmined candidate."""

    mu_quality: float
    sigma_quality: float
    p_pass: float
    ucb_score: float


@dataclass(frozen=True)
class SurrogateDiagnostics:
    """Honest chronological walk-forward validation metrics for the ML surrogate."""

    domain: str
    n_samples: int
    n_features: int
    base_pass_rate: float
    mean_quality: float
    wf_evaluated: int
    wf_spearman_corr: float
    wf_top_quartile_pass_rate: float
    wf_pass_rate_lift: float
    wf_top_quartile_mean_quality: float
    wf_quality_lift: float
    top_positive_features: tuple[tuple[str, float], ...] = ()
    top_negative_features: tuple[tuple[str, float], ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "domain": self.domain,
            "n_samples": self.n_samples,
            "n_features": self.n_features,
            "base_pass_rate": round(self.base_pass_rate, 4),
            "mean_quality": round(self.mean_quality, 4),
            "wf_evaluated": self.wf_evaluated,
            "wf_spearman_corr": round(self.wf_spearman_corr, 4),
            "wf_top_quartile_pass_rate": round(self.wf_top_quartile_pass_rate, 4),
            "wf_pass_rate_lift": round(self.wf_pass_rate_lift, 4),
            "wf_top_quartile_mean_quality": round(self.wf_top_quartile_mean_quality, 4),
            "wf_quality_lift": round(self.wf_quality_lift, 4),
            "top_positive_features": [
                {"feature": f, "weight": round(w, 4)} for f, w in self.top_positive_features
            ],
            "top_negative_features": [
                {"feature": f, "weight": round(w, 4)} for f, w in self.top_negative_features
            ],
        }


def _cholesky_decompose(matrix: list[list[float]]) -> list[list[float]]:
    """Compute lower-triangular Cholesky factor L such that L @ L.T = matrix."""
    n = len(matrix)
    lower = [[0.0] * n for _ in range(n)]
    for i in range(n):
        row_i = lower[i]
        for j in range(i + 1):
            row_j = lower[j]
            s = 0.0
            for k in range(j):
                s += row_i[k] * row_j[k]
            if i == j:
                diag = matrix[i][i] - s
                if diag <= 1e-12:
                    diag = 1e-12
                row_i[j] = math.sqrt(diag)
            else:
                row_i[j] = (matrix[i][j] - s) / row_j[j]
    return lower


def _solve_lower(lower: list[list[float]], rhs: list[float]) -> list[float]:
    """Solve L z = rhs for z via forward substitution."""
    n = len(lower)
    z = [0.0] * n
    for i in range(n):
        row_i = lower[i]
        s = rhs[i]
        for k in range(i):
            s -= row_i[k] * z[k]
        z[i] = s / row_i[i]
    return z


def _solve_upper_from_lower(lower: list[list[float]], rhs: list[float]) -> list[float]:
    """Solve L.T w = rhs for w via backward substitution."""
    n = len(lower)
    w = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = rhs[i]
        for k in range(i + 1, n):
            s -= lower[k][i] * w[k]
        w[i] = s / lower[i][i]
    return w


def _spearman_corr(xs: Sequence[float], ys: Sequence[float]) -> float:
    """Compute Spearman rank correlation in pure Python (handles ties via mid-ranks)."""
    n = min(len(xs), len(ys))
    if n < 3:
        return 0.0

    def _ranks(vals: Sequence[float]) -> list[float]:
        indexed = sorted(enumerate(vals[:n]), key=lambda kv: kv[1])
        ranks = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and indexed[j + 1][1] == indexed[i][1]:
                j += 1
            avg_r = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[indexed[k][0]] = avg_r
            i = j + 1
        return ranks

    rx = _ranks(xs)
    ry = _ranks(ys)
    mx = sum(rx) / n
    my = sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    dy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if dx <= 1e-12 or dy <= 1e-12:
        return 0.0
    return num / (dx * dy)


class BayesianRidgeSurrogate:
    """Closed-form Ridge Bayesian Linear Regression over sparse named features.

    Model: y ~ N(x^T w, s^2), prior w ~ N(0, (s^2 / alpha) I) (unregularized intercept).
    Provides both posterior mean mu(x) = x^T w and exact predictive std:
        sigma(x) = sqrt(s^2 * x^T (X^T X + alpha I)^(-1) x)
    """

    def __init__(
        self,
        *,
        alpha: float = 6.0,
        min_feature_freq: int = 2,
        max_features: int = 128,
    ) -> None:
        self.alpha = float(max(1e-4, alpha))
        self.min_feature_freq = int(max(1, min_feature_freq))
        self.max_features = int(max(4, max_features))
        self.vocab: list[str] = []
        self._feat_to_idx: dict[str, int] = {}
        self._weights: list[float] = []
        self._chol_lower: list[list[float]] = []
        self._noise_var: float = 1.0
        self._mean_y: float = 0.0
        self._fitted: bool = False

    @property
    def is_fitted(self) -> bool:
        return self._fitted

    def fit(self, feature_dicts: Sequence[dict[str, float]], targets: Sequence[float]) -> "BayesianRidgeSurrogate":
        n = min(len(feature_dicts), len(targets))
        if n < 2:
            self._fitted = False
            self._mean_y = float(targets[0]) if n == 1 else 0.0
            return self

        counts: Counter[str] = Counter()
        for fd in feature_dicts[:n]:
            for k, v in fd.items():
                if v != 0.0 and math.isfinite(v):
                    counts[k] += 1

        # Keep frequent features deterministically sorted (freq desc, name asc)
        eligible = [
            (k, c)
            for k, c in counts.items()
            if c >= self.min_feature_freq and c < n  # drop constant all-1 features (handled by intercept)
        ]
        eligible.sort(key=lambda kv: (-kv[1], kv[0]))
        self.vocab = [k for k, _ in eligible[: self.max_features - 1]]
        self._feat_to_idx = {k: i + 1 for i, k in enumerate(self.vocab)}  # index 0 = intercept
        d = len(self.vocab) + 1

        # Build normal equations A = X^T X + alpha * diag(0, 1, ..., 1), b = X^T y
        a_mat = [[0.0] * d for _ in range(d)]
        b_vec = [0.0] * d
        a_mat[0][0] = 1e-6  # tiny jitter on intercept for numerical stability
        for j in range(1, d):
            a_mat[j][j] = self.alpha

        sparse_rows: list[list[tuple[int, float]]] = []
        y_vals = [float(y) for y in targets[:n]]
        self._mean_y = sum(y_vals) / n

        for fd, y in zip(feature_dicts[:n], y_vals):
            row: list[tuple[int, float]] = [(0, 1.0)]
            for k, v in fd.items():
                idx = self._feat_to_idx.get(k)
                if idx is not None and v != 0.0 and math.isfinite(v):
                    row.append((idx, float(v)))
            sparse_rows.append(row)
            for i_idx, vi in row:
                b_vec[i_idx] += vi * y
                a_row = a_mat[i_idx]
                for j_idx, vj in row:
                    a_row[j_idx] += vi * vj

        lower = _cholesky_decompose(a_mat)
        z_vec = _solve_lower(lower, b_vec)
        w_vec = _solve_upper_from_lower(lower, z_vec)

        sse = 0.0
        for row, y in zip(sparse_rows, y_vals):
            pred = sum(w_vec[idx] * v for idx, v in row)
            err = y - pred
            sse += err * err

        # Effective residual variance (bounded away from zero for valid exploration sigma)
        dof = max(1.0, float(n) - min(float(d) * 0.5, float(n) * 0.5))
        self._noise_var = max(1e-4, sse / dof)
        self._weights = w_vec
        self._chol_lower = lower
        self._fitted = True
        return self

    def predict(self, feature_dict: dict[str, float]) -> tuple[float, float]:
        """Return (posterior_mean, posterior_std) for a candidate feature dict."""
        if not self._fitted:
            return self._mean_y, 1.0
        d = len(self._weights)
        x = [0.0] * d
        x[0] = 1.0
        unseen_bonus = 0.0
        for k, v in feature_dict.items():
            if v == 0.0 or not math.isfinite(v):
                continue
            idx = self._feat_to_idx.get(k)
            if idx is not None:
                x[idx] = float(v)
            else:
                # Novel unseen feature increases epistemic uncertainty cleanly
                unseen_bonus += (float(v) ** 2) / self.alpha

        mu = sum(w * xi for w, xi in zip(self._weights, x))
        z = _solve_lower(self._chol_lower, x)
        quad = sum(zi * zi for zi in z) + unseen_bonus
        sigma = math.sqrt(max(1e-9, self._noise_var * quad))
        return mu, sigma

    def feature_weights(self) -> list[tuple[str, float]]:
        if not self._fitted:
            return []
        return list(zip(self.vocab, self._weights[1:]))


@dataclass
class DualSurrogateRanker:
    """Combines Quality Surrogate + Gate-Pass Probability Surrogate with UCB acquisition."""

    domain: str
    quality_alpha: float = 8.0
    pass_alpha: float = 10.0
    kappa: float = 0.75
    pass_weight: float = 1.5
    min_samples: int = 15
    quality_model: BayesianRidgeSurrogate = field(init=False)
    pass_model: BayesianRidgeSurrogate = field(init=False)
    base_pass_rate: float = 0.5
    mean_quality: float = 0.0
    n_samples: int = 0

    def __post_init__(self) -> None:
        self.quality_model = BayesianRidgeSurrogate(alpha=self.quality_alpha)
        self.pass_model = BayesianRidgeSurrogate(alpha=self.pass_alpha)

    @property
    def is_ready(self) -> bool:
        return self.n_samples >= self.min_samples and self.quality_model.is_fitted and self.pass_model.is_fitted

    def fit(
        self,
        feature_dicts: Sequence[dict[str, float]],
        qualities: Sequence[float],
        passes: Sequence[float],
    ) -> "DualSurrogateRanker":
        n = min(len(feature_dicts), len(qualities), len(passes))
        self.n_samples = n
        if n == 0:
            return self
        q_list = [float(q) for q in qualities[:n]]
        p_list = [1.0 if float(p) > 0.5 else 0.0 for p in passes[:n]]
        self.mean_quality = sum(q_list) / n
        self.base_pass_rate = sum(p_list) / n
        if n >= self.min_samples:
            self.quality_model.fit(feature_dicts[:n], q_list)
            self.pass_model.fit(feature_dicts[:n], p_list)
        return self

    def predict(self, feature_dict: dict[str, float]) -> SurrogatePrediction:
        if not self.is_ready:
            return SurrogatePrediction(
                mu_quality=self.mean_quality,
                sigma_quality=1.0,
                p_pass=self.base_pass_rate,
                ucb_score=self.mean_quality + self.kappa,
            )
        mu_q, sigma_q = self.quality_model.predict(feature_dict)
        mu_p, _sigma_p = self.pass_model.predict(feature_dict)
        p_pass = max(0.05, min(0.98, mu_p))
        ucb = (mu_q + self.kappa * sigma_q) + self.pass_weight * (p_pass - self.base_pass_rate)
        return SurrogatePrediction(
            mu_quality=mu_q,
            sigma_quality=sigma_q,
            p_pass=p_pass,
            ucb_score=ucb,
        )

    def evaluate_walk_forward(
        self,
        feature_dicts: Sequence[dict[str, float]],
        qualities: Sequence[float],
        passes: Sequence[float],
        *,
        min_train: int = 30,
        refit_step: int = 20,
    ) -> SurrogateDiagnostics:
        """Strictly causal chronological walk-forward validation (train < t, predict >= t)."""
        n = min(len(feature_dicts), len(qualities), len(passes))
        q_list = [float(q) for q in qualities[:n]]
        p_list = [1.0 if float(p) > 0.5 else 0.0 for p in passes[:n]]
        base_pass = (sum(p_list) / n) if n else 0.0
        mean_q = (sum(q_list) / n) if n else 0.0

        wf_preds: list[float] = []
        wf_actual_q: list[float] = []
        wf_actual_p: list[float] = []

        step = max(1, int(refit_step))
        start = max(self.min_samples, int(min_train))
        if n > start + 4:
            for t in range(start, n, step):
                end_t = min(n, t + step)
                sub = DualSurrogateRanker(
                    domain=self.domain,
                    quality_alpha=self.quality_alpha,
                    pass_alpha=self.pass_alpha,
                    kappa=0.0,  # evaluate pure exploitation ranking accuracy out-of-sample
                    pass_weight=self.pass_weight,
                    min_samples=self.min_samples,
                ).fit(feature_dicts[:t], q_list[:t], p_list[:t])
                for i in range(t, end_t):
                    pred = sub.predict(feature_dicts[i])
                    wf_preds.append(pred.ucb_score)
                    wf_actual_q.append(q_list[i])
                    wf_actual_p.append(p_list[i])

        wf_n = len(wf_preds)
        if wf_n >= 4:
            order = sorted(range(wf_n), key=lambda i: wf_preds[i], reverse=True)
            top_k = max(1, wf_n // 4)
            top_idx = order[:top_k]
            wf_base_pass = sum(wf_actual_p) / wf_n
            wf_base_q = sum(wf_actual_q) / wf_n
            top_pass = sum(wf_actual_p[i] for i in top_idx) / top_k
            top_q = sum(wf_actual_q[i] for i in top_idx) / top_k
            pass_lift = (top_pass / wf_base_pass) if wf_base_pass > 1e-9 else 1.0
            q_lift = top_q - wf_base_q
            spearman = _spearman_corr(wf_preds, wf_actual_q)
        else:
            top_pass = base_pass
            pass_lift = 1.0
            top_q = mean_q
            q_lift = 0.0
            spearman = 0.0

        weights = sorted(self.quality_model.feature_weights(), key=lambda kv: kv[1], reverse=True)
        top_pos = tuple(weights[:8])
        top_neg = tuple(sorted(weights[-8:], key=lambda kv: kv[1]))

        return SurrogateDiagnostics(
            domain=self.domain,
            n_samples=n,
            n_features=len(self.quality_model.vocab),
            base_pass_rate=base_pass,
            mean_quality=mean_q,
            wf_evaluated=wf_n,
            wf_spearman_corr=spearman,
            wf_top_quartile_pass_rate=top_pass,
            wf_pass_rate_lift=pass_lift,
            wf_top_quartile_mean_quality=top_q,
            wf_quality_lift=q_lift,
            top_positive_features=top_pos,
            top_negative_features=top_neg,
        )


# ---------------------------------------------------------------------------
# Domain Feature Extractors & Target Builders (100% Parity: Catalog <-> Queue)
# ---------------------------------------------------------------------------

def _infer_beta_signal_family(sig_only: str) -> tuple[str, str]:
    """Extract (timeframe, signal_family) from e.g. 'tf15m:spring_hooke_45_-0.5_0.6'."""
    raw = str(sig_only or "").strip().lower()
    if ":" in raw and raw.startswith("tf"):
        tf_part, body = raw.split(":", 1)
        tf = tf_part[2:]
    else:
        tf, body = "1m", raw

    known_prefixes = (
        "gp",
        "choppiness_grid",
        "hurst_vr",
        "amihud_abs",
        "mtf_brake",
        "thermo_grid",
        "asym_skew",
        "squeeze_pulse",
        "hawkes_flow",
        "reynolds_lam",
        "spring_hooke",
        "kinematic_brake",
        "kalman_er",
        "vwap_z",
        "sweep_rev",
        "supertrend",
        "rsi_reversion",
        "rsi_trend",
        "ema",
        "ha",
    )
    fam = body.split("_")[0] if body else "unknown"
    for prefix in known_prefixes:
        if body == prefix or body.startswith(prefix + "_"):
            fam = prefix
            break
    return tf, fam


def _infer_beta_spacing_family(sp_part: str) -> str:
    low = str(sp_part or "").strip().lower()
    if low.startswith("fixed_"):
        return "fixed"
    if low.startswith("atr_"):
        return "atr"
    if low.startswith("parkinson_"):
        return "parkinson"
    if low.startswith("logret_"):
        return "logret"
    if low.startswith("ewma_logret_"):
        return "ewma"
    if low.startswith("inv_step_"):
        return "inv_step"
    if low.startswith("asym_vol_"):
        return "asym_vol"
    if low.startswith("inv_convex_"):
        return "inv_convex"
    return low.split("_")[0] or "unknown"


def _infer_beta_size_family(sz_part: str) -> str:
    low = str(sz_part or "").strip().lower()
    for prefix in ("size_usddd", "size_fixed", "size_usd", "size_prog", "size_invvol", "size_eqpct"):
        if low.startswith(prefix):
            return prefix
    return low.split("_")[0] or "unknown"


def extract_beta_features(record_or_candidate: dict[str, Any]) -> dict[str, float]:
    """Extract identical named feature dict for both mined Beta metrics and unmined candidates."""
    raw_spec = str(record_or_candidate.get("signal_spec") or record_or_candidate.get("spec") or "").strip()
    default_sp = str(record_or_candidate.get("spacing_spec") or record_or_candidate.get("sp_spec") or "fixed_0.2")
    default_tp = str(record_or_candidate.get("tp_mode_label") or record_or_candidate.get("tp_spec") or "net_dyn")
    default_sz = str(record_or_candidate.get("size_spec") or record_or_candidate.get("sz_spec") or "size_fixed_0.02")

    if raw_spec:
        sig_only, sp_part, tp_part, sz_part = parse_beta_model_spec_full(
            raw_spec,
            default_spacing=default_sp,
            default_tp=default_tp,
            default_size=default_sz,
        )
    else:
        sig_only, sp_part, tp_part, sz_part = "", default_sp, default_tp, default_sz

    tf, sig_fam = _infer_beta_signal_family(sig_only)
    if record_or_candidate.get("tf"):
        tf = str(record_or_candidate["tf"]).strip().lower()
    if record_or_candidate.get("sig_family"):
        sig_fam = str(record_or_candidate["sig_family"]).strip().lower()

    sp_spec = str(sp_part).strip().lower()
    sp_fam = str(record_or_candidate.get("sp_family") or _infer_beta_spacing_family(sp_spec)).strip().lower()
    tp_spec = str(tp_part).strip().lower()
    if tp_spec.startswith("net_decay"):
        tp_fam = "net_decay"
    elif tp_spec.startswith("net_dyn"):
        tp_fam = "net_dyn"
    elif tp_spec.startswith("net_fixed"):
        tp_fam = "net_fixed"
    else:
        tp_fam = tp_spec.rsplit("_", 1)[0] if "_" in tp_spec else tp_spec
    sz_spec = str(sz_part).strip().lower()
    sz_fam = _infer_beta_size_family(sz_spec)

    feats: dict[str, float] = {
        f"sig:{sig_fam}": 1.0,
        f"tf:{tf}": 1.0,
        f"sp_fam:{sp_fam}": 1.0,
        f"sp:{sp_spec}": 1.0,
        f"tp_fam:{tp_fam}": 1.0,
        f"tp:{tp_spec}": 1.0,
        f"sz_fam:{sz_fam}": 1.0,
        f"sz:{sz_spec}": 1.0,
        # Key pairwise structural interactions
        f"ix:sig={sig_fam}|sp_fam={sp_fam}": 1.0,
        f"ix:sig={sig_fam}|tf={tf}": 1.0,
        f"ix:sp_fam={sp_fam}|tp_fam={tp_fam}": 1.0,
        f"ix:sp_fam={sp_fam}|sz_fam={sz_fam}": 1.0,
    }
    raw_body = sig_only.split(":", 1)[-1].strip().lower() if sig_only else ""
    if raw_body.startswith("gp_"):
        gp_parts = raw_body.split("_", 3)
        if len(gp_parts) == 4:
            from .symbolic_gp import extract_gp_ast_features

            feats.update(extract_gp_ast_features(gp_parts[3], prefix="gp"))
    return feats


def beta_quality_and_pass(
    metrics: dict[str, Any],
    *,
    max_dd_gate: float = 40.0,
    min_active_pct: float = 70.0,
    max_top5_tail_pct: float = 45.0,
) -> tuple[float, float]:
    """Compute owner-aligned Robust Beta quality score & binary gate-pass label.

    Owner Hierarchy:
      0. Hard Invariant: No liquidation, No selling below entry (`win_rate_pct >= 99.5%`), DD <= gate.
      1. Activity under fixed ammo (`active_trading_pct`) — proves inventory never stalls.
      2. Steady low-tail weekly cashflow (`weekly_median_cf_usd`, low `weekly_cv`, low `weekly_top5_tail_pct`).
      3. Inventory turnover volume (`total_volume_eth`).
    """
    would_liq = bool(metrics.get("would_liquidate", False))
    dd = float(metrics.get("max_drawdown_pct", 100.0))
    cf_usd = float(metrics.get("cashflow_net_usd", 0.0))
    mtm_usd = float(metrics.get("mtm_pnl_usd", 0.0))
    init_cap = max(100.0, float(metrics.get("initial_capital", 10000.0)))
    active_raw = metrics.get("active_trading_pct")
    if active_raw is None:
        active_raw = metrics.get("weekly_positive_cf_pct", 0.0)
    active_pct = float(active_raw or 0.0)
    closed_cnt = int(metrics.get("closed_trades_count", 0))
    win_rate = float(metrics.get("win_rate_pct", 100.0 if closed_cnt == 0 else 0.0))
    no_loss_sell = (closed_cnt == 0) or (win_rate >= 99.5)

    avg_w = float(metrics.get("avg_weekly_cf_usd", 0.0))
    med_w = float(metrics.get("weekly_median_cf_usd", avg_w))
    cv_w = max(0.0, float(metrics.get("weekly_cv", 1.0)))
    tail_raw = metrics.get("weekly_top5_tail_pct")
    tail_pct = float(tail_raw) if tail_raw is not None else 25.0
    wk_cnt = int(metrics.get("weekly_count", 0))
    tail_ok = (wk_cnt < 12) or (tail_pct <= max_top5_tail_pct)

    vol_eth = float(
        metrics.get(
            "total_volume_eth",
            float(metrics.get("buy_volume_eth", 0.0)) + float(metrics.get("sell_volume_eth", 0.0)),
        )
    )

    passed = (
        (not would_liq)
        and no_loss_sell
        and dd <= max_dd_gate
        and mtm_usd > 0.0
        and cf_usd > 0.0
        and active_pct >= min_active_pct
        and tail_ok
    )

    # Owner-aligned composite score: Activity -> Steady Low-Tail Weekly CF -> Volume Turnover -> Risk Guard
    act_frac = max(0.0, min(1.0, active_pct / 100.0))
    steady_weekly = (max(0.0, med_w) / (1.0 + min(cv_w, 10.0))) * max(0.0, 1.0 - min(tail_pct, 100.0) / 100.0)
    # Normalize steady weekly cashflow by capital (10k baseline -> ~10 USD/wk steady ~ 1.0)
    steady_norm = steady_weekly / (init_cap / 1000.0)
    vol_factor = math.log1p(max(0.0, vol_eth)) / math.log(100.0)  # ~1.0 at 100 ETH turnover
    cf_to_dd = ((cf_usd / init_cap) * 100.0) / max(5.0, dd)

    quality = (
        1.6 * (act_frac ** 1.5)
        + 1.8 * steady_norm * (0.4 + 0.6 * act_frac)
        + 0.45 * vol_factor * act_frac
        + 0.35 * cf_to_dd
    )
    if would_liq:
        quality -= 2.5
    if not no_loss_sell:
        quality -= 1.5
    if tail_pct > max_top5_tail_pct and wk_cnt >= 12:
        quality -= (tail_pct - max_top5_tail_pct) * 0.02
    if active_pct < min_active_pct:
        quality -= (min_active_pct - active_pct) * 0.015
    if dd > max_dd_gate:
        quality -= (dd - max_dd_gate) * 0.03
    quality = max(-3.0, min(6.0, quality))
    return quality, (1.0 if passed else 0.0)


def extract_alpha_features(record_or_spec: dict[str, Any] | AlphaSpec) -> dict[str, float]:
    """Extract identical named feature dict for both mined Alpha metrics and unmined AlphaSpecs."""
    if isinstance(record_or_spec, AlphaSpec):
        sym = record_or_spec.symbol.upper()
        tf = record_or_spec.timeframe.lower()
        fam = record_or_spec.family.lower()
        direction = record_or_spec.direction.lower()
        theme = record_or_spec.theme.lower()
        params = record_or_spec.params or {}
    else:
        sym = str(record_or_spec.get("symbol", "")).upper()
        tf = str(record_or_spec.get("timeframe", "")).lower()
        fam = str(record_or_spec.get("family", "")).lower()
        direction = str(record_or_spec.get("direction", "")).lower()
        theme = str(record_or_spec.get("theme", "")).lower()
        params = record_or_spec.get("params") or {}

    feats: dict[str, float] = {
        f"sym:{sym}": 1.0,
        f"tf:{tf}": 1.0,
        f"fam:{fam}": 1.0,
        f"dir:{direction}": 1.0,
        f"ix:sym={sym}|fam={fam}": 1.0,
        f"ix:sym={sym}|tf={tf}": 1.0,
        f"ix:fam={fam}|tf={tf}": 1.0,
        f"ix:fam={fam}|dir={direction}": 1.0,
        f"ix:sym={sym}|dir={direction}": 1.0,
    }
    if theme:
        feats[f"theme:{theme}"] = 1.0
    if isinstance(params, dict):
        if params.get("gate_family"):
            feats[f"comp_gate:{str(params['gate_family']).lower()}"] = 1.0
        if params.get("entry_family"):
            feats[f"comp_entry:{str(params['entry_family']).lower()}"] = 1.0
        if params.get("combine"):
            feats[f"comp_comb:{str(params['combine']).lower()}"] = 1.0
        if params.get("mode"):
            feats[f"param_mode:{fam}:{str(params['mode']).lower()}"] = 1.0
        if fam == "symbolic_gp" and params.get("dna"):
            from .symbolic_gp import extract_gp_ast_features

            feats.update(extract_gp_ast_features(str(params["dna"]), prefix="gp"))
    return feats


def alpha_quality_and_pass(
    metrics: dict[str, Any],
    *,
    max_dd_gate: float = 45.0,
    min_trades: int = 10,
) -> tuple[float, float]:
    """Compute bounded Alpha OOS-first quality score and binary hard-gate pass label."""
    liq = bool(metrics.get("liquidated", False))
    trades = int(metrics.get("trades", 0))
    dd = float(metrics.get("max_drawdown_pct", 100.0))
    oos_ret = float(metrics.get("oos_return_pct", 0.0))
    oos_sr = float(metrics.get("oos_sharpe_ann", 0.0))
    is_sr = float(metrics.get("is_sharpe_ann", 0.0))

    passed = (not liq) and trades >= min_trades and oos_ret > 0.0 and dd <= max_dd_gate

    # OOS-dominant composite quality with mild IS consistency & DD penalty
    sr_clamped = max(-3.0, min(4.0, oos_sr))
    consistency = 0.25 * max(-1.5, min(2.0, min(oos_sr, is_sr)))
    dd_pen = max(0.0, dd - 20.0) * 0.03
    trade_pen = 0.6 if trades < min_trades else 0.0
    liq_pen = 2.0 if liq else 0.0
    quality = sr_clamped + consistency - dd_pen - trade_pen - liq_pen
    quality = max(-3.5, min(5.0, quality))
    return quality, (1.0 if passed else 0.0)


def _trial_sort_key(rec: dict[str, Any]) -> tuple[int, str]:
    return (int(rec.get("trial_number") or 0), str(rec.get("recorded_at_utc") or ""))


def _load_store_records(store: Any) -> list[dict[str, Any]]:
    loader = getattr(store, "load_all_metrics", None) or getattr(store, "load_all_models", None)
    if loader is None:
        return []
    raw = loader()
    items = list(raw.values()) if isinstance(raw, dict) else (list(raw) if isinstance(raw, list) else [])
    out: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, dict):
            out.append(item)
        else:
            lm = getattr(item, "latest_metrics", None)
            if isinstance(lm, dict):
                out.append(lm)
    return out


def build_beta_surrogate_from_store(
    store: Any,
    *,
    kappa: float = 0.75,
    min_samples: int = 15,
    max_dd_gate: float = 40.0,
    min_active_pct: float = 70.0,
) -> tuple[DualSurrogateRanker, list[dict[str, float]], list[float], list[float]]:
    """Load all mined Beta models chronologically (hydrating weekly tail stats) and fit ranker."""
    all_metrics = sorted(_load_store_records(store), key=_trial_sort_key)
    load_series = getattr(store, "load_series", None)
    compute_wk = getattr(store, "compute_weekly_consistency_stats", None)
    feats: list[dict[str, float]] = []
    quals: list[float] = []
    passes: list[float] = []
    for m in all_metrics:
        if not m.get("signal_spec"):
            continue
        rec = m
        if (
            ("weekly_median_cf_usd" not in m or "weekly_top5_tail_pct" not in m)
            and callable(load_series)
            and callable(compute_wk)
            and m.get("model_id")
        ):
            ser = load_series(str(m["model_id"]))
            if isinstance(ser, dict) and ser.get("weekly"):
                rec = dict(m)
                rec.update(compute_wk(ser["weekly"]))
        q, p = beta_quality_and_pass(rec, max_dd_gate=max_dd_gate, min_active_pct=min_active_pct)
        feats.append(extract_beta_features(rec))
        quals.append(q)
        passes.append(p)
    ranker = DualSurrogateRanker(
        domain="beta_mining",
        kappa=kappa,
        min_samples=min_samples,
    ).fit(feats, quals, passes)
    return ranker, feats, quals, passes


def build_alpha_surrogate_from_store(
    store: Any,
    *,
    symbol: str | None = None,
    kappa: float = 0.75,
    min_samples: int = 15,
    max_dd_gate: float = 45.0,
    min_trades: int = 10,
) -> tuple[DualSurrogateRanker, list[dict[str, float]], list[float], list[float]]:
    """Load mined Alpha models chronologically (all symbols for cross-asset sharing) and fit ranker."""
    all_metrics = sorted(_load_store_records(store), key=_trial_sort_key)
    feats: list[dict[str, float]] = []
    quals: list[float] = []
    passes: list[float] = []
    for m in all_metrics:
        if symbol is not None and str(m.get("symbol", "")).upper() != symbol.upper():
            continue
        q, p = alpha_quality_and_pass(m, max_dd_gate=max_dd_gate, min_trades=min_trades)
        feats.append(extract_alpha_features(m))
        quals.append(q)
        passes.append(p)
    ranker = DualSurrogateRanker(
        domain=f"alpha_mining:{symbol.upper()}" if symbol else "alpha_mining",
        kappa=kappa,
        min_samples=min_samples,
    ).fit(feats, quals, passes)
    return ranker, feats, quals, passes
