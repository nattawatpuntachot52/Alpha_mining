"""Event-driven 1-minute Limit-Order Backtest Engine for LGB154 V3 (Pluggable Signals).

Design principles:
- **Zero lookahead:** At bar `B_t` open, decisions see ONLY closed bars `B_0..B_{t-1}`
  and opening quote derived from `B_t.open`. Fills execute strictly AFTER decisions using
  `B_t.low` / `B_t.high`.
- **Exact LGB154 V3 Decimal parity:** Descending geometric grid, spacing guard, 1 batch
  per NEW GREEN cycle, `WAIT_OLD_PENDING`, partial-fill recovery, exposure curve
  `min((idx+1)*q, max_pos)`, RP budgets, and USD-M (`PROFIT_PLUS_COMMISSION` / `NET`) +
  COIN-M Inverse (`NET` ETH basis) take-profit accounting.
- **Honest Quant Research Gate diagnostics:** Mark-to-Market equity & worst intra-bar
  drawdown, liquidation check, real 8h funding rate settlement, `strict_cross` vs `touch`
  fill sensitivity, idle/underwater time breakdown, and automated crash stress tests.
- **Fast at scale:** Pre-cached exact per-group TP thresholds + float fast-path guards
  allow 1,000+ days (~1.44M 1m bars) to finish in seconds while keeping exact Decimal fills.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
import math
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Any, Mapping, Sequence

from ..strategy.lgb154 import (
    Bar,
    DynamicTpPolicy,
    HUNDRED,
    HeikinAshiSignal,
    Lgb154Config,
    ONE,
    SignalProvider,
    SizeProvider,
    SpacingProvider,
    ZERO,
    build_grid_levels,
    compute_net_tp_price,
    compute_tp_threshold,
    missing_qty,
    round_down,
    round_up,
    to_decimal,
    within_spacing,
)
from .stability import compute_stability_metrics

EIGHT_HOURS_MS = 28_800_000
ONE_DAY_MS = 86_400_000


@dataclass(frozen=True)
class BacktestOptions:
    """Execution, cost, and simulation assumptions (explicitly logged in every report)."""

    initial_capital: Decimal = Decimal("1000")  # USDT for USD_M; ETH for COIN_M
    fill_mode: str = "strict_cross"  # "strict_cross" (conservative) | "touch" (optimistic)
    half_spread_ticks: int = 1  # bid = open - k*tick, ask = open + k*tick (ask > bid)
    default_funding_rate_8h: float = 0.0001  # +0.01% per 8h fallback when historical map absent
    use_funding: bool = True
    record_trades: bool = True
    recovery_mode: str = "partial_only"  # "partial_only" (clean) | "legacy_v3" (bot.py L2417 zero-fill zombie parity)

    def __post_init__(self) -> None:
        if self.initial_capital <= ZERO:
            raise ValueError("initial_capital must be positive")
        if self.fill_mode not in {"strict_cross", "touch"}:
            raise ValueError(f"fill_mode must be 'strict_cross' or 'touch', got {self.fill_mode!r}")
        if self.half_spread_ticks < 1:
            raise ValueError("half_spread_ticks must be >= 1 so ask > bid")
        if self.recovery_mode not in {"partial_only", "legacy_v3"}:
            raise ValueError(
                f"recovery_mode must be 'partial_only' or 'legacy_v3', got {self.recovery_mode!r}"
            )


@dataclass
class _GroupState:
    group_id: str
    rp_id: str
    grid: int
    price: Decimal
    price_f: float
    target_qty: Decimal
    cumulative_buy_qty: Decimal = ZERO
    open_qty: Decimal = ZERO
    cost_basis: Decimal = ZERO  # USDT notional (USD_M) or ETH basis (COIN_M)
    entry_fee_open: Decimal = ZERO
    funding_open: Decimal = ZERO  # signed: negative = paid by long, positive = received
    first_fill_ms: int = 0
    entry_spacing_pct: float = 0.20
    tp_threshold: Decimal | None = None
    tp_threshold_f: float = math.inf


@dataclass
class _PendingOrder:
    order_id: int
    group_id: str
    rp_id: str
    grid: int
    side: str  # "BUY" | "SELL"
    qty: Decimal
    price: Decimal
    price_f: float
    role: str
    placed_ms: int


@dataclass(frozen=True)
class ClosedTrade:
    group_id: str
    grid: int
    entry_time_ms: int
    exit_time_ms: int
    hold_minutes: float
    qty: float
    avg_entry_price: float
    exit_price: float
    gross_pnl: float
    fees: float
    funding: float
    net_pnl: float


@dataclass
class BacktestResult:
    symbol: str
    product_type: str
    settlement_unit: str
    signal_name: str
    fill_mode: str
    start_utc: str
    end_utc: str
    bar_count: int
    days_covered: float
    zone_high: float
    zone_low: float
    spacing_pct: float
    grid_levels_count: int
    initial_capital: float
    ending_equity: float
    total_mtm_pnl: float
    total_mtm_return_pct: float
    realized_net_pnl: float
    realized_gross_pnl: float
    unrealized_pnl_end: float
    total_fees_paid: float
    total_funding_pnl: float
    max_drawdown_abs: float
    max_drawdown_pct: float
    worst_unrealized_pnl: float
    worst_equity: float
    would_liquidate: bool
    liquidation_bar_utc: str | None
    sharpe_daily_ann: float
    sortino_daily_ann: float
    calmar_ratio: float
    buy_fills: int
    sell_fills: int
    closed_trades_count: int
    win_rate_pct: float
    avg_trade_net_pnl: float
    avg_hold_minutes: float
    max_open_qty: float
    max_open_notional: float
    ending_open_qty: float
    bars_in_zone_pct: float
    bars_below_low_pct: float
    bars_above_high_pct: float
    emergency_stop_triggered: str | None
    funding_events_applied: int
    historical_funding_hits: int
    buy_volume_eth: float = 0.0
    sell_volume_eth: float = 0.0
    turnover_usd: float = 0.0
    max_utilization_pct: float = 0.0
    avg_weekly_cf_usd: float = 0.0
    weekly_count: int = 0
    beta_to_eth: float = 0.0
    corr_to_eth: float = 0.0
    spacing_spec: str = "fixed_0.2"
    spacing_mode: str = "fixed_pct"
    effective_spacing_min_pct: float = 0.2
    effective_spacing_avg_pct: float = 0.2
    effective_spacing_max_pct: float = 0.2
    tp_mode_label: str = "legacy_ppc"
    size_spec: str = "size_fixed_0.01"
    size_mode: str = "fixed_qty"
    effective_size_min_qty: float = 0.01
    effective_size_avg_qty: float = 0.01
    effective_size_max_qty: float = 0.01
    weekly_positive_cf_pct: float = 0.0
    active_trading_pct: float = 0.0
    weekly_median_cf_usd: float = 0.0
    weekly_cv: float = 0.0
    weekly_top5_tail_pct: float = 0.0
    total_volume_eth: float = 0.0
    profit_factor: float = 0.0
    ann_vol_pct: float = 0.0
    ulcer_index_pct: float = 0.0
    equity_r2: float = 0.0
    trades: list[ClosedTrade] = field(default_factory=list)
    daily_series: dict[str, Any] = field(default_factory=dict)

    def summary_dict(self) -> dict[str, Any]:
        d = dict(self.__dict__)
        d.pop("trades", None)
        d.pop("daily_series", None)
        return d


def _ms_to_iso(ts_ms: int) -> str:
    return datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _ms_to_date_str(ts_ms: int) -> str:
    return datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%d")


def _iso_week_key(date_str: str) -> str:
    y, m, d = (int(x) for x in date_str.split("-"))
    iso_y, iso_w, _ = datetime(y, m, d, tzinfo=timezone.utc).isocalendar()
    return f"{iso_y:04d}-W{iso_w:02d}"


def _consecutive_iso_weeks(start_date_str: str, end_date_str: str) -> list[str]:
    sy, sm, sd = (int(x) for x in start_date_str.split("-"))
    ey, em, ed = (int(x) for x in end_date_str.split("-"))
    cur = datetime(sy, sm, sd, tzinfo=timezone.utc).date()
    end = datetime(ey, em, ed, tzinfo=timezone.utc).date()
    weeks: list[str] = []
    seen: set[str] = set()
    while cur <= end:
        iso_y, iso_w, _ = cur.isocalendar()
        wk = f"{iso_y:04d}-W{iso_w:02d}"
        if wk not in seen:
            seen.add(wk)
            weeks.append(wk)
        cur += timedelta(days=1)
    return weeks


def compute_beta_and_corr(series_y: Sequence[float], series_x: Sequence[float]) -> tuple[float, float]:
    """Compute OLS Beta (Cov(y, x) / Var(x)) and Pearson Correlation between equal-length return series."""
    n = min(len(series_y), len(series_x))
    if n < 2:
        return 0.0, 0.0
    my = sum(series_y[:n]) / n
    mx = sum(series_x[:n]) / n
    cov = 0.0
    vx = 0.0
    vy = 0.0
    for i in range(n):
        dy = series_y[i] - my
        dx = series_x[i] - mx
        cov += dy * dx
        vx += dx * dx
        vy += dy * dy
    beta = (cov / vx) if vx > 1e-18 else 0.0
    denom = math.sqrt(vx * vy)
    corr = (cov / denom) if denom > 1e-18 else 0.0
    return beta, corr


def _refresh_group_tp(
    group: _GroupState,
    cfg: Lgb154Config,
    tp_policy: DynamicTpPolicy | None = None,
    inventory_ratio: float = 0.0,
    now_ms: int = 0,
) -> None:
    if group.open_qty <= ZERO:
        group.tp_threshold = None
        group.tp_threshold_f = math.inf
        return
    if tp_policy is not None and tp_policy.use_net_protection:
        hold_hours = (
            max(0.0, (now_ms - group.first_fill_ms) / 3_600_000.0)
            if (now_ms > 0 and group.first_fill_ms > 0)
            else 0.0
        )
        net_pct_f = tp_policy.target_net_pct(
            group.entry_spacing_pct,
            inventory_ratio,
            hold_hours=hold_hours,
        )
        net_pct_d = Decimal(f"{net_pct_f:.5f}")
        fund_credit = min(ZERO, group.funding_open) if cfg.include_funding_cost else ZERO
        fee = max(ZERO, group.entry_fee_open)
        if cfg.is_coinm:
            rate = tp_policy.exit_fee_buffer_pct / HUNDRED
            denom = group.cost_basis * (ONE - net_pct_d / HUNDRED) - fee + fund_credit - cfg.extra_buffer_eth
            th = (group.open_qty * cfg.contract_size_usd * (ONE + rate) / denom) if denom > ZERO else None
        else:
            profit = group.cost_basis * net_pct_d / HUNDRED
            denom = group.open_qty * (ONE - tp_policy.exit_fee_buffer_pct / HUNDRED)
            th = ((group.cost_basis + profit + fee - fund_credit + cfg.extra_buffer_usdt) / denom) if denom > ZERO else None
    else:
        th = compute_tp_threshold(
            open_qty=group.open_qty,
            cost_basis=group.cost_basis,
            entry_fee_open=group.entry_fee_open,
            funding_open=group.funding_open,
            cfg=cfg,
        )
    group.tp_threshold = th
    group.tp_threshold_f = float(th) if th is not None else math.inf


def run_lgb154_backtest(
    bars: Sequence[Bar],
    cfg: Lgb154Config,
    *,
    signal_provider: SignalProvider | None = None,
    spacing_provider: SpacingProvider | None = None,
    tp_policy: DynamicTpPolicy | None = None,
    size_provider: SizeProvider | None = None,
    options: BacktestOptions | None = None,
    funding_rates_8h: Mapping[int, float] | None = None,
) -> BacktestResult:
    """Run a strictly causal, event-driven 1m Limit-Order backtest of LGB154 V3."""
    if len(bars) < 2:
        raise ValueError("backtest requires at least 2 bars")

    opt = options or BacktestOptions()
    sig_prov: SignalProvider = signal_provider or HeikinAshiSignal(name="ha_1m")
    sig_prov.reset()
    bind_funding = getattr(sig_prov, "bind_funding_rates", None)
    if callable(bind_funding):
        bind_funding(funding_rates_8h)
    is_sim_grid = bool(getattr(sig_prov, "is_simultaneous_grid", False))
    if spacing_provider is not None:
        spacing_provider.reset()
    if size_provider is not None:
        size_provider.reset()

    if spacing_provider is None:
        anchor_spacing_d = cfg.spacing_pct
    elif spacing_provider.is_dynamic:
        anchor_f = max(0.05, min(0.10, spacing_provider.min_spacing_pct))
        anchor_spacing_d = Decimal(f"{anchor_f:.4f}")
    else:
        anchor_spacing_d = Decimal(f"{spacing_provider.min_spacing_pct:.4f}")

    levels = build_grid_levels(cfg.high, cfg.low, anchor_spacing_d, cfg.tick_size)
    cfg_max_grid = max(r.to_grid for r in cfg.rp_ranges)
    n_levels_m1 = max(1, len(levels) - 1)
    levels_with_f = [
        (
            idx,
            p,
            float(p),
            cfg.rp_rule_for_grid(
                idx if spacing_provider is None else min(cfg_max_grid, int(round(idx * cfg_max_grid / n_levels_m1)))
            ),
        )
        for idx, p in levels
    ]
    neg_level_prices_f = [-p_f for _, _, p_f, _ in levels_with_f]
    zone_high_f = float(cfg.high)
    zone_low_f = float(cfg.low)
    max_pos_f = max(float(cfg.max_position_quantity), 1e-9)
    log_inv_ref020 = -math.log(1.0 - 0.002)
    spacing_obs_min = math.inf
    spacing_obs_max = -math.inf
    spacing_obs_sum = 0.0
    spacing_obs_cnt = 0
    size_obs_min = math.inf
    size_obs_max = -math.inf
    size_obs_sum = 0.0
    size_obs_cnt = 0
    last_buy_batch_ask_f = -math.inf
    sim_buys_dirty = True
    size_max_order_d = (
        Decimal(f"{size_provider.max_order_qty:.6f}") + cfg.step_size
        if size_provider is not None
        else cfg.max_entry_order_quantity
    )
    gross_win_net = 0.0
    gross_loss_abs = 0.0
    tick_d = cfg.tick_size
    tick_f = float(tick_d)
    half_spread_d = tick_d * Decimal(opt.half_spread_ticks)
    half_spread_f = float(half_spread_d)
    strict_cross = opt.fill_mode == "strict_cross"
    maker_fee = cfg.maker_fee_rate
    taker_fee = cfg.taker_fee_rate
    is_coinm = cfg.is_coinm
    contract_size = cfg.contract_size_usd
    contract_size_f = float(contract_size)
    maint_rate_f = float(cfg.maintenance_margin_rate)
    init_cap_d = opt.initial_capital
    init_cap_f = float(init_cap_d)
    max_loss_d = cfg.max_loss_usdt
    eq_target_d = cfg.equity_target_usdt
    has_emergency = (max_loss_d > ZERO) or (eq_target_d > ZERO)
    fund_map = funding_rates_8h or {}
    default_fund_rate = float(opt.default_funding_rate_8h)

    # Active portfolio state
    groups: dict[str, _GroupState] = {}
    open_groups: dict[str, _GroupState] = {}  # subset where open_qty > 0
    recovery_groups: dict[str, _GroupState] = {}  # subset where cumulative_buy_qty < target_qty
    pending_buys: dict[int, _PendingOrder] = {}
    pending_sells: dict[int, _PendingOrder] = {}  # keyed by order_id
    sell_by_group: dict[str, int] = {}

    next_group_num = 1
    next_order_id = 1
    prev_sig = 0
    batch_sent = False

    # Running cached float bounds for fast inner loop
    max_pending_buy_f = -math.inf
    min_pending_sell_f = math.inf
    min_open_tp_f = math.inf
    open_qty_total = ZERO
    open_cost_total = ZERO
    open_qty_f = 0.0
    open_cost_f = 0.0

    # Accounting accumulators (in settlement unit: USDT for USD_M, ETH for COIN_M)
    realized_gross = ZERO
    realized_net = ZERO
    total_fees = ZERO
    total_funding = ZERO
    open_entry_fees_total = ZERO
    open_funding_total = ZERO

    buy_fills = 0
    sell_fills = 0
    buy_vol_f = 0.0
    sell_vol_f = 0.0
    turnover_usd_f = 0.0
    max_util_usd_seen = 0.0
    closed_trades: list[ClosedTrade] = []
    day_realized_cf: dict[int, float] = defaultdict(float)
    active_trade_days: set[int] = set()
    wins = 0
    total_hold_min = 0.0
    funding_events = 0
    hist_funding_hits = 0

    peak_equity = init_cap_f
    worst_equity = init_cap_f
    max_dd_abs = 0.0
    max_dd_pct = 0.0
    worst_unrealized = 0.0
    would_liquidate = False
    liquidation_bar_ms: int | None = None
    emergency_triggered: str | None = None

    max_open_qty_seen = 0.0
    max_open_notional_seen = 0.0
    bars_in_zone = 0
    bars_below_low = 0
    bars_above_high = 0

    first_open_f = bars[0].open if bars[0].open > 0.0 else max(bars[0].close, 1e-9)
    first_date_str = _ms_to_date_str(bars[0].open_time_ms)
    daily_dates: list[str] = [first_date_str]
    daily_equities: list[float] = [init_cap_f]
    daily_eth_closes: list[float] = [bars[0].close]
    daily_cf_series: list[float] = [0.0]
    daily_dd_series: list[float] = [0.0]
    daily_inv_series: list[float] = [0.0]
    daily_cap_series: list[float] = [0.0]
    last_day_bucket = bars[0].open_time_ms // ONE_DAY_MS
    last_funding_bucket = bars[0].open_time_ms // EIGHT_HOURS_MS

    def _recompute_order_bounds() -> None:
        nonlocal max_pending_buy_f, min_pending_sell_f
        max_pending_buy_f = max((o.price_f for o in pending_buys.values()), default=-math.inf)
        min_pending_sell_f = min((o.price_f for o in pending_sells.values()), default=math.inf)

    def _recompute_tp_bound() -> None:
        nonlocal min_open_tp_f
        min_open_tp_f = min((g.tp_threshold_f for g in open_groups.values()), default=math.inf)

    def _cancel_all_buys() -> None:
        nonlocal max_pending_buy_f
        if pending_buys:
            for ob in pending_buys.values():
                if ob.group_id not in open_groups and ob.group_id not in recovery_groups:
                    groups.pop(ob.group_id, None)
            pending_buys.clear()
            max_pending_buy_f = -math.inf

    def _cancel_all_sells() -> None:
        nonlocal min_pending_sell_f
        if pending_sells:
            pending_sells.clear()
            sell_by_group.clear()
            min_pending_sell_f = math.inf

    def _mtm_unrealized_and_equity(mark_f: float) -> tuple[float, float]:
        if open_qty_f <= 0.0:
            eq = init_cap_f + float(realized_net) + float(open_funding_total) - float(open_entry_fees_total)
            return 0.0, eq
        if is_coinm:
            unreal = open_cost_f - (open_qty_f * contract_size_f / mark_f)
        else:
            unreal = open_qty_f * mark_f - open_cost_f
        eq = init_cap_f + float(realized_net) + float(open_funding_total) - float(open_entry_fees_total) + unreal
        return unreal, eq

    def _maintenance_margin(mark_f: float) -> float:
        if open_qty_f <= 0.0:
            return 0.0
        if is_coinm:
            return (open_qty_f * contract_size_f / mark_f) * maint_rate_f
        return (open_qty_f * mark_f) * maint_rate_f

    def _utilized_capital_usd() -> float:
        inv_usd = (open_qty_f * contract_size_f) if is_coinm else open_cost_f
        if not pending_buys:
            return inv_usd
        if is_coinm:
            pend_usd = sum(float(o.qty) * contract_size_f for o in pending_buys.values())
        else:
            pend_usd = sum(float(o.qty) * o.price_f for o in pending_buys.values())
        return inv_usd + pend_usd

    def _force_market_close_all(close_price_d: Decimal, ts_ms: int) -> None:
        nonlocal open_qty_total, open_cost_total, open_qty_f, open_cost_f
        nonlocal realized_gross, realized_net, total_fees, open_entry_fees_total, open_funding_total
        nonlocal sell_fills, sell_vol_f, turnover_usd_f, wins, total_hold_min
        _cancel_all_buys()
        _cancel_all_sells()
        for gid in list(open_groups.keys()):
            g = open_groups[gid]
            q = g.open_qty
            if q <= ZERO:
                continue
            rel_cost = g.cost_basis
            rel_entry_fee = g.entry_fee_open
            rel_fund = g.funding_open
            if is_coinm:
                exit_basis = q * contract_size / close_price_d
                gross = rel_cost - exit_basis
                exit_fee = exit_basis * taker_fee
                avg_entry_f = float(q * contract_size / rel_cost) if rel_cost > ZERO else float(g.price)
                turnover_usd_f += float(q) * contract_size_f
            else:
                gross = q * close_price_d - rel_cost
                exit_fee = q * close_price_d * taker_fee
                avg_entry_f = float(rel_cost / q)
                turnover_usd_f += float(q * close_price_d)
            net = gross - rel_entry_fee - exit_fee + rel_fund

            realized_gross += gross
            realized_net += net
            day_realized_cf[ts_ms // ONE_DAY_MS] += float(net)
            active_trade_days.add(ts_ms // ONE_DAY_MS)
            total_fees += exit_fee
            open_entry_fees_total -= rel_entry_fee
            open_funding_total -= rel_fund
            open_qty_total -= q
            open_cost_total -= rel_cost
            sell_fills += 1
            sell_vol_f += float(q)

            hold_m = max(0.0, (ts_ms - g.first_fill_ms) / 60_000.0) if g.first_fill_ms else 0.0
            total_hold_min += hold_m
            if net > ZERO:
                wins += 1
                gross_win_net += float(net)
            elif net < ZERO:
                gross_loss_abs += abs(float(net))
            if opt.record_trades:
                closed_trades.append(
                    ClosedTrade(
                        group_id=g.group_id,
                        grid=g.grid,
                        entry_time_ms=g.first_fill_ms,
                        exit_time_ms=ts_ms,
                        hold_minutes=hold_m,
                        qty=float(q),
                        avg_entry_price=avg_entry_f,
                        exit_price=float(close_price_d),
                        gross_pnl=float(gross),
                        fees=float(rel_entry_fee + exit_fee),
                        funding=float(rel_fund),
                        net_pnl=float(net),
                    )
                )

            g.open_qty = ZERO
            g.cost_basis = ZERO
            g.entry_fee_open = ZERO
            g.funding_open = ZERO
            _refresh_group_tp(g, cfg)
            open_groups.pop(gid, None)
            if gid not in recovery_groups and all(o.group_id != gid for o in pending_buys.values()):
                groups.pop(gid, None)
        open_qty_f = float(open_qty_total)
        open_cost_f = float(open_cost_total)
        _recompute_tp_bound()

    def _place_buy_batch(ask_d: Decimal, ts_ms: int) -> None:
        nonlocal next_group_num, next_order_id, max_pending_buy_f, max_util_usd_seen
        nonlocal spacing_obs_min, spacing_obs_max, spacing_obs_sum, spacing_obs_cnt
        nonlocal size_obs_min, size_obs_max, size_obs_sum, size_obs_cnt
        nonlocal last_buy_batch_ask_f, sim_buys_dirty
        if pending_buys:
            return  # WAIT_OLD_PENDING
        last_buy_batch_ask_f = float(ask_d)
        sim_buys_dirty = False

        ask_limit_d = ask_d - tick_d
        ask_limit_f = float(ask_limit_d)
        if ask_limit_f <= zone_low_f:
            return
        min_probe_q = cfg.min_qty if size_provider is not None else cfg.order_quantity
        if not recovery_groups and (open_qty_total + min_probe_q > cfg.max_position_quantity):
            return

        inv_ratio_now = min(1.0, float(open_qty_total) / max_pos_f)
        if spacing_provider is None:
            eff_spacing_d = cfg.spacing_pct
            eff_spacing_f = float(cfg.spacing_pct)
        else:
            eff_spacing_f = float(spacing_provider.current_spacing_pct(inv_ratio_now))
            eff_spacing_d = Decimal(f"{eff_spacing_f:.4f}")
        if eff_spacing_f < spacing_obs_min:
            spacing_obs_min = eff_spacing_f
        if eff_spacing_f > spacing_obs_max:
            spacing_obs_max = eff_spacing_f
        spacing_obs_sum += eff_spacing_f
        spacing_obs_cnt += 1

        committed = open_qty_total
        gross = ZERO
        rp_qty: dict[str, Decimal] = defaultdict(lambda: ZERO)
        rp_gross: dict[str, Decimal] = defaultdict(lambda: ZERO)
        busy: list[tuple[str, Decimal]] = []
        busy_sorted: list[tuple[float, Decimal]] = []

        for g in open_groups.values():
            avg_open = (
                (g.open_qty * contract_size / g.cost_basis)
                if (is_coinm and g.cost_basis > ZERO)
                else (g.cost_basis / g.open_qty)
            )
            gross += cfg.quote_notional(g.open_qty, g.price)
            rp_qty[g.rp_id] += g.open_qty
            rp_gross[g.rp_id] += cfg.quote_notional(g.open_qty, avg_open)
            busy.append((g.group_id, g.price))
            busy_sorted.append((g.price_f, g.price))
        busy_sorted.sort(key=lambda item: item[0])
        busy_keys = [item[0] for item in busy_sorted]

        def _nearby_exact_neighbors(price_d: Decimal, price_f: float) -> bool:
            if not busy_keys:
                return False
            pos = bisect_left(busy_keys, price_f)
            if pos > 0 and within_spacing(price_d, busy_sorted[pos - 1][1], eff_spacing_d, tick_d):
                return True
            if pos < len(busy_sorted) and within_spacing(price_d, busy_sorted[pos][1], eff_spacing_d, tick_d):
                return True
            return False

        def _nearby_ignore(price_d: Decimal, ignore_gid: str) -> bool:
            return any(
                gid != ignore_gid and within_spacing(price_d, bp, eff_spacing_d, tick_d)
                for gid, bp in busy
            )

        plan: list[tuple[_GroupState, Decimal, str]] = []

        def _admit(g: _GroupState, q: Decimal, role: str, rule: Any) -> bool:
            nonlocal committed, gross, size_obs_min, size_obs_max, size_obs_sum, size_obs_cnt
            notional = cfg.quote_notional(q, g.price)
            if size_provider is None:
                if q > cfg.max_entry_order_quantity or notional > cfg.max_entry_order_notional_usdt:
                    return False
            else:
                if q > size_max_order_d or notional > cfg.max_notional_usdt:
                    return False
            if committed + q > cfg.max_position_quantity:
                return False
            if cfg.check_global_notional and gross + notional > cfg.max_notional_usdt:
                return False
            if rp_qty[g.rp_id] + q > rule.max_quantity or rp_gross[g.rp_id] + notional > rule.max_notional_usdt:
                return False
            plan.append((g, q, role))
            busy.append((g.group_id, g.price))
            ins_pos = bisect_left(busy_keys, g.price_f)
            busy_keys.insert(ins_pos, g.price_f)
            busy_sorted.insert(ins_pos, (g.price_f, g.price))
            committed += q
            gross += notional
            rp_qty[g.rp_id] += q
            rp_gross[g.rp_id] += notional
            if role == "ENTRY":
                qf_obs = float(q)
                if qf_obs < size_obs_min:
                    size_obs_min = qf_obs
                if qf_obs > size_obs_max:
                    size_obs_max = qf_obs
                size_obs_sum += qf_obs
                size_obs_cnt += 1
            return True

        # 1. Partial-fill recovery first (ordered by grid index, matching bot.py L2415)
        if recovery_groups:
            for g in sorted(recovery_groups.values(), key=lambda v: v.grid):
                if len(plan) >= cfg.orders_per_batch:
                    break
                if g.cumulative_buy_qty >= g.target_qty:
                    continue
                if not (cfg.low <= g.price <= cfg.high) or g.price >= ask_limit_d:
                    continue
                if _nearby_ignore(g.price, g.group_id):
                    continue
                q = missing_qty(g.target_qty, g.cumulative_buy_qty, ZERO, cfg.step_size)
                if q < cfg.min_qty or cfg.quote_notional(q, g.price) < cfg.min_notional:
                    continue
                mapped_rp = g.grid if spacing_provider is None else min(cfg_max_grid, int(round(g.grid * cfg_max_grid / n_levels_m1)))
                rule = cfg.rp_rule_for_grid(mapped_rp)
                _admit(g, q, "RECOVERY", rule)

        # 2. New geometric grid entries (O(log N) binary-search start + O(log K) exact neighbor spacing)
        if len(plan) < cfg.orders_per_batch:
            rec_grid_set = (
                {g.grid for g in recovery_groups.values() if g.cumulative_buy_qty < g.target_qty}
                if recovery_groups
                else ()
            )
            start_pos = bisect_right(neg_level_prices_f, -ask_limit_f)
            cur_realized_eq_f = init_cap_f + float(realized_net)
            for k in range(start_pos, len(levels_with_f)):
                if len(plan) >= cfg.orders_per_batch:
                    break
                rem_pos = cfg.max_position_quantity - committed
                if rem_pos < cfg.min_qty:
                    break
                idx, p_d, p_f, rule = levels_with_f[k]
                if p_d >= ask_limit_d:
                    continue
                if rec_grid_set and idx in rec_grid_set:
                    continue
                if _nearby_exact_neighbors(p_d, p_f):
                    continue
                if size_provider is None:
                    q = cfg.order_quantity
                else:
                    inv_r_lvl = min(1.0, float(committed) / max_pos_f)
                    q_dyn_f = size_provider.compute_order_qty(
                        level_price=p_f,
                        zone_high=zone_high_f,
                        zone_low=zone_low_f,
                        inventory_ratio=inv_r_lvl,
                        current_equity_usd=cur_realized_eq_f,
                    )
                    q_raw = round_down(Decimal(f"{q_dyn_f:.6f}"), cfg.step_size)
                    q = round_down(min(q_raw, rem_pos), cfg.step_size)
                if q < cfg.min_qty or cfg.quote_notional(q, p_d) < cfg.min_notional:
                    continue
                if spacing_provider is None and size_provider is None:
                    target_cap = min(Decimal(idx + 1) * q, cfg.max_position_quantity)
                else:
                    equiv_steps = (
                        1
                        if p_f >= zone_high_f
                        else max(1, int(math.log(zone_high_f / max(p_f, 1e-9)) / log_inv_ref020) + 1)
                    )
                    unit_q = max(cfg.order_quantity, q)
                    target_cap = min(Decimal(equiv_steps) * unit_q, cfg.max_position_quantity)
                if committed + q > target_cap:
                    continue
                gid = f"g{next_group_num:08d}"
                cand = _GroupState(
                    group_id=gid,
                    rp_id=rule.rp_id,
                    grid=idx,
                    price=p_d,
                    price_f=p_f,
                    target_qty=q,
                    entry_spacing_pct=eff_spacing_f,
                )
                if _admit(cand, q, "ENTRY", rule):
                    next_group_num += 1

        legacy_recovery = opt.recovery_mode == "legacy_v3"
        for g, q, role in plan:
            if role == "ENTRY":
                groups[g.group_id] = g
                if legacy_recovery:
                    recovery_groups[g.group_id] = g
            oid = next_order_id
            next_order_id += 1
            pending_buys[oid] = _PendingOrder(
                order_id=oid,
                group_id=g.group_id,
                rp_id=g.rp_id,
                grid=g.grid,
                side="BUY",
                qty=q,
                price=g.price,
                price_f=g.price_f,
                role=role,
                placed_ms=ts_ms,
            )
        if plan:
            _recompute_order_bounds()
            util_placed = _utilized_capital_usd()
            if util_placed > max_util_usd_seen:
                max_util_usd_seen = util_placed

    # Main strictly causal bar loop (decision on B_{i-1} at B_i open -> fill during B_i)
    for i in range(1, len(bars)):
        prev_bar = bars[i - 1]
        bar = bars[i]
        ts_ms = bar.open_time_ms
        open_f = bar.open
        high_f = bar.high
        low_f = bar.low
        close_f = bar.close

        # Zone coverage accounting
        if low_f > zone_high_f:
            bars_above_high += 1
        elif high_f < zone_low_f:
            bars_below_low += 1
        else:
            bars_in_zone += 1

        # Step 1: Closed-bar signal, spacing & size state from B_{i-1} (zero lookahead!)
        sig = sig_prov.on_closed_bar(prev_bar)
        if spacing_provider is not None:
            spacing_provider.on_closed_bar(prev_bar)
        if size_provider is not None:
            size_provider.on_closed_bar(prev_bar)

        if emergency_triggered is None:
            # Cycle state machine (1:1 bot.py L2663-2666)
            if sig == 1 and prev_sig != 1:
                batch_sent = False
            elif sig != 1:
                batch_sent = False
            prev_sig = sig

            bid_f = open_f - half_spread_f
            ask_f = open_f + half_spread_f
            if bid_f <= 0.0:
                bid_f = max(tick_f, open_f * 0.9999)
                ask_f = bid_f + 2.0 * tick_f

            # Step 2: Order management at B_i open
            if is_sim_grid:
                # Simultaneous two-sided Pure Grid: maintain resting NET TP SELLs + nearest BUY grid levels
                if pending_sells:
                    changed_s = False
                    for oid in list(pending_sells.keys()):
                        ord_s = pending_sells[oid]
                        g = open_groups.get(ord_s.group_id)
                        if g is None or g.tp_threshold is None or ord_s.price_f < g.tp_threshold_f - 1e-9:
                            pending_sells.pop(oid, None)
                            sell_by_group.pop(ord_s.group_id, None)
                            changed_s = True
                    if changed_s:
                        _recompute_order_bounds()
                if open_groups:
                    bid_d_sim: Decimal | None = None
                    placed_sim_s = False
                    for g in open_groups.values():
                        if g.group_id in sell_by_group or g.tp_threshold is None:
                            continue
                        if bid_d_sim is None:
                            bid_d_sim = round_down(f"{bid_f:.8f}", tick_d)
                        tp_price = round_up(max(g.tp_threshold, bid_d_sim + tick_d * Decimal("2")), tick_d)
                        q_sell = round_down(g.open_qty, cfg.step_size)
                        if q_sell < cfg.min_qty or cfg.quote_notional(q_sell, tp_price) < cfg.min_notional:
                            continue
                        oid = next_order_id
                        next_order_id += 1
                        pending_sells[oid] = _PendingOrder(
                            order_id=oid,
                            group_id=g.group_id,
                            rp_id=g.rp_id,
                            grid=g.grid,
                            side="SELL",
                            qty=q_sell,
                            price=tp_price,
                            price_f=float(tp_price),
                            role="TP",
                            placed_ms=ts_ms,
                        )
                        sell_by_group[g.group_id] = oid
                        placed_sim_s = True
                    if placed_sim_s:
                        _recompute_order_bounds()

                if pending_buys:
                    if ask_f - tick_f <= max_pending_buy_f + 1e-9:
                        ask_d_chk = round_up(f"{ask_f:.8f}", tick_d)
                        removed_b = False
                        for oid in list(pending_buys.keys()):
                            ob = pending_buys[oid]
                            if ob.price < cfg.low or ob.price > cfg.high or ob.price >= ask_d_chk - tick_d:
                                pending_buys.pop(oid, None)
                                if ob.group_id not in open_groups and ob.group_id not in recovery_groups:
                                    groups.pop(ob.group_id, None)
                                removed_b = True
                        if removed_b:
                            _recompute_order_bounds()
                            sim_buys_dirty = True
                    if pending_buys:
                        cur_sp_f = (
                            float(spacing_provider.current_spacing_pct(min(1.0, open_qty_f / max_pos_f)))
                            if spacing_provider is not None
                            else float(cfg.spacing_pct)
                        )
                        if sim_buys_dirty or ask_f >= last_buy_batch_ask_f * (1.0 + (cur_sp_f / 100.0) * 0.95):
                            _cancel_all_buys()
                if not pending_buys and open_f > zone_low_f:
                    ask_d = round_up(f"{ask_f:.8f}", tick_d)
                    _place_buy_batch(ask_d, ts_ms)
            elif sig != 1:
                _cancel_all_buys()
                if sig == 0:
                    _cancel_all_sells()
                else:
                    # sig == -1 (RED): validate existing SELLs & arm new TP SELLs
                    if open_groups:
                        bid_d: Decimal | None = None
                        if cfg.cancel_tp_when_invalid and pending_sells:
                            for oid in list(pending_sells.keys()):
                                ord_s = pending_sells[oid]
                                g = open_groups.get(ord_s.group_id)
                                if g is None:
                                    pending_sells.pop(oid, None)
                                    sell_by_group.pop(ord_s.group_id, None)
                                    continue
                                if bid_f < g.tp_threshold_f + 1e-9:
                                    if bid_d is None:
                                        bid_d = round_down(f"{bid_f:.8f}", tick_d)
                                    if g.tp_threshold is None or bid_d < g.tp_threshold:
                                        pending_sells.pop(oid, None)
                                        sell_by_group.pop(ord_s.group_id, None)
                            _recompute_order_bounds()

                        if bid_f >= min_open_tp_f - 1e-9:
                            if bid_d is None:
                                bid_d = round_down(f"{bid_f:.8f}", tick_d)
                            placed_any = False
                            for g in open_groups.values():
                                if g.group_id in sell_by_group:
                                    continue
                                if bid_f < g.tp_threshold_f - 1e-9:
                                    continue
                                if tp_policy is not None and tp_policy.use_net_protection:
                                    if g.tp_threshold is None or bid_d < g.tp_threshold:
                                        continue
                                    tp_price = round_up(max(g.tp_threshold, bid_d + tick_d * Decimal("2")), tick_d)
                                else:
                                    tp_price = compute_net_tp_price(
                                        open_qty=g.open_qty,
                                        cost_basis=g.cost_basis,
                                        entry_fee_open=g.entry_fee_open,
                                        funding_open=g.funding_open,
                                        bid=bid_d,
                                        cfg=cfg,
                                    )
                                    if tp_price is None:
                                        continue
                                q_sell = round_down(g.open_qty, cfg.step_size)
                                if q_sell < cfg.min_qty or cfg.quote_notional(q_sell, tp_price) < cfg.min_notional:
                                    continue
                                oid = next_order_id
                                next_order_id += 1
                                pending_sells[oid] = _PendingOrder(
                                    order_id=oid,
                                    group_id=g.group_id,
                                    rp_id=g.rp_id,
                                    grid=g.grid,
                                    side="SELL",
                                    qty=q_sell,
                                    price=tp_price,
                                    price_f=float(tp_price),
                                    role="TP",
                                    placed_ms=ts_ms,
                                )
                                sell_by_group[g.group_id] = oid
                                placed_any = True
                            if placed_any:
                                _recompute_order_bounds()
            else:
                # sig == +1 (GREEN)
                _cancel_all_sells()
                if pending_buys and (ask_f - tick_f <= max_pending_buy_f + 1e-9):
                    ask_d_chk = round_up(f"{ask_f:.8f}", tick_d)
                    removed = False
                    for oid in list(pending_buys.keys()):
                        ob = pending_buys[oid]
                        if ob.price < cfg.low or ob.price > cfg.high or ob.price >= ask_d_chk - tick_d:
                            pending_buys.pop(oid, None)
                            if ob.group_id not in open_groups and ob.group_id not in recovery_groups:
                                groups.pop(ob.group_id, None)
                            removed = True
                    if removed:
                        _recompute_order_bounds()

                if not batch_sent:
                    batch_sent = True
                    if not pending_buys and open_f > zone_low_f:
                        ask_d = round_up(f"{ask_f:.8f}", tick_d)
                        _place_buy_batch(ask_d, ts_ms)

            # Step 3: Intra-bar Limit-Order Fills during B_i
            if pending_buys and (low_f < max_pending_buy_f if strict_cross else low_f <= max_pending_buy_f):
                filled_ids: list[int] = []
                for oid, ob in pending_buys.items():
                    if (low_f < ob.price_f) if strict_cross else (low_f <= ob.price_f):
                        filled_ids.append(oid)
                if filled_ids:
                    for oid in filled_ids:
                        ob = pending_buys.pop(oid)
                        g = groups[ob.group_id]
                        q = ob.qty
                        p = ob.price
                        if is_coinm:
                            added_cost = q * contract_size / p
                            fee = added_cost * maker_fee
                        else:
                            added_cost = q * p
                            fee = added_cost * maker_fee
                        if g.first_fill_ms == 0:
                            g.first_fill_ms = ts_ms
                        g.cumulative_buy_qty += q
                        g.open_qty += q
                        g.cost_basis += added_cost
                        g.entry_fee_open += fee
                        open_groups[g.group_id] = g
                        if g.cumulative_buy_qty >= g.target_qty:
                            recovery_groups.pop(g.group_id, None)
                        elif g.cumulative_buy_qty > ZERO:
                            recovery_groups[g.group_id] = g

                        open_qty_total += q
                        open_cost_total += added_cost
                        open_entry_fees_total += fee
                        total_fees += fee
                        buy_fills += 1
                        active_trade_days.add(ts_ms // ONE_DAY_MS)
                        buy_vol_f += float(q)
                        turnover_usd_f += float(q) * contract_size_f if is_coinm else float(q * p)
                    open_qty_f = float(open_qty_total)
                    open_cost_f = float(open_cost_total)
                    inv_r = min(1.0, open_qty_f / max_pos_f)
                    if tp_policy is not None and tp_policy.use_net_protection and tp_policy.inv_relief_factor > 0.0:
                        for go in open_groups.values():
                            _refresh_group_tp(go, cfg, tp_policy, inv_r)
                    else:
                        for oid_f in filled_ids:
                            pass
                    for g_chk in open_groups.values():
                        if g_chk.tp_threshold is None:
                            _refresh_group_tp(g_chk, cfg, tp_policy, inv_r)
                    util_now = _utilized_capital_usd()
                    if util_now > max_util_usd_seen:
                        max_util_usd_seen = util_now
                    _recompute_order_bounds()
                    _recompute_tp_bound()
                    sim_buys_dirty = True

            if pending_sells and (high_f > min_pending_sell_f if strict_cross else high_f >= min_pending_sell_f):
                filled_sids: list[int] = []
                for oid, osell in pending_sells.items():
                    if (high_f > osell.price_f) if strict_cross else (high_f >= osell.price_f):
                        filled_sids.append(oid)
                if filled_sids:
                    for oid in filled_sids:
                        osell = pending_sells.pop(oid)
                        sell_by_group.pop(osell.group_id, None)
                        g = open_groups.get(osell.group_id)
                        if g is None or g.open_qty <= ZERO:
                            continue
                        q = min(osell.qty, g.open_qty)
                        ratio = q / g.open_qty
                        rel_cost = g.cost_basis * ratio
                        rel_entry_fee = g.entry_fee_open * ratio
                        rel_fund = g.funding_open * ratio
                        if is_coinm:
                            exit_basis = q * contract_size / osell.price
                            gross = rel_cost - exit_basis
                            exit_fee = exit_basis * maker_fee
                            avg_entry_f = float(q * contract_size / rel_cost) if rel_cost > ZERO else g.price_f
                            turnover_usd_f += float(q) * contract_size_f
                        else:
                            gross = q * osell.price - rel_cost
                            exit_fee = q * osell.price * maker_fee
                            avg_entry_f = float(rel_cost / q)
                            turnover_usd_f += float(q * osell.price)
                        net = gross - rel_entry_fee - exit_fee + rel_fund

                        realized_gross += gross
                        realized_net += net
                        day_realized_cf[ts_ms // ONE_DAY_MS] += float(net)
                        active_trade_days.add(ts_ms // ONE_DAY_MS)
                        total_fees += exit_fee
                        open_entry_fees_total -= rel_entry_fee
                        open_funding_total -= rel_fund
                        open_qty_total -= q
                        open_cost_total -= rel_cost
                        sell_fills += 1
                        sell_vol_f += float(q)

                        hold_m = max(0.0, (ts_ms - g.first_fill_ms) / 60_000.0) if g.first_fill_ms else 0.0
                        total_hold_min += hold_m
                        if net > ZERO:
                            wins += 1
                            gross_win_net += float(net)
                        elif net < ZERO:
                            gross_loss_abs += abs(float(net))
                        if opt.record_trades:
                            closed_trades.append(
                                ClosedTrade(
                                    group_id=g.group_id,
                                    grid=g.grid,
                                    entry_time_ms=g.first_fill_ms,
                                    exit_time_ms=ts_ms,
                                    hold_minutes=hold_m,
                                    qty=float(q),
                                    avg_entry_price=avg_entry_f,
                                    exit_price=osell.price_f,
                                    gross_pnl=float(gross),
                                    fees=float(rel_entry_fee + exit_fee),
                                    funding=float(rel_fund),
                                    net_pnl=float(net),
                                )
                            )

                        g.open_qty -= q
                        g.cost_basis -= rel_cost
                        g.entry_fee_open -= rel_entry_fee
                        g.funding_open -= rel_fund
                        if g.open_qty <= ZERO:
                            g.open_qty = ZERO
                            g.cost_basis = ZERO
                            g.entry_fee_open = ZERO
                            g.funding_open = ZERO
                            open_groups.pop(g.group_id, None)
                        _refresh_group_tp(g, cfg, tp_policy, min(1.0, float(open_qty_total) / max_pos_f))
                    open_qty_f = float(open_qty_total)
                    open_cost_f = float(open_cost_total)
                    if tp_policy is not None and tp_policy.use_net_protection and tp_policy.inv_relief_factor > 0.0:
                        inv_r_after = min(1.0, open_qty_f / max_pos_f)
                        for go in open_groups.values():
                            _refresh_group_tp(go, cfg, tp_policy, inv_r_after, now_ms=ts_ms)
                    _recompute_order_bounds()
                    _recompute_tp_bound()
                    sim_buys_dirty = True

            # Step 4: 8-hour Funding Settlement (00:00, 08:00, 16:00 UTC) & Time-Decay TP refresh
            fund_bucket = ts_ms // EIGHT_HOURS_MS
            if fund_bucket > last_funding_bucket:
                refreshed_tp = False
                if opt.use_funding and open_qty_total > ZERO:
                    boundary_ms = fund_bucket * EIGHT_HOURS_MS
                    if boundary_ms in fund_map:
                        rate_f = fund_map[boundary_ms]
                        hist_funding_hits += 1
                    else:
                        rate_f = default_fund_rate
                    if rate_f != 0.0:
                        rate_d = to_decimal(f"{rate_f:.10f}")
                        mark_d = to_decimal(f"{open_f:.8f}")
                        # Long pays positive funding rate, receives negative funding rate
                        if is_coinm:
                            total_cashflow = -(open_qty_total * contract_size / mark_d) * rate_d
                        else:
                            total_cashflow = -(open_qty_total * mark_d) * rate_d
                        total_funding += total_cashflow
                        open_funding_total += total_cashflow
                        inv_r_fund = min(1.0, float(open_qty_total) / max_pos_f)
                        for g in open_groups.values():
                            share = g.open_qty / open_qty_total
                            g.funding_open += total_cashflow * share
                            _refresh_group_tp(g, cfg, tp_policy, inv_r_fund, now_ms=ts_ms)
                        refreshed_tp = True
                        funding_events += 1
                if (
                    not refreshed_tp
                    and open_groups
                    and tp_policy is not None
                    and tp_policy.use_net_protection
                    and tp_policy.decay_halflife_hours > 0.0
                ):
                    inv_r_dec = min(1.0, float(open_qty_total) / max_pos_f)
                    for g in open_groups.values():
                        _refresh_group_tp(g, cfg, tp_policy, inv_r_dec, now_ms=ts_ms)
                    refreshed_tp = True
                if refreshed_tp:
                    # Cancel stale higher resting TP sells so Time-Decay TP reprices cleanly at next bar open
                    if pending_sells and tp_policy is not None and tp_policy.decay_halflife_hours > 0.0:
                        changed_dec = False
                        for oid in list(pending_sells.keys()):
                            ord_s = pending_sells[oid]
                            g_s = open_groups.get(ord_s.group_id)
                            if g_s is not None and g_s.tp_threshold is not None and ord_s.price_f > g_s.tp_threshold_f + 2.0 * tick_f:
                                pending_sells.pop(oid, None)
                                sell_by_group.pop(ord_s.group_id, None)
                                changed_dec = True
                        if changed_dec:
                            _recompute_order_bounds()
                    _recompute_tp_bound()
                last_funding_bucket = fund_bucket

        # Step 5: Mark-to-Market Risk, Drawdown & Liquidation Diagnostics
        if open_qty_f > 0.0:
            if open_qty_f > max_open_qty_seen:
                max_open_qty_seen = open_qty_f
            notional_now = (open_qty_f * contract_size_f) if is_coinm else (open_qty_f * high_f)
            if notional_now > max_open_notional_seen:
                max_open_notional_seen = notional_now

            # Worst intra-bar drawdown evaluated at bar.low for a LONG-only grid
            unreal_low, eq_low = _mtm_unrealized_and_equity(low_f)
            if unreal_low < worst_unrealized:
                worst_unrealized = unreal_low
            if eq_low < worst_equity:
                worst_equity = eq_low
            if eq_low > peak_equity:
                peak_equity = eq_low
            dd_abs = peak_equity - eq_low
            if dd_abs > max_dd_abs:
                max_dd_abs = dd_abs
            dd_pct = (dd_abs / peak_equity * 100.0) if peak_equity > 0.0 else 0.0
            if dd_pct > max_dd_pct:
                max_dd_pct = dd_pct
            if not would_liquidate and eq_low <= _maintenance_margin(low_f):
                would_liquidate = True
                liquidation_bar_ms = ts_ms

            # Peak equity update at bar.high
            _, eq_high = _mtm_unrealized_and_equity(high_f)
            if eq_high > peak_equity:
                peak_equity = eq_high

            # Optional emergency stops evaluated at bar.close
            if has_emergency and emergency_triggered is None:
                _, eq_close = _mtm_unrealized_and_equity(close_f)
                eq_close_d = to_decimal(f"{eq_close:.8f}")
                if max_loss_d > ZERO and eq_close_d <= init_cap_d - max_loss_d:
                    emergency_triggered = "MAX_LOSS"
                    _force_market_close_all(to_decimal(f"{close_f:.8f}"), ts_ms)
                elif eq_target_d > ZERO and eq_close_d >= init_cap_d + eq_target_d:
                    emergency_triggered = "EQUITY_TARGET"
                    _force_market_close_all(to_decimal(f"{close_f:.8f}"), ts_ms)
        else:
            _, eq_flat = _mtm_unrealized_and_equity(close_f)
            if eq_flat > peak_equity:
                peak_equity = eq_flat
            if eq_flat < worst_equity:
                worst_equity = eq_flat
            dd_abs = peak_equity - eq_flat
            if dd_abs > max_dd_abs:
                max_dd_abs = dd_abs
            dd_pct = (dd_abs / peak_equity * 100.0) if peak_equity > 0.0 else 0.0
            if dd_pct > max_dd_pct:
                max_dd_pct = dd_pct

        # Daily MTM equity, drawdown, inventory, utilization & CF snapshot
        day_bucket = ts_ms // ONE_DAY_MS
        if day_bucket > last_day_bucket:
            _, eq_day = _mtm_unrealized_and_equity(close_f)
            dd_day_neg = -((peak_equity - eq_day) / peak_equity * 100.0) if peak_equity > 0.0 and eq_day < peak_equity else 0.0
            util_day = _utilized_capital_usd()
            if util_day > max_util_usd_seen:
                max_util_usd_seen = util_day
            daily_dates.append(_ms_to_date_str(ts_ms))
            daily_equities.append(eq_day)
            daily_eth_closes.append(close_f)
            daily_cf_series.append(float(realized_net))
            daily_dd_series.append(dd_day_neg)
            daily_inv_series.append(open_qty_f)
            daily_cap_series.append(util_day)
            last_day_bucket = day_bucket

    # Final mark-to-market snapshot at last bar close
    last_bar = bars[-1]
    unreal_end, eq_end = _mtm_unrealized_and_equity(last_bar.close)
    last_date_str = _ms_to_date_str(last_bar.open_time_ms)
    dd_end_neg = -((peak_equity - eq_end) / peak_equity * 100.0) if peak_equity > 0.0 and eq_end < peak_equity else 0.0
    util_end = _utilized_capital_usd()
    if util_end > max_util_usd_seen:
        max_util_usd_seen = util_end
    if daily_dates[-1] == last_date_str:
        daily_equities[-1] = eq_end
        daily_eth_closes[-1] = last_bar.close
        daily_cf_series[-1] = float(realized_net)
        daily_dd_series[-1] = dd_end_neg
        daily_inv_series[-1] = open_qty_f
        daily_cap_series[-1] = util_end
    else:
        daily_dates.append(last_date_str)
        daily_equities.append(eq_end)
        daily_eth_closes.append(last_bar.close)
        daily_cf_series.append(float(realized_net))
        daily_dd_series.append(dd_end_neg)
        daily_inv_series.append(open_qty_f)
        daily_cap_series.append(util_end)

    total_mtm_pnl = eq_end - init_cap_f
    total_mtm_ret_pct = (total_mtm_pnl / init_cap_f * 100.0) if init_cap_f > 0.0 else 0.0

    # Daily simple returns (strategy & ETH benchmark) for Sharpe, Sortino, Beta & Correlation
    daily_rets: list[float] = []
    eth_daily_rets: list[float] = []
    for k in range(1, len(daily_equities)):
        prev_eq = daily_equities[k - 1]
        prev_eth = daily_eth_closes[k - 1]
        daily_rets.append(((daily_equities[k] - prev_eq) / prev_eq) if prev_eq > 0.0 else 0.0)
        eth_daily_rets.append(((daily_eth_closes[k] - prev_eth) / prev_eth) if prev_eth > 0.0 else 0.0)

    beta_to_eth, corr_to_eth = compute_beta_and_corr(daily_rets, eth_daily_rets)

    # ISO-week realized cashflow aggregation (consecutive calendar weeks, zero-CF weeks included)
    all_weeks = _consecutive_iso_weeks(daily_dates[0], daily_dates[-1])
    week_cf_map: dict[str, float] = {w: 0.0 for w in all_weeks}
    for day_b, cf_amt in day_realized_cf.items():
        wk = _iso_week_key(_ms_to_date_str(day_b * ONE_DAY_MS))
        if wk in week_cf_map:
            week_cf_map[wk] += cf_amt
    weekly_cf_vals = [round(week_cf_map[w], 4) for w in all_weeks]
    avg_weekly_cf = (sum(weekly_cf_vals) / len(all_weeks)) if all_weeks else 0.0
    pos_weeks = sum(1 for v in weekly_cf_vals if v > 0.0)
    weekly_pos_pct = (pos_weeks / len(weekly_cf_vals) * 100.0) if weekly_cf_vals else 0.0
    if weekly_cf_vals:
        s_wk = sorted(weekly_cf_vals)
        mid_w = len(s_wk) // 2
        weekly_median_cf = s_wk[mid_w] if (len(s_wk) % 2 == 1) else 0.5 * (s_wk[mid_w - 1] + s_wk[mid_w])
        wk_var = sum((v - avg_weekly_cf) ** 2 for v in weekly_cf_vals) / len(weekly_cf_vals)
        weekly_cv = (math.sqrt(wk_var) / avg_weekly_cf) if avg_weekly_cf > 1e-9 else (99.0 if wk_var > 0 else 0.0)
        pos_cf_sum = sum(v for v in weekly_cf_vals if v > 0.0)
        top_k_wk = max(1, int(math.ceil(len(weekly_cf_vals) * 0.05)))
        weekly_top5_tail = (
            (sum(sorted(weekly_cf_vals, reverse=True)[:top_k_wk]) / pos_cf_sum * 100.0)
            if pos_cf_sum > 1e-9
            else 100.0
        )
    else:
        weekly_median_cf = 0.0
        weekly_cv = 0.0
        weekly_top5_tail = 100.0
    active_weeks = {_iso_week_key(_ms_to_date_str(d * ONE_DAY_MS)) for d in active_trade_days} & set(all_weeks)
    active_trading_pct = (len(active_weeks) / len(all_weeks) * 100.0) if all_weeks else 0.0
    stab_metrics = compute_stability_metrics(daily_rets)
    if gross_loss_abs > 1e-12:
        pf_val = min(999.0, gross_win_net / gross_loss_abs)
    elif gross_win_net > 0.0:
        pf_val = 999.0
    else:
        pf_val = 0.0

    base_sp_f = float(cfg.spacing_pct)
    sp_spec_str = spacing_provider.name if spacing_provider is not None else f"fixed_{base_sp_f:g}"
    sp_mode_str = spacing_provider.mode if spacing_provider is not None else "fixed_pct"
    obs_min = spacing_obs_min if spacing_obs_cnt > 0 else (spacing_provider.min_spacing_pct if spacing_provider else base_sp_f)
    obs_max = spacing_obs_max if spacing_obs_cnt > 0 else (spacing_provider.max_spacing_pct if spacing_provider else base_sp_f)
    obs_avg = (spacing_obs_sum / spacing_obs_cnt) if spacing_obs_cnt > 0 else obs_min
    tp_label_str = tp_policy.name if tp_policy is not None else cfg.tp_pricing_mode.lower()
    base_q_f = float(cfg.order_quantity)
    sz_spec_str = size_provider.name if size_provider is not None else f"size_fixed_{base_q_f:g}"
    sz_mode_str = size_provider.mode if size_provider is not None else "fixed_qty"
    sz_min = size_obs_min if size_obs_cnt > 0 else (size_provider.min_order_qty if size_provider else base_q_f)
    sz_max = size_obs_max if size_obs_cnt > 0 else (size_provider.max_order_qty if size_provider else base_q_f)
    sz_avg = (size_obs_sum / size_obs_cnt) if size_obs_cnt > 0 else sz_min

    sharpe = 0.0
    sortino = 0.0
    if len(daily_rets) >= 2:
        mean_r = sum(daily_rets) / len(daily_rets)
        var_r = sum((r - mean_r) ** 2 for r in daily_rets) / (len(daily_rets) - 1)
        std_r = math.sqrt(var_r)
        if std_r > 1e-12:
            sharpe = (mean_r / std_r) * math.sqrt(365.0)
        down_sq = [r * r for r in daily_rets if r < 0.0]
        if down_sq:
            down_dev = math.sqrt(sum(down_sq) / len(daily_rets))
            if down_dev > 1e-12:
                sortino = (mean_r / down_dev) * math.sqrt(365.0)

    days_covered = max((bars[-1].open_time_ms - bars[0].open_time_ms) / float(ONE_DAY_MS), 1.0 / 1440.0)
    cagr_pct = (
        (((eq_end / init_cap_f) ** (365.0 / days_covered) - 1.0) * 100.0)
        if (eq_end > 0.0 and init_cap_f > 0.0 and days_covered >= 1.0)
        else total_mtm_ret_pct
    )
    calmar = (cagr_pct / max_dd_pct) if max_dd_pct > 1e-9 else 0.0

    n_eval = max(1, len(bars) - 1)
    win_rate = (wins / sell_fills * 100.0) if sell_fills > 0 else 0.0
    avg_net = (float(realized_net) / sell_fills) if sell_fills > 0 else 0.0
    avg_hold = (total_hold_min / sell_fills) if sell_fills > 0 else 0.0
    denom_cap_usd = (init_cap_f * last_bar.close) if is_coinm else init_cap_f
    max_util_pct = (max_util_usd_seen / denom_cap_usd * 100.0) if denom_cap_usd > 0.0 else 0.0

    daily_series_payload: dict[str, Any] = {
        "dates": daily_dates,
        "eth_return": [round((c - first_open_f) / first_open_f * 100.0, 3) for c in daily_eth_closes],
        "equity": [round((e - init_cap_f) / init_cap_f * 100.0, 3) for e in daily_equities],
        "cf": [round(x, 2) for x in daily_cf_series],
        "dd": [round(x, 3) for x in daily_dd_series],
        "inventory": [round(x, 4) for x in daily_inv_series],
        "capital": [round(x, 2) for x in daily_cap_series],
        "weeks": all_weeks,
        "weekly": weekly_cf_vals,
        "daily_returns": [round(r, 6) for r in daily_rets],
        "eth_daily_returns": [round(r, 6) for r in eth_daily_rets],
    }

    return BacktestResult(
        symbol=cfg.symbol,
        product_type=cfg.product_type,
        settlement_unit="ETH" if is_coinm else "USDT",
        signal_name=sig_prov.name,
        fill_mode=opt.fill_mode,
        start_utc=_ms_to_iso(bars[0].open_time_ms),
        end_utc=_ms_to_iso(bars[-1].open_time_ms),
        bar_count=len(bars),
        days_covered=round(days_covered, 2),
        zone_high=zone_high_f,
        zone_low=zone_low_f,
        spacing_pct=round(obs_avg, 4) if spacing_provider is not None else float(cfg.spacing_pct),
        grid_levels_count=len(levels),
        initial_capital=init_cap_f,
        ending_equity=round(eq_end, 6),
        total_mtm_pnl=round(total_mtm_pnl, 6),
        total_mtm_return_pct=round(total_mtm_ret_pct, 4),
        realized_net_pnl=round(float(realized_net), 6),
        realized_gross_pnl=round(float(realized_gross), 6),
        unrealized_pnl_end=round(unreal_end, 6),
        total_fees_paid=round(float(total_fees), 6),
        total_funding_pnl=round(float(total_funding), 6),
        max_drawdown_abs=round(max_dd_abs, 6),
        max_drawdown_pct=round(max_dd_pct, 4),
        worst_unrealized_pnl=round(worst_unrealized, 6),
        worst_equity=round(worst_equity, 6),
        would_liquidate=would_liquidate,
        liquidation_bar_utc=_ms_to_iso(liquidation_bar_ms) if liquidation_bar_ms is not None else None,
        sharpe_daily_ann=round(sharpe, 4),
        sortino_daily_ann=round(sortino, 4),
        calmar_ratio=round(calmar, 4),
        buy_fills=buy_fills,
        sell_fills=sell_fills,
        closed_trades_count=sell_fills,
        win_rate_pct=round(win_rate, 2),
        avg_trade_net_pnl=round(avg_net, 6),
        avg_hold_minutes=round(avg_hold, 2),
        max_open_qty=round(max_open_qty_seen, 6),
        max_open_notional=round(max_open_notional_seen, 2),
        ending_open_qty=round(open_qty_f, 6),
        bars_in_zone_pct=round(bars_in_zone / n_eval * 100.0, 2),
        bars_below_low_pct=round(bars_below_low / n_eval * 100.0, 2),
        bars_above_high_pct=round(bars_above_high / n_eval * 100.0, 2),
        emergency_stop_triggered=emergency_triggered,
        funding_events_applied=funding_events,
        historical_funding_hits=hist_funding_hits,
        buy_volume_eth=round(buy_vol_f, 6),
        sell_volume_eth=round(sell_vol_f, 6),
        turnover_usd=round(turnover_usd_f, 2),
        max_utilization_pct=round(max_util_pct, 2),
        avg_weekly_cf_usd=round(avg_weekly_cf, 4),
        weekly_count=len(all_weeks),
        beta_to_eth=round(beta_to_eth, 4),
        corr_to_eth=round(corr_to_eth, 4),
        spacing_spec=sp_spec_str,
        spacing_mode=sp_mode_str,
        effective_spacing_min_pct=round(obs_min, 4),
        effective_spacing_avg_pct=round(obs_avg, 4),
        effective_spacing_max_pct=round(obs_max, 4),
        tp_mode_label=tp_label_str,
        size_spec=sz_spec_str,
        size_mode=sz_mode_str,
        effective_size_min_qty=round(sz_min, 6),
        effective_size_avg_qty=round(sz_avg, 6),
        effective_size_max_qty=round(sz_max, 6),
        weekly_positive_cf_pct=round(weekly_pos_pct, 2),
        active_trading_pct=round(active_trading_pct, 2),
        weekly_median_cf_usd=round(weekly_median_cf, 4),
        weekly_cv=round(weekly_cv, 4),
        weekly_top5_tail_pct=round(weekly_top5_tail, 2),
        total_volume_eth=round(buy_vol_f + sell_vol_f, 4),
        profit_factor=round(pf_val, 3),
        ann_vol_pct=float(stab_metrics["ann_vol_pct"]),
        ulcer_index_pct=float(stab_metrics["ulcer_index_pct"]),
        equity_r2=float(stab_metrics["equity_r2"]),
        trades=closed_trades,
        daily_series=daily_series_payload,
    )


def find_worst_crash_window(bars: Sequence[Bar], *, window_days: int = 30) -> tuple[int, int, float]:
    """Find the steepest peak-to-trough drop within any `window_days` rolling span.

    Returns `(start_idx, end_idx, drop_pct)` where `drop_pct` is negative (e.g., `-42.5`).
    Samples 1 bar per hour for O(N/60) speed, then refines exact bar boundaries.
    """
    if len(bars) < 120:
        return 0, len(bars) - 1, 0.0
    step = 60  # hourly stride
    sampled_idx = list(range(0, len(bars), step))
    if sampled_idx[-1] != len(bars) - 1:
        sampled_idx.append(len(bars) - 1)
    max_span_ms = window_days * ONE_DAY_MS

    best_drop = 0.0
    best_s = 0
    best_e = len(bars) - 1

    # Sliding window max high over `window_days`
    for j_pos, j_idx in enumerate(sampled_idx):
        t_j = bars[j_idx].open_time_ms
        low_j = bars[j_idx].low
        # Look back up to window_days
        k_pos = j_pos - 1
        while k_pos >= 0 and (t_j - bars[sampled_idx[k_pos]].open_time_ms) <= max_span_ms:
            k_idx = sampled_idx[k_pos]
            high_k = bars[k_idx].high
            if high_k > 0.0:
                drop = (low_j - high_k) / high_k * 100.0
                if drop < best_drop:
                    best_drop = drop
                    best_s = k_idx
                    best_e = j_idx
            k_pos -= 1

    # Add 48h warmup before peak and 7 days post-trough recovery context where available
    warmup_bars = min(best_s, 200)
    tail_bars = min(len(bars) - 1 - best_e, 7 * 1440)
    return max(0, best_s - warmup_bars), min(len(bars) - 1, best_e + tail_bars), round(best_drop, 2)


def compare_signals(
    bars: Sequence[Bar],
    cfg: Lgb154Config,
    signal_providers: Sequence[SignalProvider],
    *,
    options: BacktestOptions | None = None,
    funding_rates_8h: Mapping[int, float] | None = None,
) -> list[BacktestResult]:
    """Run identical A/B backtests across multiple pluggable SignalProviders."""
    return [
        run_lgb154_backtest(
            bars,
            cfg,
            signal_provider=sp,
            options=options,
            funding_rates_8h=funding_rates_8h,
        )
        for sp in signal_providers
    ]


def render_comparison_markdown(
    results: Sequence[BacktestResult],
    *,
    title: str = "LGB154 V3 Backtest & Signal A/B Comparison",
) -> str:
    """Render concise Markdown summary table highlighting Net Return, MTM Drawdown, and Tail Risk."""
    if not results:
        return f"# {title}\n\nNo backtest results."
    r0 = results[0]
    lines = [
        f"# {title}",
        "",
        f"- **Symbol / Product:** `{r0.symbol}` (`{r0.product_type}`, settlement `{r0.settlement_unit}`)",
        f"- **Window:** `{r0.start_utc}` -> `{r0.end_utc}` ({r0.days_covered:.1f} days, {r0.bar_count:,} bars)",
        f"- **Grid Zone:** `{r0.zone_high:g} -> {r0.zone_low:g}` (spacing `{r0.spacing_pct}%`, `{r0.grid_levels_count}` levels) | **Fill Mode:** `{r0.fill_mode}`",
        f"- **Initial Capital:** `{r0.initial_capital:g} {r0.settlement_unit}` | **Zone Coverage:** in-zone `{r0.bars_in_zone_pct}%`, below-low `{r0.bars_below_low_pct}%`, above-high `{r0.bars_above_high_pct}%`",
        "",
        "| Signal | MTM Return | Realized Net | Unrealized End | Fees | Funding | Max DD (%) | Worst Unrealized | Liquidated? | Sharpe | Trades (Win%) | Avg Hold (m) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|",
    ]
    for r in results:
        liq = f"YES ({r.liquidation_bar_utc})" if r.would_liquidate else "NO"
        lines.append(
            f"| `{r.signal_name}` | {r.total_mtm_return_pct:+.2f}% ({r.total_mtm_pnl:+.2f}) "
            f"| {r.realized_net_pnl:+.2f} | {r.unrealized_pnl_end:+.2f} | -{r.total_fees_paid:.2f} "
            f"| {r.total_funding_pnl:+.2f} | {r.max_drawdown_pct:.2f}% ({r.max_drawdown_abs:.2f}) "
            f"| {r.worst_unrealized_pnl:+.2f} | {liq} | {r.sharpe_daily_ann:.2f} "
            f"| {r.closed_trades_count} ({r.win_rate_pct:.1f}%) | {r.avg_hold_minutes:.1f} |"
        )
    lines.append("")
    return "\n".join(lines)
