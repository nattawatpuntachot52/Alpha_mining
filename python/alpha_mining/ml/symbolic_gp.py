"""Pure-Python Symbolic / Genetic Programming (GP) Signal Formula Discovery Engine.

Evolves strictly causal, dimensionally normalized mathematical signal expressions (`GpNode`)
from raw OHLCV + settled 8h Funding-Rate primitives with zero external dependencies so daily
GitHub Actions mining runs stay free, fast, deterministic, and resistant to overfitting.

Key Guarantees
--------------
1. **Strict Complexity / Anti-Overfit Bounds**:
   - `MAX_TREE_DEPTH = 3` (leaf depth = 0) and `MAX_TREE_NODES = 9`.
   - Parsimony penalty (`0.05 * max(0, node_count - 3)`) favors concise, interpretable formulas.
   - Algebraic canonicalization deduplicates commutative / double-negated / redundant trees.
2. **Causal By Construction**:
   - Compiled post-order stack evaluator (`StreamingGpEvaluator`) processes one closed bar
     `(open, high, low, close, volume, settled_funding)` at a time — zero future bar access.
3. **CLI / Shell / URL Safe DNA**:
   - Prefix hyphen-separated tokens (`^[a-z0-9_]+(-[a-z0-9_]+)*$`, no `:`, `@`, spaces, or `()`),
     bijectively round-tripping between compact DNA and human-readable mathematical formulas.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import hashlib
import math
import random
import re
from typing import Any, Callable, Mapping, Sequence

MAX_TREE_DEPTH = 3
MAX_TREE_NODES = 9
PARSIMONY_COEFF = 0.05

_DNA_TOKEN_RE = re.compile(r"^[a-z0-9_]+$")

# --------------------------------------------------------------------------- Terminal & Operator Vocab

TERMINAL_SPECS: dict[str, tuple[str, tuple[int, ...], str]] = {
    # ATR-normalized velocity: (C_t - C_{t-w}) / (ATR14_t * sqrt(w))
    "ret_4": ("ret", (4,), "ret_z(4)"),
    "ret_8": ("ret", (8,), "ret_z(8)"),
    "ret_16": ("ret", (16,), "ret_z(16)"),
    "ret_32": ("ret", (32,), "ret_z(32)"),
    # Realized volatility squeeze / expansion: ATR_short / ATR_long - 1
    "volr_6_24": ("volr", (6, 24), "vol_ratio(6,24)"),
    "volr_8_32": ("volr", (8, 32), "vol_ratio(8,32)"),
    "volr_12_48": ("volr", (12, 48), "vol_ratio(12,48)"),
    # Relative volume surge: V_t / SMA(V, w) - 1
    "vsurge_12": ("vsurge", (12,), "vol_surge(12)"),
    "vsurge_20": ("vsurge", (20,), "vol_surge(20)"),
    "vsurge_36": ("vsurge", (36,), "vol_surge(36)"),
    # Smoothed wick imbalance: EMA_w((lower_wick - upper_wick) / range) in [-1, +1]
    # Negative = upper-wick rejection / bull-trap distribution; Positive = lower-wick absorption
    "wick_1": ("wick", (1,), "wick_imb(1)"),
    "wick_4": ("wick", (4,), "wick_imb(4)"),
    "wick_12": ("wick", (12,), "wick_imb(12)"),
    # Signed directional path efficiency: (C_t - C_{t-w}) / sum(|dC|) in [-1, +1]
    "eff_8": ("eff", (8,), "body_eff(8)"),
    "eff_16": ("eff", (16,), "body_eff(16)"),
    "eff_32": ("eff", (32,), "body_eff(32)"),
    # Rolling Z-score of latest settled 8h funding rate (crowded-Long fragility when >> 0)
    "fundz_9": ("fundz", (9,), "funding_z(9)"),
    "fundz_21": ("fundz", (21,), "funding_z(21)"),
    "fundz_42": ("fundz", (42,), "funding_z(42)"),
}

TERMINALS_WITH_FUNDING: tuple[str, ...] = tuple(TERMINAL_SPECS.keys())
TERMINALS_NO_FUNDING: tuple[str, ...] = tuple(k for k in TERMINAL_SPECS if not k.startswith("fundz_"))

# Same-family terminal neighbors for point window mutation
_TERMINAL_FAMILY_MAP: dict[str, tuple[str, ...]] = {}
for _tk, (_fam, _p, _lbl) in TERMINAL_SPECS.items():
    _TERMINAL_FAMILY_MAP.setdefault(_fam, ())
for _fam in list(_TERMINAL_FAMILY_MAP):
    _TERMINAL_FAMILY_MAP[_fam] = tuple(k for k, v in TERMINAL_SPECS.items() if v[0] == _fam)

UNARY_OPS: tuple[str, ...] = (
    "neg",
    "tanh",
    "ema8",
    "ema20",
    "diff4",
    "zs24",
    "gt05",
    "gt10",
    "ltm05",
)

BINARY_OPS: tuple[str, ...] = (
    "add",
    "sub",
    "mul",
    "min2",
    "max2",
)

COMMUTATIVE_OPS: frozenset[str] = frozenset({"add", "mul", "min2", "max2"})
GATE_OPS: frozenset[str] = frozenset({"gt05", "gt10", "ltm05"})
STATEFUL_UNARY_OPS: frozenset[str] = frozenset({"ema8", "ema20", "diff4", "zs24"})

OP_ARITY: dict[str, int] = {
    **{k: 0 for k in TERMINAL_SPECS},
    **{op: 1 for op in UNARY_OPS},
    **{op: 2 for op in BINARY_OPS},
}


class SymbolicGpError(ValueError):
    """Raised when a Symbolic GP DNA string or AST violates structural or complexity rules."""


def _clamp(val: float, lo: float, hi: float) -> float:
    if not math.isfinite(val):
        return 0.0
    if val < lo:
        return lo
    if val > hi:
        return hi
    return val


@dataclass(frozen=True)
class GpNode:
    """Immutable Symbolic Expression Tree node."""

    op: str
    children: tuple["GpNode", ...] = ()

    def __post_init__(self) -> None:
        arity = OP_ARITY.get(self.op)
        if arity is None:
            raise SymbolicGpError(f"unknown GP token {self.op!r}")
        if len(self.children) != arity:
            raise SymbolicGpError(f"GP token {self.op!r} expects {arity} children, got {len(self.children)}")

    @property
    def is_terminal(self) -> bool:
        return not self.children

    @property
    def depth(self) -> int:
        if not self.children:
            return 0
        return 1 + max(c.depth for c in self.children)

    @property
    def node_count(self) -> int:
        return 1 + sum(c.node_count for c in self.children)

    def to_tokens(self) -> list[str]:
        out = [self.op]
        for child in self.children:
            out.extend(child.to_tokens())
        return out

    def to_dna(self) -> str:
        return "-".join(self.to_tokens())

    def terminals_used(self) -> tuple[str, ...]:
        seen: set[str] = set()
        ordered: list[str] = []
        for tok in self.to_tokens():
            if tok in TERMINAL_SPECS and tok not in seen:
                seen.add(tok)
                ordered.append(tok)
        return tuple(ordered)

    def operators_used(self) -> tuple[str, ...]:
        seen: set[str] = set()
        ordered: list[str] = []
        for tok in self.to_tokens():
            if tok not in TERMINAL_SPECS and tok not in seen:
                seen.add(tok)
                ordered.append(tok)
        return tuple(ordered)

    def warmup_bars(self) -> int:
        w = 14
        for term in self.terminals_used():
            _fam, params, _lbl = TERMINAL_SPECS[term]
            w = max(w, max(params))
        if "zs24" in self.operators_used():
            w += 24
        elif "ema20" in self.operators_used():
            w += 20
        elif "ema8" in self.operators_used():
            w += 8
        elif "diff4" in self.operators_used():
            w += 4
        return w


def parsimony_penalty(node: GpNode, coeff: float = PARSIMONY_COEFF) -> float:
    """Complexity penalty favoring compact, economically readable formulas."""
    return float(coeff) * max(0, node.node_count - 3)


def parse_gp_dna(
    dna: str,
    *,
    max_depth: int = MAX_TREE_DEPTH,
    max_nodes: int = MAX_TREE_NODES,
) -> GpNode:
    """Parse a hyphen-delimited prefix GP DNA string and enforce complexity bounds."""
    clean = dna.strip().lower()
    if not clean:
        raise SymbolicGpError("empty GP DNA string")
    tokens = clean.split("-")
    for tok in tokens:
        if not _DNA_TOKEN_RE.fullmatch(tok) or tok not in OP_ARITY:
            raise SymbolicGpError(f"unknown or unsafe GP token {tok!r} in DNA {dna!r}")

    idx = 0

    def _parse() -> GpNode:
        nonlocal idx
        if idx >= len(tokens):
            raise SymbolicGpError(f"truncated GP DNA {dna!r}")
        op = tokens[idx]
        idx += 1
        arity = OP_ARITY[op]
        if arity == 0:
            return GpNode(op)
        if arity == 1:
            return GpNode(op, (_parse(),))
        left = _parse()
        right = _parse()
        return GpNode(op, (left, right))

    root = _parse()
    if idx != len(tokens):
        raise SymbolicGpError(f"trailing tokens {tokens[idx:]!r} in GP DNA {dna!r}")
    validate_gp_tree(root, max_depth=max_depth, max_nodes=max_nodes)
    return root


def validate_gp_tree(
    node: GpNode,
    *,
    max_depth: int = MAX_TREE_DEPTH,
    max_nodes: int = MAX_TREE_NODES,
) -> None:
    """Enforce strict tree depth and total node caps against overfitting."""
    if node.depth > max_depth:
        raise SymbolicGpError(f"GP tree depth {node.depth} exceeds max_depth={max_depth}: {node.to_dna()}")
    if node.node_count > max_nodes:
        raise SymbolicGpError(f"GP tree node_count {node.node_count} exceeds max_nodes={max_nodes}: {node.to_dna()}")


def canonicalize_tree(node: GpNode) -> GpNode:
    """Algebraically simplify redundant wrappers and sort commutative branches."""
    if node.is_terminal:
        return node
    children = tuple(canonicalize_tree(c) for c in node.children)
    op = node.op

    if len(children) == 1:
        child = children[0]
        if op == "neg" and child.op == "neg":
            return child.children[0]
        if op == "tanh" and child.op == "tanh":
            return child
        if op in GATE_OPS and child.op in GATE_OPS:
            return child
        return GpNode(op, (child,))

    left, right = children
    if op in {"add", "min2", "max2"} and left.to_dna() == right.to_dna():
        return left
    if op in COMMUTATIVE_OPS and left.to_dna() > right.to_dna():
        left, right = right, left
    return GpNode(op, (left, right))


def is_nontrivial_tree(
    node: GpNode,
    *,
    allow_funding: bool = True,
    max_depth: int = MAX_TREE_DEPTH,
    max_nodes: int = MAX_TREE_NODES,
) -> bool:
    """Reject constant-zero, self-canceling, pure-binary-gate, or out-of-bounds trees."""
    if node.depth > max_depth or node.node_count > max_nodes:
        return False
    if not allow_funding and any(t.startswith("fundz_") for t in node.terminals_used()):
        return False
    # Root cannot be a 0/1 gate indicator alone (must produce signed directional signal)
    if node.op in GATE_OPS:
        return False

    def _walk(cur: GpNode) -> bool:
        if cur.is_terminal:
            return True
        if len(cur.children) == 2:
            a_dna = cur.children[0].to_dna()
            b_dna = cur.children[1].to_dna()
            if cur.op == "sub" and a_dna == b_dna:
                return False
            if cur.op == "add":
                if cur.children[0].op == "neg" and cur.children[0].children[0].to_dna() == b_dna:
                    return False
                if cur.children[1].op == "neg" and cur.children[1].children[0].to_dna() == a_dna:
                    return False
            if cur.op == "mul" and (cur.children[0].op in GATE_OPS and cur.children[1].op in GATE_OPS):
                return False
        return all(_walk(c) for c in cur.children)

    return _walk(node)


def format_gp_formula(node_or_dna: GpNode | str, *, compact: bool = False) -> str:
    """Render a GpNode or DNA string into a clean human-readable mathematical formula."""
    node = parse_gp_dna(node_or_dna) if isinstance(node_or_dna, str) else node_or_dna

    def _fmt(cur: GpNode) -> str:
        if cur.is_terminal:
            if compact:
                return cur.op.replace("vsurge_", "vs").replace("fundz_", "fz").replace("volr_", "vr")
            return TERMINAL_SPECS[cur.op][2]
        if len(cur.children) == 1:
            inner = _fmt(cur.children[0])
            op = cur.op
            if op == "neg":
                return f"-({inner})" if len(cur.children[0].children) == 2 else f"-{inner}"
            if op == "tanh":
                return f"tanh({inner})"
            if op == "ema8":
                return f"EMA8({inner})"
            if op == "ema20":
                return f"EMA20({inner})"
            if op == "diff4":
                return f"Δ4({inner})"
            if op == "zs24":
                return f"Z24({inner})"
            if op == "gt05":
                return f"I({inner}>0.5)"
            if op == "gt10":
                return f"I({inner}>1.0)"
            if op == "ltm05":
                return f"I({inner}<-0.5)"
        left, right = _fmt(cur.children[0]), _fmt(cur.children[1])
        op = cur.op
        if op == "add":
            return f"0.5·({left} + {right})" if not compact else f"({left}+{right})/2"
        if op == "sub":
            return f"0.5·({left} - {right})" if not compact else f"({left}-{right})/2"
        if op == "mul":
            return f"({left} × {right})"
        if op == "min2":
            return f"min({left}, {right})"
        if op == "max2":
            return f"max({left}, {right})"
        return f"{op}({left}, {right})"

    return _fmt(node)


# --------------------------------------------------------------------------- Causal Streaming Evaluator


class _RollingMeanStd:
    """O(1) causal rolling Z-score helper."""

    __slots__ = ("_win", "_buf", "_sum", "_sum2")

    def __init__(self, window: int) -> None:
        self._win = max(2, int(window))
        self._buf: deque[float] = deque()
        self._sum = 0.0
        self._sum2 = 0.0

    def reset(self) -> None:
        self._buf.clear()
        self._sum = 0.0
        self._sum2 = 0.0

    def step_z(self, x: float) -> float:
        v = x if math.isfinite(x) else 0.0
        self._buf.append(v)
        self._sum += v
        self._sum2 += v * v
        if len(self._buf) > self._win:
            old = self._buf.popleft()
            self._sum -= old
            self._sum2 -= old * old
        n = len(self._buf)
        if n < min(4, self._win):
            return 0.0
        mean = self._sum / n
        var = max(0.0, self._sum2 / n - mean * mean)
        std = math.sqrt(var)
        if std <= 1e-8:
            return 0.0
        return _clamp((v - mean) / std, -4.0, 4.0)


class _UnaryStateOp:
    """Stateful causal unary AST node tracker (`ema8`, `ema20`, `diff4`, `zs24`)."""

    __slots__ = ("_kind", "_alpha", "_ema", "_hist", "_z")

    def __init__(self, kind: str) -> None:
        self._kind = kind
        self._alpha = 2.0 / 9.0 if kind == "ema8" else (2.0 / 21.0 if kind == "ema20" else 0.0)
        self._ema: float | None = None
        self._hist: deque[float] = deque(maxlen=4) if kind == "diff4" else deque()
        self._z: _RollingMeanStd | None = _RollingMeanStd(24) if kind == "zs24" else None

    def reset(self) -> None:
        self._ema = None
        self._hist.clear()
        if self._z is not None:
            self._z.reset()

    def step(self, x: float) -> float:
        k = self._kind
        if k in {"ema8", "ema20"}:
            if self._ema is None:
                self._ema = x
            else:
                self._ema = self._alpha * x + (1.0 - self._alpha) * self._ema
            return _clamp(self._ema, -5.0, 5.0)
        if k == "diff4":
            prev = self._hist[0] if len(self._hist) == 4 else x
            self._hist.append(x)
            return _clamp(x - prev, -5.0, 5.0)
        if self._z is not None:
            return self._z.step_z(x)
        return x


class StreamingGpEvaluator:
    """Compiled post-order stack evaluator processing strictly closed bars one at a time."""

    def __init__(self, node_or_dna: GpNode | str) -> None:
        self.node = parse_gp_dna(node_or_dna) if isinstance(node_or_dna, str) else node_or_dna
        validate_gp_tree(self.node)
        self._terms = self.node.terminals_used()
        self._warmup = max(6, min(self.node.warmup_bars(), 48))

        # Determine required rolling primitives from terminals actually present
        self._ret_windows: set[int] = set()
        self._atr_periods: set[int] = {14}
        self._volr_pairs: list[tuple[str, int, int]] = []
        self._vsurge_windows: list[tuple[str, int]] = []
        self._wick_windows: list[tuple[str, int]] = []
        self._eff_windows: list[tuple[str, int]] = []
        self._fund_windows: list[tuple[str, int]] = []

        for t in self._terms:
            fam, params, _ = TERMINAL_SPECS[t]
            if fam == "ret":
                self._ret_windows.add(params[0])
            elif fam == "volr":
                self._atr_periods.add(params[0])
                self._atr_periods.add(params[1])
                self._volr_pairs.append((t, params[0], params[1]))
            elif fam == "vsurge":
                self._vsurge_windows.append((t, params[0]))
            elif fam == "wick":
                self._wick_windows.append((t, params[0]))
            elif fam == "eff":
                self._eff_windows.append((t, params[0]))
                self._ret_windows.add(params[0])
            elif fam == "fundz":
                self._fund_windows.append((t, params[0]))

        self._max_close_hist = max([1, *self._ret_windows, *(w for _, w in self._eff_windows)]) + 1

        # Compile AST into flat post-order stack instructions: (kind, token, stateful_index)
        self._instructions: list[tuple[int, str, int]] = []
        self._stateful_ops: list[_UnaryStateOp] = []
        self._compile_postorder(self.node)
        self.reset()

    def _compile_postorder(self, cur: GpNode) -> None:
        for child in cur.children:
            self._compile_postorder(child)
        if cur.is_terminal:
            self._instructions.append((0, cur.op, -1))
        elif len(cur.children) == 1:
            if cur.op in STATEFUL_UNARY_OPS:
                s_idx = len(self._stateful_ops)
                self._stateful_ops.append(_UnaryStateOp(cur.op))
                self._instructions.append((1, cur.op, s_idx))
            else:
                self._instructions.append((1, cur.op, -1))
        else:
            self._instructions.append((2, cur.op, -1))

    def reset(self) -> None:
        self._count = 0
        self._prev_close: float | None = None
        self._closes: deque[float] = deque(maxlen=self._max_close_hist)
        self._abs_dcs: dict[int, deque[float]] = {w: deque() for _, w in self._eff_windows}
        self._abs_dc_sums: dict[int, float] = {w: 0.0 for _, w in self._eff_windows}
        self._atr_vals: dict[int, float] = {}
        self._tr_seeds: dict[int, list[float]] = {p: [] for p in self._atr_periods}
        self._vol_bufs: dict[int, deque[float]] = {w: deque() for _, w in self._vsurge_windows}
        self._vol_sums: dict[int, float] = {w: 0.0 for _, w in self._vsurge_windows}
        self._wick_emas: dict[int, float | None] = {w: None for _, w in self._wick_windows}
        self._fund_zs: dict[int, _RollingMeanStd] = {w: _RollingMeanStd(w) for _, w in self._fund_windows}
        for op in self._stateful_ops:
            op.reset()

    def step(
        self,
        open_: float,
        high: float,
        low: float,
        close: float,
        volume: float = 0.0,
        settled_funding: float = 0.0,
    ) -> float:
        """Advance strictly by one closed bar and return normalized signal score `S_t`."""
        self._count += 1
        tr = (
            high - low
            if self._prev_close is None
            else max(high - low, abs(high - self._prev_close), abs(low - self._prev_close))
        )
        abs_dc = 0.0 if self._prev_close is None else abs(close - self._prev_close)
        self._prev_close = close
        self._closes.append(close)

        # Update Wilder ATRs
        for p in self._atr_periods:
            if p not in self._atr_vals:
                buf = self._tr_seeds[p]
                buf.append(tr)
                if len(buf) == p:
                    self._atr_vals[p] = sum(buf) / p
            else:
                self._atr_vals[p] = (self._atr_vals[p] * (p - 1) + tr) / p

        # Update path sums for directional efficiency
        for _t, w in self._eff_windows:
            q = self._abs_dcs[w]
            q.append(abs_dc)
            self._abs_dc_sums[w] += abs_dc
            if len(q) > w:
                self._abs_dc_sums[w] -= q.popleft()

        # Update volume SMAs
        v_clean = max(0.0, volume if math.isfinite(volume) else 0.0)
        for _t, w in self._vsurge_windows:
            vq = self._vol_bufs[w]
            vq.append(v_clean)
            self._vol_sums[w] += v_clean
            if len(vq) > w:
                self._vol_sums[w] -= vq.popleft()

        # Update wick imbalance EMAs
        rng = max(high - low, 1e-9)
        body_lo = min(open_, close)
        body_hi = max(open_, close)
        raw_wick = ((body_lo - low) - (high - body_hi)) / rng
        for _t, w in self._wick_windows:
            if w <= 1 or self._wick_emas[w] is None:
                self._wick_emas[w] = raw_wick
            else:
                alpha = 2.0 / (w + 1.0)
                self._wick_emas[w] = alpha * raw_wick + (1.0 - alpha) * self._wick_emas[w]

        # Compute terminal values
        tvals: dict[str, float] = {}
        atr14 = self._atr_vals.get(14, 0.0)
        n_cl = len(self._closes)
        for w in self._ret_windows:
            key = f"ret_{w}"
            if key in TERMINAL_SPECS:
                if n_cl > w and atr14 > 1e-9:
                    dc = close - self._closes[n_cl - 1 - w]
                    tvals[key] = _clamp(dc / (atr14 * math.sqrt(w)), -5.0, 5.0)
                else:
                    tvals[key] = 0.0

        for t, s_p, l_p in self._volr_pairs:
            a_s = self._atr_vals.get(s_p, 0.0)
            a_l = self._atr_vals.get(l_p, 0.0)
            tvals[t] = _clamp(a_s / a_l - 1.0, -3.0, 3.0) if a_l > 1e-9 and a_s > 0.0 else 0.0

        for t, w in self._vsurge_windows:
            vq = self._vol_bufs[w]
            mean_v = self._vol_sums[w] / len(vq) if vq else 0.0
            tvals[t] = _clamp(v_clean / mean_v - 1.0, -2.0, 5.0) if mean_v > 1e-9 else 0.0

        for t, w in self._wick_windows:
            tvals[t] = _clamp(self._wick_emas[w] or 0.0, -1.0, 1.0)

        for t, w in self._eff_windows:
            denom = self._abs_dc_sums[w]
            if n_cl > w and denom > 1e-9:
                tvals[t] = _clamp((close - self._closes[n_cl - 1 - w]) / denom, -1.0, 1.0)
            else:
                tvals[t] = 0.0

        for t, w in self._fund_windows:
            tvals[t] = self._fund_zs[w].step_z(settled_funding)

        # Execute compiled post-order stack program
        stack: list[float] = []
        for kind, op, s_idx in self._instructions:
            if kind == 0:
                stack.append(tvals.get(op, 0.0))
            elif kind == 1:
                x = stack.pop()
                if s_idx >= 0:
                    stack.append(self._stateful_ops[s_idx].step(x))
                elif op == "neg":
                    stack.append(-x)
                elif op == "tanh":
                    stack.append(math.tanh(_clamp(x, -20.0, 20.0)))
                elif op == "gt05":
                    stack.append(1.0 if x > 0.5 else 0.0)
                elif op == "gt10":
                    stack.append(1.0 if x > 1.0 else 0.0)
                elif op == "ltm05":
                    stack.append(1.0 if x < -0.5 else 0.0)
                else:
                    stack.append(x)
            else:
                b = stack.pop()
                a = stack.pop()
                if op == "add":
                    stack.append(_clamp(0.5 * (a + b), -5.0, 5.0))
                elif op == "sub":
                    stack.append(_clamp(0.5 * (a - b), -5.0, 5.0))
                elif op == "mul":
                    stack.append(_clamp(a * b, -5.0, 5.0))
                elif op == "min2":
                    stack.append(a if a <= b else b)
                elif op == "max2":
                    stack.append(a if a >= b else b)
                else:
                    stack.append(0.0)

        if self._count < self._warmup:
            return 0.0
        return _clamp(stack[-1] if stack else 0.0, -5.0, 5.0)


def align_causal_funding_to_bars(
    close_times_ms: Sequence[int],
    funding_rates_8h: Mapping[int, float] | None,
) -> tuple[float, ...]:
    """Align latest settled 8h funding rate (`funding_ts_ms <= bar_close_ms`) to each bar with zero lookahead."""
    if not funding_rates_8h or not close_times_ms:
        return ()
    sorted_items = sorted((int(ts), float(rate)) for ts, rate in funding_rates_8h.items() if math.isfinite(float(rate)))
    if not sorted_items:
        return ()
    out: list[float] = []
    f_idx = 0
    n_f = len(sorted_items)
    cur_rate = 0.0
    for close_ms in close_times_ms:
        while f_idx < n_f and sorted_items[f_idx][0] <= close_ms:
            cur_rate = sorted_items[f_idx][1]
            f_idx += 1
        out.append(cur_rate)
    return tuple(out)


def evaluate_gp_series(
    open_s: Sequence[float],
    high_s: Sequence[float],
    low_s: Sequence[float],
    close_s: Sequence[float],
    vol_s: Sequence[float] = (),
    fund_s: Sequence[float] = (),
    *,
    node_or_dna: GpNode | str,
) -> list[float]:
    """Evaluate a Symbolic GP formula across an entire OHLCV(+funding) series causally."""
    ev = StreamingGpEvaluator(node_or_dna)
    n = len(close_s)
    has_v = len(vol_s) == n
    has_f = len(fund_s) == n
    out = [0.0] * n
    for i in range(n):
        out[i] = ev.step(
            open_s[i],
            high_s[i],
            low_s[i],
            close_s[i],
            vol_s[i] if has_v else 0.0,
            fund_s[i] if has_f else 0.0,
        )
    return out


# --------------------------------------------------------------------------- Seed Library & Genetic Operators

# Curated Generation-0 seed trees grounded in microstructure, funding crowding, and grid/trend timing:
# Negative score => Downside breakdown / distribution regime (-1 directional signal / pause Beta Buy Grid & arm TP sells).
# Positive score => Healthy support / lower-wick absorption (+1 directional signal / arm Beta Buy Grid).
SEED_GP_DNAS_WITH_FUNDING: tuple[str, ...] = (
    # Crowded positive funding + upper-wick bull-trap rejection -> sharp downside cascade hazard
    "sub-wick_4-tanh-fundz_21",
    # Volatility expansion + downward efficiency gated by abnormal volume surge
    "mul-eff_16-gt05-vsurge_20",
    # Crowded leveraged Longs (`fundz_21 > 0.5`) magnifying downward velocity
    "sub-ret_8-mul-tanh-fundz_21-gt05-volr_8_32",
    # Upper-wick distribution (`wick_4 < 0`) reinforced by negative momentum impulse
    "add-wick_4-tanh-ret_8",
    # Vol squeeze -> downside/upside directional efficiency breakout
    "mul-eff_8-gt05-volr_6_24",
    # Smoothed wick absorption minus funding crowding
    "ema8-sub-wick_12-tanh-fundz_42",
    # Rate-of-change acceleration (`diff4`) of directional efficiency gated by volume
    "mul-tanh-diff4-eff_16-gt05-vsurge_12",
    # Z-scored return exhaustion vs wick rejection confirmation
    "add-wick_1-zs24-ret_16",
    # Conservative confirmation (`min2` on downside) between momentum and efficiency
    "add-eff_32-mul-wick_4-gt05-vsurge_36",
    # Funding crowding reversal impulse
    "sub-ema8-ret_16-tanh-fundz_9",
)

SEED_GP_DNAS_NO_FUNDING: tuple[str, ...] = (
    "mul-eff_16-gt05-vsurge_20",
    "add-wick_4-tanh-ret_8",
    "mul-eff_8-gt05-volr_6_24",
    "mul-tanh-diff4-eff_16-gt05-vsurge_12",
    "add-wick_1-zs24-ret_16",
    "add-eff_32-mul-wick_4-gt05-vsurge_36",
    "sub-ema8-wick_4-mul-ret_4-ltm05-volr_8_32",
    "ema8-add-eff_16-wick_12",
    "mul-zs24-ret_8-gt05-volr_12_48",
    "add-tanh-ret_32-mul-wick_4-gt05-vsurge_20",
)


def random_gp_tree(
    rng: random.Random,
    *,
    allow_funding: bool = True,
    max_depth: int = MAX_TREE_DEPTH,
    grow_prob: float = 0.35,
) -> GpNode:
    """Sample a random valid, canonicalized Symbolic GP expression tree (`ramped half-and-half`)."""
    terms = TERMINALS_WITH_FUNDING if allow_funding else TERMINALS_NO_FUNDING
    non_gate_unary = tuple(op for op in UNARY_OPS if op not in GATE_OPS)

    def _gen(depth_left: int, is_root: bool) -> GpNode:
        if depth_left <= 0 or (not is_root and rng.random() < grow_prob):
            return GpNode(rng.choice(terms))
        if rng.random() < 0.42:
            u_choices = non_gate_unary if is_root else UNARY_OPS
            op = rng.choice(u_choices)
            return GpNode(op, (_gen(depth_left - 1, False),))
        b_op = rng.choice(BINARY_OPS)
        left = _gen(depth_left - 1, False)
        right = _gen(depth_left - 1, False)
        return GpNode(b_op, (left, right))

    for _ in range(40):
        target_d = rng.randint(1, max(1, max_depth))
        cand = canonicalize_tree(_gen(target_d, True))
        if is_nontrivial_tree(cand, allow_funding=allow_funding, max_depth=max_depth):
            return cand
    return canonicalize_tree(parse_gp_dna(SEED_GP_DNAS_NO_FUNDING[0]))


def _collect_subtrees(node: GpNode, path: tuple[int, ...] = ()) -> list[tuple[tuple[int, ...], GpNode]]:
    items = [(path, node)]
    for idx, child in enumerate(node.children):
        items.extend(_collect_subtrees(child, (*path, idx)))
    return items


def _replace_at_path(node: GpNode, path: tuple[int, ...], replacement: GpNode) -> GpNode:
    if not path:
        return replacement
    head, *rest = path
    new_children = list(node.children)
    new_children[head] = _replace_at_path(new_children[head], tuple(rest), replacement)
    return GpNode(node.op, tuple(new_children))


def crossover_trees(
    parent_a: GpNode,
    parent_b: GpNode,
    rng: random.Random,
    *,
    allow_funding: bool = True,
    max_depth: int = MAX_TREE_DEPTH,
    max_nodes: int = MAX_TREE_NODES,
) -> GpNode:
    """Subtree crossover grafting a mechanism from `parent_b` into `parent_a` within complexity caps."""
    sites_a = _collect_subtrees(parent_a)
    sites_b = _collect_subtrees(parent_b)
    rng.shuffle(sites_a)
    rng.shuffle(sites_b)
    for path_a, _sub_a in sites_a:
        max_sub_depth = max_depth - len(path_a)
        if max_sub_depth < 0:
            continue
        for _path_b, sub_b in sites_b:
            if sub_b.depth > max_sub_depth:
                continue
            if not path_a and sub_b.op in GATE_OPS:
                continue
            raw_child = _replace_at_path(parent_a, path_a, sub_b)
            cand = canonicalize_tree(raw_child)
            if (
                cand.to_dna() not in {parent_a.to_dna(), parent_b.to_dna()}
                and is_nontrivial_tree(cand, allow_funding=allow_funding, max_depth=max_depth, max_nodes=max_nodes)
            ):
                return cand
    return mutate_tree(parent_a, rng, allow_funding=allow_funding, max_depth=max_depth, max_nodes=max_nodes)


def mutate_tree(
    parent: GpNode,
    rng: random.Random,
    *,
    allow_funding: bool = True,
    max_depth: int = MAX_TREE_DEPTH,
    max_nodes: int = MAX_TREE_NODES,
) -> GpNode:
    """Mutate window horizon, terminal primitive, operator, or small subtree within complexity caps."""
    terms = TERMINALS_WITH_FUNDING if allow_funding else TERMINALS_NO_FUNDING
    non_gate_unary = tuple(op for op in UNARY_OPS if op not in GATE_OPS)

    for _ in range(30):
        sites = _collect_subtrees(parent)
        path, target = rng.choice(sites)
        depth_budget = max_depth - len(path)
        mode = rng.random()

        if target.is_terminal:
            if mode < 0.55:
                # Horizon/window mutation within same economic family (e.g. ret_8 -> ret_16)
                fam = TERMINAL_SPECS[target.op][0]
                peers = [k for k in _TERMINAL_FAMILY_MAP[fam] if k != target.op and (allow_funding or not k.startswith("fundz_"))]
                rep = GpNode(rng.choice(peers)) if peers else GpNode(rng.choice(terms))
            elif mode < 0.85 or depth_budget <= 0:
                # Cross-family terminal swap (e.g. ret_8 -> wick_4 or fundz_21)
                rep = GpNode(rng.choice(terms))
            else:
                # Wrap terminal in a causal unary transform
                u_op = rng.choice(non_gate_unary if not path else UNARY_OPS)
                rep = GpNode(u_op, (target,))
        elif len(target.children) == 1:
            if mode < 0.65:
                pool = non_gate_unary if not path else UNARY_OPS
                others = [u for u in pool if u != target.op]
                rep = GpNode(rng.choice(others or pool), target.children)
            else:
                # Hoist child (simplification / pruning mutation!)
                rep = target.children[0]
        else:
            if mode < 0.60:
                others = [b for b in BINARY_OPS if b != target.op]
                rep = GpNode(rng.choice(others), target.children)
            elif mode < 0.80:
                # Prune one branch to fight bloat
                rep = rng.choice(target.children)
            else:
                rep = random_gp_tree(rng, allow_funding=allow_funding, max_depth=max(1, depth_budget))

        cand = canonicalize_tree(_replace_at_path(parent, path, rep))
        if cand.to_dna() != parent.to_dna() and is_nontrivial_tree(
            cand, allow_funding=allow_funding, max_depth=max_depth, max_nodes=max_nodes
        ):
            return cand

    return random_gp_tree(rng, allow_funding=allow_funding, max_depth=max_depth)


def _deterministic_rng(*parts: Any) -> random.Random:
    digest = hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def _tournament_pick(
    ranked_parents: Sequence[tuple[GpNode, float]],
    rng: random.Random,
    k: int = 3,
) -> GpNode:
    contestants = [rng.choice(ranked_parents) for _ in range(min(k, len(ranked_parents)))]
    contestants.sort(key=lambda item: item[1], reverse=True)
    return contestants[0][0]


def evolve_gp_formulas(
    historical_records: Sequence[tuple[str, float]],
    count: int,
    *,
    allow_funding: bool = True,
    exclude_dnas: set[str] | None = None,
    seed_tag: str = "default",
) -> list[GpNode]:
    """Evolve `count` novel, canonicalized, complexity-capped Symbolic GP trees.

    Combines:
    - Parsimony-penalized Tournament Selection over historical GP winners (`historical_records`),
    - Subtree Crossover (`40%`), Structural/Horizon Mutation (`35%`), and Random Immigration (`25%`),
    - Curated Generation-0 microstructure/funding templates during cold-start.
    """
    if count <= 0:
        return []
    rng = _deterministic_rng("symbolic_gp_v1", seed_tag, len(historical_records), len(exclude_dnas or ()))
    seen: set[str] = set(exclude_dnas or ())

    # Parse valid historical parents and apply parsimony penalty against bloat
    parents: list[tuple[GpNode, float]] = []
    for raw_dna, raw_fit in historical_records:
        try:
            node = canonicalize_tree(parse_gp_dna(raw_dna))
        except SymbolicGpError:
            continue
        if not is_nontrivial_tree(node, allow_funding=allow_funding):
            continue
        adj_fit = float(raw_fit) - parsimony_penalty(node)
        parents.append((node, adj_fit))
        seen.add(node.to_dna())

    seed_dnas = SEED_GP_DNAS_WITH_FUNDING if allow_funding else SEED_GP_DNAS_NO_FUNDING
    seed_nodes: list[GpNode] = []
    for sd in seed_dnas:
        node = canonicalize_tree(parse_gp_dna(sd))
        if is_nontrivial_tree(node, allow_funding=allow_funding):
            seed_nodes.append(node)

    out: list[GpNode] = []

    # 1. Include any unmined curated Generation-0 seeds first (up to half of requested count)
    unmined_seeds = [n for n in seed_nodes if n.to_dna() not in seen]
    for node in unmined_seeds[: max(1, count // 2)]:
        seen.add(node.to_dna())
        out.append(node)
        if len(out) >= count:
            return out

    # Augment parent pool with Generation-0 seeds when historical GP pool is still small
    if len(parents) < 6:
        for idx, sn in enumerate(seed_nodes):
            parents.append((sn, 0.5 - idx * 0.03 - parsimony_penalty(sn)))

    parents.sort(key=lambda item: item[1], reverse=True)

    # 2. Genetic Evolution Loop: Crossover + Mutation + Fresh Random Immigration
    attempts = 0
    max_attempts = max(120, count * 35)
    while len(out) < count and attempts < max_attempts:
        attempts += 1
        u = rng.random()
        if u < 0.40 and len(parents) >= 2:
            pa = _tournament_pick(parents, rng, k=3)
            pb = _tournament_pick(parents, rng, k=3)
            cand = crossover_trees(pa, pb, rng, allow_funding=allow_funding)
        elif u < 0.75 and parents:
            pa = _tournament_pick(parents, rng, k=3)
            cand = mutate_tree(pa, rng, allow_funding=allow_funding)
        else:
            cand = random_gp_tree(rng, allow_funding=allow_funding)

        dna = cand.to_dna()
        if dna in seen:
            continue
        seen.add(dna)
        out.append(cand)

    return out


def extract_gp_ast_features(dna: str, *, prefix: str = "gp") -> dict[str, float]:
    """Extract structural & parsimony features from a GP DNA string for Bayesian Ridge Surrogate."""
    try:
        node = parse_gp_dna(dna)
    except SymbolicGpError:
        return {}
    feats: dict[str, float] = {
        f"{prefix}:is_gp": 1.0,
        f"{prefix}:root:{node.op}": 1.0,
        f"{prefix}:depth_norm": round(node.depth / max(1, MAX_TREE_DEPTH), 4),
        f"{prefix}:nodes_norm": round(node.node_count / max(1, MAX_TREE_NODES), 4),
    }
    for term in node.terminals_used():
        fam = TERMINAL_SPECS[term][0]
        feats[f"{prefix}:term:{term}"] = 1.0
        feats[f"{prefix}:tfam:{fam}"] = 1.0
    for op in node.operators_used():
        feats[f"{prefix}:op:{op}"] = 1.0
    return feats
