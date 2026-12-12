"""Pure deterministic LGB154 V3 strategy math and pluggable SignalProvider interface.

Maintains 1:1 Decimal parity with Binance LGB154 Python V3 (`STRATEGY_PARITY.md`) across:
- Descending geometric grid levels rounded DOWN to tick size, low-inclusive.
- Within-spacing proximity checks (`abs(a - b) < min(a, b) * pct / 100 - tick * 0.01`).
- Closed-candle Heikin-Ashi (`+1` GREEN, `-1` RED, `0` NEUTRAL) with zero lookahead.
- Partial-fill recovery sizing (`missing_qty` never subtracts sells).
- USD-M (`PROFIT_PLUS_COMMISSION` and `NET`) and COIN-M Inverse (`NET` ETH basis) TP pricing.
- Pluggable `SignalProvider` interface so alternative closed-bar signals (EMA Cross,
  RSI Regime, Supertrend, or custom user callables) can be A/B tested on the exact same
  grid, inventory, fee, funding, and risk engine.
"""

from __future__ import annotations

from collections import deque
import math
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from typing import Any, Callable, Mapping, Protocol, Sequence

ZERO = Decimal("0")
ONE = Decimal("1")
HUNDRED = Decimal("100")


def to_decimal(value: Any) -> Decimal:
    if isinstance(value, Decimal):
        return value
    if isinstance(value, bool):
        raise ValueError(f"boolean is not a valid Decimal: {value!r}")
    return Decimal(str(value))


def round_down(value: Any, step: Any) -> Decimal:
    d_val = to_decimal(value)
    d_step = to_decimal(step)
    if d_step <= ZERO:
        raise ValueError(f"step must be positive, got {step!r}")
    return (d_val / d_step).to_integral_value(rounding=ROUND_FLOOR) * d_step


def round_up(value: Any, step: Any) -> Decimal:
    d_val = to_decimal(value)
    d_step = to_decimal(step)
    if d_step <= ZERO:
        raise ValueError(f"step must be positive, got {step!r}")
    return (d_val / d_step).to_integral_value(rounding=ROUND_CEILING) * d_step


def build_grid_levels(
    high: Any,
    low: Any,
    spacing_pct: Any,
    tick: Any,
    *,
    limit: int = 100_000,
) -> tuple[tuple[int, Decimal], ...]:
    """Generate descending geometric grid levels rounded down to tick, inclusive of low."""
    d_high = to_decimal(high)
    d_low = to_decimal(low)
    d_spacing = to_decimal(spacing_pct)
    d_tick = to_decimal(tick)
    if d_low <= ZERO or d_high <= d_low or not (ZERO < d_spacing < HUNDRED):
        raise ValueError(f"invalid grid parameters: high={high}, low={low}, spacing_pct={spacing_pct}")
    ratio = ONE - d_spacing / HUNDRED
    levels: list[tuple[int, Decimal]] = []
    price = d_high
    for idx in range(limit):
        if price < d_low:
            return tuple(levels)
        levels.append((idx, round_down(price, d_tick)))
        price *= ratio
    raise ValueError(f"grid exceeds limit={limit} levels")


def within_spacing(a: Any, b: Any, spacing_pct: Any, tick: Any) -> bool:
    """Exact LGB154 proximity guard preventing overlapping grid orders."""
    d_a = to_decimal(a)
    d_b = to_decimal(b)
    d_pct = to_decimal(spacing_pct)
    d_tick = to_decimal(tick)
    lower = min(d_a, d_b)
    return lower <= ZERO or abs(d_a - d_b) < (lower * d_pct / HUNDRED - d_tick * Decimal("0.01"))


def missing_qty(target_qty: Any, cumulative_buy_qty: Any, active_buy_qty: Any, step: Any) -> Decimal:
    """Partial-fill recovery quantity; never subtracts sells and guards against overbuy."""
    raw = to_decimal(target_qty) - to_decimal(cumulative_buy_qty) - to_decimal(active_buy_qty)
    return round_down(max(ZERO, raw), step)


def ha_closed_decimal_window(candles: Sequence[Mapping[str, Any]], lookback: int = 200) -> int:
    """Reference exact-Decimal Heikin-Ashi signal from LGB154 V3 (`bot.py::ha_closed`).

    Expects `candles` in ascending time order where the FINAL element is the current
    unclosed bar (`candles[-lookback:-1]` evaluates strictly closed bars only).
    """
    if len(candles) < 5:
        return 0
    closed = candles[-lookback:-1]
    ho: Decimal | None = None
    hc: Decimal | None = None
    four = Decimal("4")
    two = Decimal("2")
    for c in closed:
        o = to_decimal(c["open"])
        h = to_decimal(c["high"])
        l = to_decimal(c["low"])
        cl = to_decimal(c["close"])
        nc = (o + h + l + cl) / four
        no = (o + cl) / two if ho is None else (ho + hc) / two  # type: ignore[operator]
        ho, hc = no, nc
    if hc is None or ho is None:
        return 0
    return 1 if hc > ho else (-1 if hc < ho else 0)


@dataclass(frozen=True)
class RpRange:
    """Explicit Risk-Parameter / Bullet budget assigned to a grid index range."""

    from_grid: int
    to_grid: int
    rp_id: str
    max_quantity: Decimal
    max_notional_usdt: Decimal

    def __post_init__(self) -> None:
        if self.from_grid < 0 or self.to_grid < self.from_grid:
            raise ValueError(f"invalid RP grid range [{self.from_grid}, {self.to_grid}]")
        if not self.rp_id.strip():
            raise ValueError("rp_id must be non-empty")
        if self.max_quantity <= ZERO or self.max_notional_usdt <= ZERO:
            raise ValueError("RP max_quantity and max_notional_usdt must be positive")


@dataclass(frozen=True)
class Lgb154Config:
    """Immutable LGB154 V3 strategy configuration (USD-M linear or COIN-M inverse)."""

    bot_id: str = "LGB154V3"
    symbol: str = "ETHUSDT"
    product_type: str = "USD_M"  # "USD_M" | "COIN_M"
    contract_size_usd: Decimal = Decimal("10")  # used only when product_type == "COIN_M"
    high: Decimal = Decimal("2500")
    low: Decimal = Decimal("2000")
    spacing_pct: Decimal = Decimal("0.20")
    tick_size: Decimal = Decimal("0.01")
    step_size: Decimal = Decimal("0.001")
    min_qty: Decimal = Decimal("0.001")
    min_notional: Decimal = Decimal("5")
    order_quantity: Decimal = Decimal("0.01")
    max_entry_order_quantity: Decimal = Decimal("0.01")
    max_entry_order_notional_usdt: Decimal = Decimal("25")
    orders_per_batch: int = 5
    max_position_quantity: Decimal = Decimal("0.40")
    max_notional_usdt: Decimal = Decimal("1000")
    check_global_notional: bool = True
    leverage: Decimal = Decimal("10")
    maintenance_margin_rate: Decimal = Decimal("0.005")
    # Take-profit settings
    tp_pricing_mode: str = "PROFIT_PLUS_COMMISSION"  # "PROFIT_PLUS_COMMISSION" | "NET"
    tp_percent: Decimal = Decimal("0.25")
    commission_buffer_percent: Decimal = Decimal("0.20")
    net_profit_percent: Decimal = Decimal("0.25")
    require_ha_red: bool = True
    cancel_tp_when_invalid: bool = True
    # Fee & funding settings
    maker_fee_rate: Decimal = Decimal("0.0002")  # 2 bps Binance UM Maker
    taker_fee_rate: Decimal = Decimal("0.0005")  # 5 bps Binance UM Taker
    fallback_exit_fee_percent: Decimal = Decimal("0.10")
    extra_buffer_percent: Decimal = Decimal("0.01")
    extra_buffer_usdt: Decimal = ZERO
    extra_buffer_eth: Decimal = ZERO
    include_funding_cost: bool = True
    allow_funding_credit_to_reduce_tp: bool = False
    ownership_mode: str = "STRICT"  # "STRICT" | "MANAGED_ONLY"
    # Emergency whole-account guards (0 = disabled, matching settings.live.json)
    max_loss_usdt: Decimal = ZERO
    equity_target_usdt: Decimal = ZERO
    rp_ranges: tuple[RpRange, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if self.product_type not in {"USD_M", "COIN_M"}:
            raise ValueError(f"unsupported product_type: {self.product_type!r}")
        if self.tp_pricing_mode not in {"PROFIT_PLUS_COMMISSION", "NET"}:
            raise ValueError(f"unsupported tp_pricing_mode: {self.tp_pricing_mode!r}")
        if self.product_type == "COIN_M" and self.tp_pricing_mode != "NET":
            raise ValueError("COIN_M requires tp_pricing_mode='NET'")
        if self.orders_per_batch < 1:
            raise ValueError("orders_per_batch must be >= 1")
        if self.leverage <= ZERO:
            raise ValueError("leverage must be positive")
        if self.maker_fee_rate < ZERO or self.taker_fee_rate < ZERO:
            raise ValueError("fee rates must be non-negative")
        levels = build_grid_levels(self.high, self.low, self.spacing_pct, self.tick_size)
        if not levels:
            raise ValueError("grid produced 0 levels")
        if not self.rp_ranges:
            default_rp = RpRange(
                from_grid=0,
                to_grid=levels[-1][0],
                rp_id="RP001",
                max_quantity=self.max_position_quantity,
                max_notional_usdt=self.max_notional_usdt,
            )
            object.__setattr__(self, "rp_ranges", (default_rp,))

    @property
    def is_coinm(self) -> bool:
        return self.product_type == "COIN_M"

    def quote_notional(self, qty: Decimal, price: Decimal) -> Decimal:
        if self.is_coinm:
            return qty * self.contract_size_usd
        return qty * price

    def rp_rule_for_grid(self, grid: int) -> RpRange:
        matches = [r for r in self.rp_ranges if r.from_grid <= grid <= r.to_grid]
        if len(matches) != 1:
            raise ValueError(f"grid {grid} matched {len(matches)} RP rules; unique mapping required")
        return matches[0]

    @classmethod
    def ethusdt_usdm_default(cls) -> Lgb154Config:
        """Exact parameters from LGB154 V3 `settings.live.json` (ETHUSDT USD-M)."""
        return cls(
            bot_id="LGB154V3",
            symbol="ETHUSDT",
            product_type="USD_M",
            high=Decimal("2500"),
            low=Decimal("2000"),
            spacing_pct=Decimal("0.20"),
            tick_size=Decimal("0.01"),
            step_size=Decimal("0.001"),
            min_qty=Decimal("0.001"),
            min_notional=Decimal("5"),
            order_quantity=Decimal("0.01"),
            max_entry_order_quantity=Decimal("0.01"),
            max_entry_order_notional_usdt=Decimal("25"),
            orders_per_batch=5,
            max_position_quantity=Decimal("0.40"),
            max_notional_usdt=Decimal("1000"),
            check_global_notional=False,
            leverage=Decimal("10"),
            tp_pricing_mode="PROFIT_PLUS_COMMISSION",
            tp_percent=Decimal("0.25"),
            commission_buffer_percent=Decimal("0.20"),
            net_profit_percent=Decimal("0.25"),
            require_ha_red=True,
            cancel_tp_when_invalid=True,
            maker_fee_rate=Decimal("0.0002"),
            taker_fee_rate=Decimal("0.0005"),
            fallback_exit_fee_percent=Decimal("0.10"),
            extra_buffer_percent=Decimal("0.01"),
            include_funding_cost=True,
            allow_funding_credit_to_reduce_tp=False,
            ownership_mode="MANAGED_ONLY",
            rp_ranges=(
                RpRange(
                    from_grid=0,
                    to_grid=111,
                    rp_id="RP001",
                    max_quantity=Decimal("0.40"),
                    max_notional_usdt=Decimal("1000"),
                ),
            ),
        )

    @classmethod
    def ethusd_coinm_default(cls) -> Lgb154Config:
        """Exact parameters from LGB154 V3 `settings.coinm.live.json` (ETHUSD_PERP COIN-M)."""
        return cls(
            bot_id="ETHCMR3",
            symbol="ETHUSD_PERP",
            product_type="COIN_M",
            contract_size_usd=Decimal("10"),
            high=Decimal("2000"),
            low=Decimal("1500"),
            spacing_pct=Decimal("1"),
            tick_size=Decimal("0.01"),
            step_size=Decimal("1"),
            min_qty=Decimal("1"),
            min_notional=Decimal("10"),
            order_quantity=Decimal("1"),
            max_entry_order_quantity=Decimal("1"),
            max_entry_order_notional_usdt=Decimal("10"),
            orders_per_batch=5,
            max_position_quantity=Decimal("60"),
            max_notional_usdt=Decimal("600"),
            check_global_notional=False,
            leverage=Decimal("10"),
            tp_pricing_mode="NET",
            tp_percent=Decimal("1"),
            commission_buffer_percent=ZERO,
            net_profit_percent=Decimal("1"),
            require_ha_red=True,
            cancel_tp_when_invalid=True,
            maker_fee_rate=Decimal("0.0002"),
            taker_fee_rate=Decimal("0.0005"),
            fallback_exit_fee_percent=Decimal("0.10"),
            extra_buffer_percent=ZERO,
            extra_buffer_usdt=ZERO,
            extra_buffer_eth=ZERO,
            include_funding_cost=True,
            allow_funding_credit_to_reduce_tp=False,
            ownership_mode="MANAGED_ONLY",
            rp_ranges=(
                RpRange(
                    from_grid=0,
                    to_grid=28,
                    rp_id="CMRP001",
                    max_quantity=Decimal("60"),
                    max_notional_usdt=Decimal("600"),
                ),
            ),
        )


def compute_tp_threshold(
    *,
    open_qty: Decimal,
    cost_basis: Decimal,
    entry_fee_open: Decimal,
    funding_open: Decimal,
    cfg: Lgb154Config,
) -> Decimal | None:
    """Compute exact minimum bid threshold before arming a SELL LIMIT TP (1:1 LGB154 V3 parity).

    Note: `cost_basis` is USDT notional sum for USD-M, and ETH basis sum `sum(qty * 10 / price)`
    for COIN-M Inverse.
    """
    if open_qty <= ZERO:
        return None
    if cfg.is_coinm:
        if cfg.tp_pricing_mode != "NET":
            raise ValueError("COIN_M requires NET ETH take profit")
        if cfg.net_profit_percent < ZERO:
            raise ValueError("negative NET target")
        if cfg.include_funding_cost and cfg.ownership_mode != "MANAGED_ONLY":
            fund = funding_open if cfg.allow_funding_credit_to_reduce_tp else min(ZERO, funding_open)
        else:
            fund = ZERO
        entry_fee = max(ZERO, entry_fee_open)
        rate = (cfg.fallback_exit_fee_percent + cfg.extra_buffer_percent) / HUNDRED
        fixed = cfg.extra_buffer_eth
        if rate < ZERO or fixed < ZERO:
            raise ValueError("negative COIN_M fee buffer")
        denom = cost_basis * (ONE - cfg.net_profit_percent / HUNDRED) - entry_fee + fund - fixed
        if denom <= ZERO:
            raise ValueError("inverse TP denominator is nonpositive")
        return open_qty * cfg.contract_size_usd * (ONE + rate) / denom

    if cfg.tp_pricing_mode == "PROFIT_PLUS_COMMISSION":
        if cfg.tp_percent < ZERO or cfg.commission_buffer_percent < ZERO:
            raise ValueError("negative TP/commission markup")
        return (cost_basis / open_qty) * (ONE + (cfg.tp_percent + cfg.commission_buffer_percent) / HUNDRED)

    if cfg.tp_pricing_mode == "NET":
        if cfg.net_profit_percent < ZERO:
            raise ValueError("negative NET target")
        profit = cost_basis * cfg.net_profit_percent / HUNDRED
        if cfg.include_funding_cost:
            fund_credit = funding_open if cfg.allow_funding_credit_to_reduce_tp else min(ZERO, funding_open)
        else:
            fund_credit = ZERO
        fee = max(ZERO, entry_fee_open)
        denom = open_qty * (ONE - (cfg.fallback_exit_fee_percent + cfg.extra_buffer_percent) / HUNDRED)
        if denom <= ZERO:
            raise ValueError("TP denominator is nonpositive")
        return (cost_basis + profit + fee - fund_credit + cfg.extra_buffer_usdt) / denom

    raise ValueError(f"unsupported TP pricing mode: {cfg.tp_pricing_mode!r}")


def compute_net_tp_price(
    *,
    open_qty: Decimal,
    cost_basis: Decimal,
    entry_fee_open: Decimal,
    funding_open: Decimal,
    bid: Decimal,
    cfg: Lgb154Config,
) -> Decimal | None:
    """Exact LGB154 V3 `net_tp_price` returning LIMIT SELL price or None if bid < threshold."""
    threshold = compute_tp_threshold(
        open_qty=open_qty,
        cost_basis=cost_basis,
        entry_fee_open=entry_fee_open,
        funding_open=funding_open,
        cfg=cfg,
    )
    if threshold is None or bid < threshold:
        return None
    return round_up(max(threshold, bid + cfg.tick_size * Decimal("2")), cfg.tick_size)


# =============================================================================
# Pluggable Closed-Bar SignalProvider Interface (Zero-Lookahead Contract)
# =============================================================================


@dataclass(frozen=True, slots=True)
class Bar:
    """Single OHLCV bar in ascending open_time_ms order."""

    open_time_ms: int
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0
    close_time_ms: int = 0


class SignalProvider(Protocol):
    """Strictly causal signal plugin evaluated ONLY on closed bars.

    Contract:
    - `on_closed_bar(bar)` receives the most recently CLOSED bar (`B_{t-1}`) and MUST return:
      `+1` (GREEN: arm/permit BUY grid cycle, cancel SELLs),
      `-1` (RED: cancel pending BUYs, arm/validate conditional TP SELLs), or
      `0` (NEUTRAL: cancel pending BUYs and SELLs, hold filled inventory).
    - Implementations MUST NEVER peek at future bars (`B_t`, `B_{t+1}`, ...).
    """

    @property
    def name(self) -> str: ...

    def reset(self) -> None: ...

    def on_closed_bar(self, bar: Bar) -> int: ...


class HeikinAshiSignal:
    """Baseline LGB154 V3 closed-bar Heikin-Ashi signal (`O(1)` streaming, exact parity).

    Matches `bot.py::ha_closed(candles, lookback=200)` which requires at least 4 closed bars
    (`len(candles) >= 5` including the current unclosed bar) before returning `+1/-1`.
    """

    def __init__(self, *, min_closed_bars: int = 4, name: str = "ha_1m") -> None:
        self._min_closed_bars = max(1, int(min_closed_bars))
        self._name = name
        self._count = 0
        self._ho: float | None = None
        self._hc: float | None = None

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._count = 0
        self._ho = None
        self._hc = None

    def on_closed_bar(self, bar: Bar) -> int:
        nc = 0.25 * (bar.open + bar.high + bar.low + bar.close)
        if self._ho is None or self._hc is None:
            no = 0.5 * (bar.open + bar.close)
        else:
            no = 0.5 * (self._ho + self._hc)
        self._ho = no
        self._hc = nc
        self._count += 1
        if self._count < self._min_closed_bars:
            return 0
        if nc > no:
            return 1
        if nc < no:
            return -1
        return 0


class EmaCrossSignal:
    """Fast/Slow EMA crossover signal (`+1` when EMA_fast > EMA_slow, `-1` when below)."""

    def __init__(self, fast_period: int = 9, slow_period: int = 21, *, name: str | None = None) -> None:
        if fast_period < 1 or slow_period <= fast_period:
            raise ValueError("require 1 <= fast_period < slow_period")
        self.fast_period = int(fast_period)
        self.slow_period = int(slow_period)
        self._name = name or f"ema_{self.fast_period}_{self.slow_period}"
        self._alpha_fast = 2.0 / (self.fast_period + 1.0)
        self._alpha_slow = 2.0 / (self.slow_period + 1.0)
        self._count = 0
        self._ema_fast: float | None = None
        self._ema_slow: float | None = None

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._count = 0
        self._ema_fast = None
        self._ema_slow = None

    def on_closed_bar(self, bar: Bar) -> int:
        c = bar.close
        if self._ema_fast is None or self._ema_slow is None:
            self._ema_fast = c
            self._ema_slow = c
        else:
            self._ema_fast = self._alpha_fast * c + (1.0 - self._alpha_fast) * self._ema_fast
            self._ema_slow = self._alpha_slow * c + (1.0 - self._alpha_slow) * self._ema_slow
        self._count += 1
        if self._count < self.slow_period:
            return 0
        if self._ema_fast > self._ema_slow:
            return 1
        if self._ema_fast < self._ema_slow:
            return -1
        return 0


class RsiRegimeSignal:
    """Wilder RSI signal supporting both mean-reversion (`buy_below` / `sell_above`) and trend modes.

    - `mode="reversion"` (default for grids): `+1` when RSI <= `buy_below` (oversold dip),
      `-1` when RSI >= `sell_above` (bounce/overbought TP arm), `0` in neutral band.
    - `mode="trend"`: `+1` when RSI > `sell_above`, `-1` when RSI < `buy_below`, `0` in between.
    """

    def __init__(
        self,
        period: int = 14,
        *,
        buy_below: float = 40.0,
        sell_above: float = 60.0,
        mode: str = "reversion",
        name: str | None = None,
    ) -> None:
        if period < 2:
            raise ValueError("RSI period must be >= 2")
        if mode not in {"reversion", "trend"}:
            raise ValueError(f"unsupported RSI mode {mode!r}")
        if not (0.0 < buy_below <= sell_above < 100.0):
            raise ValueError("require 0 < buy_below <= sell_above < 100")
        self.period = int(period)
        self.buy_below = float(buy_below)
        self.sell_above = float(sell_above)
        self.mode = mode
        self._name = name or f"rsi_{mode}_{self.period}_{int(buy_below)}_{int(sell_above)}"
        self._prev_close: float | None = None
        self._count = 0
        self._gain_sum = 0.0
        self._loss_sum = 0.0
        self._avg_gain: float | None = None
        self._avg_loss: float | None = None

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._count = 0
        self._gain_sum = 0.0
        self._loss_sum = 0.0
        self._avg_gain = None
        self._avg_loss = None

    def on_closed_bar(self, bar: Bar) -> int:
        c = bar.close
        if self._prev_close is None:
            self._prev_close = c
            return 0
        delta = c - self._prev_close
        self._prev_close = c
        gain = delta if delta > 0.0 else 0.0
        loss = -delta if delta < 0.0 else 0.0
        self._count += 1

        if self._count < self.period:
            self._gain_sum += gain
            self._loss_sum += loss
            return 0
        if self._count == self.period:
            self._gain_sum += gain
            self._loss_sum += loss
            self._avg_gain = self._gain_sum / self.period
            self._avg_loss = self._loss_sum / self.period
        else:
            assert self._avg_gain is not None and self._avg_loss is not None
            self._avg_gain = (self._avg_gain * (self.period - 1) + gain) / self.period
            self._avg_loss = (self._avg_loss * (self.period - 1) + loss) / self.period

        assert self._avg_gain is not None and self._avg_loss is not None
        if self._avg_loss == 0.0:
            rsi = 100.0 if self._avg_gain > 0.0 else 50.0
        else:
            rs = self._avg_gain / self._avg_loss
            rsi = 100.0 - (100.0 / (1.0 + rs))

        if self.mode == "reversion":
            if rsi <= self.buy_below:
                return 1
            if rsi >= self.sell_above:
                return -1
            return 0
        if rsi > self.sell_above:
            return 1
        if rsi < self.buy_below:
            return -1
        return 0


class SupertrendSignal:
    """Wilder-ATR Supertrend direction signal (`+1` bullish, `-1` bearish)."""

    def __init__(self, atr_period: int = 10, multiplier: float = 3.0, *, name: str | None = None) -> None:
        if atr_period < 2 or multiplier <= 0.0:
            raise ValueError("require atr_period >= 2 and multiplier > 0")
        self.atr_period = int(atr_period)
        self.multiplier = float(multiplier)
        self._name = name or f"supertrend_{self.atr_period}_{self.multiplier:g}"
        self._prev_close: float | None = None
        self._count = 0
        self._tr_sum = 0.0
        self._atr: float | None = None
        self._final_upper: float | None = None
        self._final_lower: float | None = None
        self._trend = 0

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._count = 0
        self._tr_sum = 0.0
        self._atr = None
        self._final_upper = None
        self._final_lower = None
        self._trend = 0

    def on_closed_bar(self, bar: Bar) -> int:
        if self._prev_close is None:
            tr = bar.high - bar.low
        else:
            tr = max(
                bar.high - bar.low,
                abs(bar.high - self._prev_close),
                abs(bar.low - self._prev_close),
            )
        self._count += 1
        if self._count < self.atr_period:
            self._tr_sum += tr
            self._prev_close = bar.close
            return 0
        if self._count == self.atr_period:
            self._tr_sum += tr
            self._atr = self._tr_sum / self.atr_period
        else:
            assert self._atr is not None
            self._atr = (self._atr * (self.atr_period - 1) + tr) / self.atr_period

        assert self._atr is not None
        hl2 = 0.5 * (bar.high + bar.low)
        basic_upper = hl2 + self.multiplier * self._atr
        basic_lower = hl2 - self.multiplier * self._atr

        if self._final_upper is None or self._final_lower is None or self._prev_close is None:
            self._final_upper = basic_upper
            self._final_lower = basic_lower
            self._trend = 1 if bar.close >= hl2 else -1
        else:
            if basic_upper < self._final_upper or self._prev_close > self._final_upper:
                final_upper = basic_upper
            else:
                final_upper = self._final_upper

            if basic_lower > self._final_lower or self._prev_close < self._final_lower:
                final_lower = basic_lower
            else:
                final_lower = self._final_lower

            if self._trend == -1 and bar.close > final_upper:
                self._trend = 1
            elif self._trend == 1 and bar.close < final_lower:
                self._trend = -1

            self._final_upper = final_upper
            self._final_lower = final_lower

        self._prev_close = bar.close
        return self._trend


class CallableSignal:
    """Adapter turning any stateless/stateful `(bar: Bar) -> int` callable into a SignalProvider."""

    def __init__(self, name: str, fn: Callable[[Bar], int], *, reset_fn: Callable[[], None] | None = None) -> None:
        if not name.strip():
            raise ValueError("signal name must be non-empty")
        self._name = name
        self._fn = fn
        self._reset_fn = reset_fn

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        if self._reset_fn is not None:
            self._reset_fn()

    def on_closed_bar(self, bar: Bar) -> int:
        val = int(self._fn(bar))
        if val not in (-1, 0, 1):
            raise ValueError(f"SignalProvider {self._name!r} must return -1, 0, or 1; got {val!r}")
        return val


class KalmanEfficiencySignal:
    """Adaptive Signal-to-Noise Grid Regime (`kalman_er_<period>_<er_max>`): arms BUY grid in uptrends or low-ER mean-reverting chop, switches to TP SELL in clean waterfall downtrends."""

    def __init__(self, period: int = 30, er_max: float = 0.55, *, name: str | None = None) -> None:
        if period < 4 or not (0.05 <= er_max <= 0.99):
            raise ValueError("invalid KalmanEfficiencySignal parameters")
        self.period = int(period)
        self.er_max = float(er_max)
        self._name = name or f"kalman_er_{self.period}_{self.er_max:g}"
        self._closes: deque[float] = deque()
        self._diffs: deque[float] = deque()
        self._diff_sum = 0.0
        self._est: float | None = None

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._closes.clear()
        self._diffs.clear()
        self._diff_sum = 0.0
        self._est = None

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        if self._closes:
            d = abs(c - self._closes[-1])
            self._diffs.append(d)
            self._diff_sum += d
            if len(self._diffs) > self.period:
                self._diff_sum -= self._diffs.popleft()
        self._closes.append(c)
        if len(self._closes) > self.period + 1:
            self._closes.popleft()
        if len(self._closes) <= self.period:
            self._est = c
            return 0
        net = abs(c - self._closes[0])
        er = (net / self._diff_sum) if self._diff_sum > 1e-12 else 0.0
        fast_sc = 2.0 / 4.0
        slow_sc = 2.0 / 31.0
        gain = (er * (fast_sc - slow_sc) + slow_sc) ** 2
        prev_est = self._est if self._est is not None else c
        self._est = prev_est + gain * (c - prev_est)
        slope_up = self._est >= prev_est
        # In high-efficiency clean downtrends, switch to -1 (TP harvest / block catching waterfall); otherwise alternate BUY/TP cleanly
        if not slope_up and er >= self.er_max:
            return -1
        return 1 if bar.close <= bar.open or slope_up and er < self.er_max * 0.6 else -1


class VwapZScoreSignal:
    """Rolling 1m VWAP Z-Score Regime (`vwap_z_<window>_<z_buy>_<z_sell>`): arms grid BUYs on negative VWAP stretch, arms TP SELLs on positive stretch."""

    def __init__(self, window: int = 60, z_buy: float = -0.6, z_sell: float = 0.4, *, name: str | None = None) -> None:
        if window < 5 or z_buy >= z_sell:
            raise ValueError("invalid VwapZScoreSignal parameters")
        self.window = int(window)
        self.z_buy = float(z_buy)
        self.z_sell = float(z_sell)
        self._name = name or f"vwap_z_{self.window}_{self.z_buy:g}_{self.z_sell:g}"
        self._buf: deque[tuple[float, float]] = deque()
        self._pv = 0.0
        self._p2v = 0.0
        self._vv = 0.0
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._buf.clear()
        self._pv = 0.0
        self._p2v = 0.0
        self._vv = 0.0
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        p = (float(bar.high) + float(bar.low) + float(bar.close)) / 3.0
        v = max(float(bar.volume), max(float(bar.high) - float(bar.low), 1e-6))
        self._buf.append((p, v))
        self._pv += p * v
        self._p2v += p * p * v
        self._vv += v
        if len(self._buf) > self.window:
            po, vo = self._buf.popleft()
            self._pv -= po * vo
            self._p2v -= po * po * vo
            self._vv -= vo
        if (len(self._buf) == self.window) and (int(bar.open_time_ms // 60_000) & 4095 == 0):
            self._pv = sum(px * vx for px, vx in self._buf)
            self._p2v = sum(px * px * vx for px, vx in self._buf)
            self._vv = sum(vx for _, vx in self._buf)
        if len(self._buf) < min(10, self.window) or self._vv <= 1e-12:
            return 0
        vwap = self._pv / self._vv
        sd = math.sqrt(max(0.0, self._p2v / self._vv - vwap * vwap))
        if sd <= 1e-9:
            return self._state
        z = (float(bar.close) - vwap) / sd
        if z <= self.z_buy:
            self._state = 1
        elif z >= self.z_sell:
            self._state = -1
        return self._state


class LiquiditySweepGridSignal:
    """Microstructure Stop-Sweep Grid Signal (`sweep_rev_<lookback>`): arms BUYs on downside liquidity sweeps/pullbacks, arms TP SELLs on upside pops."""

    def __init__(self, lookback: int = 30, *, name: str | None = None) -> None:
        if lookback < 5:
            raise ValueError("LiquiditySweepGridSignal lookback must be >= 5")
        self.lookback = int(lookback)
        self._name = name or f"sweep_rev_{self.lookback}"
        self._lows: deque[float] = deque()
        self._highs: deque[float] = deque()
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._lows.clear()
        self._highs.clear()
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        lo_f = float(bar.low)
        hi_f = float(bar.high)
        cl_f = float(bar.close)
        if len(self._lows) >= self.lookback:
            prev_lo = min(self._lows)
            prev_hi = max(self._highs)
            if lo_f < prev_lo and cl_f > prev_lo:
                self._state = 1
            elif cl_f >= (prev_lo + prev_hi) * 0.52:
                self._state = -1
        self._lows.append(lo_f)
        self._highs.append(hi_f)
        if len(self._lows) > self.lookback:
            self._lows.popleft()
            self._highs.popleft()
        return self._state


class SpringHookeSignal:
    """Physics Hooke's Law grid gate (`spring_hooke_<period>_<z_buy>_<z_sell>`): pauses top buys when spring stretched above equilibrium."""

    def __init__(self, period: int = 45, z_buy: float = -0.5, z_sell: float = 0.6, *, name: str | None = None) -> None:
        if period < 5:
            raise ValueError("period must be >= 5")
        self.period = int(period)
        self.z_buy = float(z_buy)
        self.z_sell = float(z_sell)
        self._name = name or f"spring_hooke_{self.period}_{self.z_buy:g}_{self.z_sell:g}"
        self._ema: float | None = None
        self._atr: float | None = None
        self._prev_close: float | None = None
        self._alpha = 2.0 / (self.period + 1.0)
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._ema = None
        self._atr = None
        self._prev_close = None
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        h = float(bar.high)
        l = float(bar.low)
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._prev_close = c
        self._ema = c if self._ema is None else (self._alpha * c + (1.0 - self._alpha) * self._ema)
        self._atr = tr if self._atr is None else (self._alpha * tr + (1.0 - self._alpha) * self._atr)
        if self._atr > 1e-12:
            disp = (c - self._ema) / self._atr
            if disp <= self.z_buy:
                self._state = 1
            elif disp >= self.z_sell:
                self._state = -1
        return self._state


class ReynoldsLaminarSignal:
    """Physics Fluid Dynamics gate (`reynolds_lam_<period>_<re_max>`): enables grid in turbulent chop, pauses during laminar waterfall crashes."""

    def __init__(self, period: int = 30, re_max: float = 0.45, *, name: str | None = None) -> None:
        if period < 5 or re_max <= 0.0:
            raise ValueError("invalid ReynoldsLaminarSignal parameters")
        self.period = int(period)
        self.re_max = float(re_max)
        self._name = name or f"reynolds_lam_{self.period}_{self.re_max:g}"
        self._closes: deque[float] = deque()
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._closes.clear()
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        self._closes.append(float(bar.close))
        if len(self._closes) > self.period + 1:
            self._closes.popleft()
        if len(self._closes) <= self.period:
            return self._state
        net = self._closes[-1] - self._closes[0]
        path = sum(abs(self._closes[i] - self._closes[i - 1]) for i in range(1, len(self._closes)))
        re_ratio = abs(net) / max(path, 1e-12)
        if net < 0.0 and re_ratio >= self.re_max:
            self._state = -1
        else:
            self._state = 1
        return self._state


class KinematicBrakeSignal:
    """Physics Kinematics gate (`kinematic_brake_<period>_<accel_thresh>`): pauses buys during downward acceleration, resumes when braking."""

    def __init__(self, period: int = 20, accel_thresh: float = 0.25, *, name: str | None = None) -> None:
        if period < 4:
            raise ValueError("period must be >= 4")
        self.period = int(period)
        self.accel_thresh = float(accel_thresh)
        self._name = name or f"kinematic_brake_{self.period}_{self.accel_thresh:g}"
        self._alpha = 2.0 / (self.period + 1.0)
        self._prev_close: float | None = None
        self._atr: float | None = None
        self._vel: float = 0.0
        self._prev_vel: float = 0.0
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._atr = None
        self._vel = 0.0
        self._prev_vel = 0.0
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        h = float(bar.high)
        l = float(bar.low)
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._atr = tr if self._atr is None else (self._alpha * tr + (1.0 - self._alpha) * self._atr)
        if self._prev_close is not None and self._atr > 1e-12:
            raw_v = (c - self._prev_close) / self._atr
            self._prev_vel = self._vel
            self._vel = self._alpha * raw_v + (1.0 - self._alpha) * self._vel
            acc = self._vel - self._prev_vel
            if self._vel < 0.0 and acc < -self.accel_thresh:
                self._state = -1
            elif acc > 0.0 or self._vel >= 0.0:
                self._state = 1
        self._prev_close = c
        return self._state


class ThermoEntropyGridSignal:
    """Thermodynamic Shannon Entropy Grid (`thermo_grid_<window>_<bins>_<ent_thresh>`): arms BUY grid during ordered / rebounding states and pauses during high-entropy crash cascades."""

    def __init__(self, window: int = 36, bins: int = 6, ent_thresh: float = 0.82, *, name: str | None = None) -> None:
        if window < 10 or bins < 3 or not (0.2 <= ent_thresh <= 1.0):
            raise ValueError("invalid ThermoEntropyGridSignal parameters")
        self.window = int(window)
        self.bins = int(bins)
        self.ent_thresh = float(ent_thresh)
        self._name = name or f"thermo_grid_{self.window}_{self.bins}_{self.ent_thresh:g}"
        self._prev_close: float | None = None
        self._rets: deque[float] = deque(maxlen=self.window)
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._rets.clear()
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = max(float(bar.close), 1e-9)
        if self._prev_close is not None:
            ret = math.log(c / max(self._prev_close, 1e-9))
            self._rets.append(ret)
            if len(self._rets) >= max(8, self.window // 2):
                mn = min(self._rets)
                mx = max(self._rets)
                span = mx - mn
                if span <= 1e-12:
                    norm_h = 0.0
                else:
                    counts = [0] * self.bins
                    for r in self._rets:
                        idx = min(self.bins - 1, max(0, int(((r - mn) / span) * self.bins)))
                        counts[idx] += 1
                    n = len(self._rets)
                    h_val = -sum((cnt / n) * math.log(cnt / n) for cnt in counts if cnt > 0)
                    norm_h = h_val / math.log(self.bins)
                if norm_h > self.ent_thresh and ret < 0.0:
                    self._state = -1
                elif norm_h <= self.ent_thresh or ret > 0.0:
                    self._state = 1
        self._prev_close = c
        return self._state


class AsymmetricSemivarianceGridSignal:
    """Downside vs Upside Semivariance Skew Grid (`asym_skew_<window>_<skew_thresh>`): blocks BUYs when downside crash variance dominates upside recovery variance."""

    def __init__(self, window: int = 32, skew_thresh: float = 0.25, *, name: str | None = None) -> None:
        if window < 8 or not (0.0 <= skew_thresh <= 0.95):
            raise ValueError("invalid AsymmetricSemivarianceGridSignal parameters")
        self.window = int(window)
        self.skew_thresh = float(skew_thresh)
        self._name = name or f"asym_skew_{self.window}_{self.skew_thresh:g}"
        self._prev_close: float | None = None
        self._rets: deque[float] = deque(maxlen=self.window)
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._rets.clear()
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = max(float(bar.close), 1e-9)
        if self._prev_close is not None:
            r = (c - self._prev_close) / max(self._prev_close, 1e-9)
            self._rets.append(r)
            if len(self._rets) >= max(6, self.window // 2):
                rv_up = sum(x * x for x in self._rets if x > 0.0)
                rv_dn = sum(x * x for x in self._rets if x < 0.0)
                tot = rv_up + rv_dn
                if tot > 1e-18:
                    skew = (rv_up - rv_dn) / tot
                    self._state = -1 if skew < -self.skew_thresh else 1
        self._prev_close = c
        return self._state


class VolatilitySqueezeGridSignal:
    """Bollinger-vs-Keltner Volatility Squeeze Grid (`squeeze_pulse_<period>_<bb_mult>_<kc_mult>`): arms grid during compression & upside expansion, pauses on downside squeeze break."""

    def __init__(self, period: int = 20, bb_mult: float = 2.0, kc_mult: float = 1.5, *, name: str | None = None) -> None:
        if period < 5 or bb_mult <= 0.1 or kc_mult <= 0.1:
            raise ValueError("invalid VolatilitySqueezeGridSignal parameters")
        self.period = int(period)
        self.bb_mult = float(bb_mult)
        self.kc_mult = float(kc_mult)
        self._name = name or f"squeeze_pulse_{self.period}_{self.bb_mult:g}_{self.kc_mult:g}"
        self._closes: deque[float] = deque(maxlen=self.period)
        self._trs: deque[float] = deque(maxlen=self.period)
        self._prev_close: float | None = None
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._closes.clear()
        self._trs.clear()
        self._prev_close = None
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        h = float(bar.high)
        l = float(bar.low)
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._prev_close = c
        self._closes.append(c)
        self._trs.append(tr)
        if len(self._closes) >= self.period:
            mid = sum(self._closes) / len(self._closes)
            var = sum((x - mid) ** 2 for x in self._closes) / len(self._closes)
            sd = math.sqrt(max(0.0, var))
            atr = sum(self._trs) / len(self._trs)
            in_squeeze = (self.bb_mult * sd) <= (self.kc_mult * atr)
            kc_low = mid - self.kc_mult * atr
            if not in_squeeze and c < kc_low:
                self._state = -1
            else:
                self._state = 1
        return self._state


class HawkesExhaustionGridSignal:
    """Self-Exciting Hawkes Shock Intensity Grid (`hawkes_flow_<window>_<decay>_<ratio>`): pauses during self-exciting crash cascades and arms BUY grid when downward intensity cools."""

    def __init__(self, window: int = 24, decay: float = 0.85, ratio: float = 1.4, *, name: str | None = None) -> None:
        if window < 5 or not (0.2 <= decay < 0.99) or ratio <= 0.5:
            raise ValueError("invalid HawkesExhaustionGridSignal parameters")
        self.window = int(window)
        self.decay = float(decay)
        self.ratio = float(ratio)
        self._name = name or f"hawkes_flow_{self.window}_{self.decay:g}_{self.ratio:g}"
        self._alpha = 2.0 / (self.window + 1.0)
        self._prev_close: float | None = None
        self._atr: float | None = None
        self._i_up = 0.0
        self._i_dn = 0.0
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._prev_close = None
        self._atr = None
        self._i_up = 0.0
        self._i_dn = 0.0
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        h = float(bar.high)
        l = float(bar.low)
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._atr = tr if self._atr is None else (self._alpha * tr + (1.0 - self._alpha) * self._atr)
        if self._prev_close is not None and self._atr > 1e-12:
            shock = (c - self._prev_close) / self._atr
            self._i_up = self.decay * self._i_up + max(0.0, shock)
            self._i_dn = self.decay * self._i_dn + max(0.0, -shock)
            if self._i_dn > self.ratio * max(self._i_up, 0.25):
                self._state = -1
            else:
                self._state = 1
        self._prev_close = c
        return self._state


class ChoppinessGridSignal:
    """Dreiss Choppiness Index Grid Signal (`choppiness_grid_<period>_<chop_min>`).

    Sideways/choppy markets (`CI >= chop_min`) maximize continuous grid turnover (`+1` on dips
    below EMA, `-1` on bounces to harvest profitable TP sells). Linear downtrends (`CI < chop_min`
    and `close < ema`) trigger `-1` to block falling knives while keeping TP sells armed.
    """

    def __init__(self, period: int = 20, chop_min: float = 50.0, *, name: str | None = None) -> None:
        if period < 5 or not (20.0 <= chop_min <= 80.0):
            raise ValueError("ChoppinessGridSignal requires period>=5 and 20<=chop_min<=80")
        self.period = int(period)
        self.chop_min = float(chop_min)
        self._log_n = math.log10(float(self.period))
        self._ema_alpha = 2.0 / (max(4, self.period // 2) + 1.0)
        self._name = name or f"choppiness_grid_{self.period}_{self.chop_min:g}"
        self._trs: deque[float] = deque(maxlen=self.period)
        self._highs: deque[float] = deque(maxlen=self.period)
        self._lows: deque[float] = deque(maxlen=self.period)
        self._prev_close: float | None = None
        self._ema: float | None = None
        self._state: int = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._trs.clear()
        self._highs.clear()
        self._lows.clear()
        self._prev_close = None
        self._ema = None
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        h = float(bar.high)
        l = float(bar.low)
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._trs.append(tr)
        self._highs.append(h)
        self._lows.append(l)
        self._ema = c if self._ema is None else (self._ema_alpha * c + (1.0 - self._ema_alpha) * self._ema)
        self._prev_close = c
        if len(self._trs) < self.period:
            self._state = 1 if c <= self._ema else -1
            return self._state
        rng = max(self._highs) - min(self._lows)
        sum_tr = sum(self._trs)
        ci = 100.0 * math.log10(max(1.0, sum_tr / max(rng, 1e-12))) / self._log_n
        if ci >= self.chop_min:
            # Choppy sideways regime -> active two-way turnover around local equilibrium
            self._state = 1 if c <= self._ema else -1
        else:
            # Trending regime -> pause knife-catching in downtrend, buy shallow pullbacks in uptrend
            self._state = -1 if c < self._ema else 1
        return self._state


class HurstVarianceRatioGridSignal:
    """Causal Lo-MacKinlay Variance-Ratio Regime Grid Signal (`hurst_vr_<lag>_<window>_<vr_max>`).

    Mean-reverting regimes (`VR <= vr_max`) cycle `+1`/`-1` around rolling mean to maximize
    weekly cashflow steadiness; bearish trending regimes (`VR > vr_max` and negative drift)
    stand down (`-1`) to protect inventory cap while keeping TP sells active.
    """

    def __init__(
        self,
        lag: int = 4,
        window: int = 48,
        vr_max: float = 1.15,
        *,
        name: str | None = None,
    ) -> None:
        if lag < 2 or window < lag * 4 or not (0.5 <= vr_max <= 2.5):
            raise ValueError("invalid HurstVarianceRatioGridSignal parameters")
        self.lag = int(lag)
        self.window = int(window)
        self.vr_max = float(vr_max)
        self._name = name or f"hurst_vr_{self.lag}_{self.window}_{self.vr_max:g}"
        self._closes: deque[float] = deque(maxlen=self.window + 1)
        self._state: int = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._closes.clear()
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        self._closes.append(c)
        n = len(self._closes)
        if n < self.window + 1:
            self._state = 1
            return self._state
        closes = list(self._closes)
        r1 = [math.log(max(closes[i], 1e-12) / max(closes[i - 1], 1e-12)) for i in range(1, n)]
        m1 = sum(r1) / len(r1)
        v1 = sum((x - m1) ** 2 for x in r1) / max(1, len(r1) - 1)
        q = self.lag
        rq = [math.log(max(closes[i], 1e-12) / max(closes[i - q], 1e-12)) for i in range(q, n)]
        mq = sum(rq) / len(rq)
        vq = sum((x - mq) ** 2 for x in rq) / max(1, len(rq) - 1)
        vr = (vq / (q * v1)) if v1 > 1e-18 else 1.0
        mean_px = sum(closes[-self.window :]) / self.window
        drift = closes[-1] - closes[0]
        if vr <= self.vr_max:
            self._state = 1 if c <= mean_px else -1
        else:
            self._state = -1 if drift < 0.0 else (1 if c <= mean_px * 1.002 else -1)
        return self._state


class AmihudAbsorptionGridSignal:
    """Amihud Illiquidity Shock + Lower-Wick Absorption Signal (`amihud_abs_<window>_<wick_min>`).

    Allows continuous grid turnover in calm liquidity and on heavy absorption wicks (`lower_wick >= wick_min`),
    while shifting to `-1` (pause buys, arm TP sells) during illiquid vertical flush candles.
    """

    def __init__(self, window: int = 30, wick_min: float = 0.35, *, name: str | None = None) -> None:
        if window < 5 or not (0.05 <= wick_min <= 0.85):
            raise ValueError("AmihudAbsorptionGridSignal requires window>=5 and 0.05<=wick_min<=0.85")
        self.window = int(window)
        self.wick_min = float(wick_min)
        self._ema_alpha = 2.0 / (self.window + 1.0)
        self._name = name or f"amihud_abs_{self.window}_{self.wick_min:g}"
        self._amihuds: deque[float] = deque(maxlen=self.window)
        self._prev_close: float | None = None
        self._ema: float | None = None
        self._state: int = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._amihuds.clear()
        self._prev_close = None
        self._ema = None
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        o = float(bar.open)
        h = float(bar.high)
        l = float(bar.low)
        c = float(bar.close)
        v = max(float(bar.volume), 1e-9)
        self._ema = c if self._ema is None else (self._ema_alpha * c + (1.0 - self._ema_alpha) * self._ema)
        ret = 0.0 if (self._prev_close is None or self._prev_close <= 0.0) else (c - self._prev_close) / self._prev_close
        dollar_vol = max(c * v, 1.0)
        illiq = abs(ret) / dollar_vol
        avg_illiq = (sum(self._amihuds) / len(self._amihuds)) if self._amihuds else illiq
        self._amihuds.append(illiq)
        self._prev_close = c

        bar_rng = max(h - l, 1e-12)
        lower_wick = max(0.0, (min(o, c) - l) / bar_rng)
        illiquid_flush = (len(self._amihuds) >= 10) and (ret < 0.0) and (illiq > 1.8 * max(avg_illiq, 1e-18)) and (lower_wick < self.wick_min)
        if illiquid_flush:
            self._state = -1
        elif lower_wick >= self.wick_min and c <= self._ema:
            self._state = 1
        else:
            self._state = 1 if c <= self._ema else -1
        return self._state


class MultiTfMacroBrakeSignal:
    """Dual-Horizon Macro Brake Grid Signal (`mtf_brake_<fast>_<slow>_<macro_mult>`).

    Combines local fast/slow EMAs with a synthetic higher-timeframe macro EMA (`slow * macro_mult`).
    Engages `-1` brake only when both local momentum and macro slope accelerate downward together,
    keeping weekly Activity high in sideways/upward regimes while avoiding crash cascades.
    """

    def __init__(
        self,
        fast: int = 8,
        slow: int = 24,
        macro_mult: int = 6,
        *,
        name: str | None = None,
    ) -> None:
        if fast < 2 or slow <= fast or macro_mult < 2:
            raise ValueError("invalid MultiTfMacroBrakeSignal parameters")
        self.fast = int(fast)
        self.slow = int(slow)
        self.macro_mult = int(macro_mult)
        self._a_fast = 2.0 / (self.fast + 1.0)
        self._a_slow = 2.0 / (self.slow + 1.0)
        self._a_macro = 2.0 / (self.slow * self.macro_mult + 1.0)
        self._name = name or f"mtf_brake_{self.fast}_{self.slow}_{self.macro_mult}"
        self._e_fast: float | None = None
        self._e_slow: float | None = None
        self._e_macro: float | None = None
        self._prev_macro: float | None = None
        self._state: int = 1

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._e_fast = None
        self._e_slow = None
        self._e_macro = None
        self._prev_macro = None
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        c = float(bar.close)
        self._prev_macro = self._e_macro
        self._e_fast = c if self._e_fast is None else (self._a_fast * c + (1.0 - self._a_fast) * self._e_fast)
        self._e_slow = c if self._e_slow is None else (self._a_slow * c + (1.0 - self._a_slow) * self._e_slow)
        self._e_macro = c if self._e_macro is None else (self._a_macro * c + (1.0 - self._a_macro) * self._e_macro)

        macro_falling = self._prev_macro is not None and self._e_macro < self._prev_macro
        macro_brake = (c < self._e_macro) and macro_falling and (self._e_fast < self._e_slow)
        if macro_brake:
            self._state = -1
        else:
            self._state = 1 if c <= self._e_fast else -1
        return self._state


class PureGridSignal:
    """Simultaneous two-sided Pure Grid (`pure_grid` / `always_on`): keeps limit BUY levels and resting NET TP SELLs active simultaneously without indicator lag."""

    is_simultaneous_grid: bool = True

    def __init__(self, name: str = "pure_grid") -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> int:
        return 1


BETA_SIGNAL_TIMEFRAME_MS: dict[str, int] = {
    "5m": 300_000,
    "15m": 900_000,
    "30m": 1_800_000,
}


class TimeframeSignalAdapter:
    """Causal 1m->higher-timeframe SignalProvider adapter (>1m and <1h: 5m, 15m, 30m).

    Aggregates closed 1m bars into UTC epoch-aligned buckets of `timeframe` and updates the inner
    `SignalProvider` strictly on closed higher-timeframe bars while grid fills stay on 1m bars.
    """

    def __init__(self, timeframe: str, inner: SignalProvider, *, name: str | None = None) -> None:
        tf_key = timeframe.strip().lower()
        if tf_key not in BETA_SIGNAL_TIMEFRAME_MS:
            raise ValueError(
                f"Beta signal timeframe {timeframe!r} not allowed; expected one of {tuple(BETA_SIGNAL_TIMEFRAME_MS)} (>1m and <1h)"
            )
        self._tf_label = tf_key
        self._tf_ms = BETA_SIGNAL_TIMEFRAME_MS[tf_key]
        self._inner = inner
        self._name = name or f"tf{tf_key}:{inner.name}"
        self.is_simultaneous_grid = bool(getattr(inner, "is_simultaneous_grid", False))
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self._inner.reset()
        self._cur_bucket: int | None = None
        self._o = 0.0
        self._h = 0.0
        self._l = 0.0
        self._c = 0.0
        self._v = 0.0
        self._last_signal = 0

    def bind_funding_rates(self, funding_rates_8h: Mapping[int, float] | None) -> None:
        bind_fn = getattr(self._inner, "bind_funding_rates", None)
        if callable(bind_fn):
            bind_fn(funding_rates_8h)

    def on_closed_bar(self, bar: Bar) -> int:
        bucket = (int(bar.open_time_ms) // self._tf_ms) * self._tf_ms
        if self._cur_bucket is not None and bucket != self._cur_bucket:
            closed_bar = Bar(
                open_time_ms=self._cur_bucket,
                open=self._o,
                high=self._h,
                low=self._l,
                close=self._c,
                volume=self._v,
                close_time_ms=self._cur_bucket + self._tf_ms - 1,
            )
            self._last_signal = self._inner.on_closed_bar(closed_bar)
            self._cur_bucket = None

        if self._cur_bucket is None:
            self._cur_bucket = bucket
            self._o = float(bar.open)
            self._h = float(bar.high)
            self._l = float(bar.low)
            self._c = float(bar.close)
            self._v = float(bar.volume)
        else:
            if float(bar.high) > self._h:
                self._h = float(bar.high)
            if float(bar.low) < self._l:
                self._l = float(bar.low)
            self._c = float(bar.close)
            self._v += float(bar.volume)

        if int(bar.open_time_ms) + 60_000 >= self._cur_bucket + self._tf_ms:
            closed_bar = Bar(
                open_time_ms=self._cur_bucket,
                open=self._o,
                high=self._h,
                low=self._l,
                close=self._c,
                volume=self._v,
                close_time_ms=self._cur_bucket + self._tf_ms - 1,
            )
            self._last_signal = self._inner.on_closed_bar(closed_bar)
            self._cur_bucket = None

        return self._last_signal


class SymbolicGpGridSignal:
    """Evolved Symbolic / Genetic Programming closed-bar Grid Signal (`gp_<buy_th>_<sell_th>_<dna>`).

    Evaluates a complexity-capped (`depth<=3, nodes<=9`) causal expression tree over dimensionless
    OHLCV + settled 8h Funding-Rate primitives:
    - Score `>= buy_th`  -> `+1` (GREEN: arm BUY grid orders in healthy/oversold absorption regimes)
    - Score `<= -sell_th` -> `-1` (RED: pause BUYs against falling knives & arm profitable TP SELLs)
    - Hysteresis band `(-sell_th, buy_th)` preserves current `+1/-1` state so TP sells stay active.
    """

    def __init__(
        self,
        buy_th: float,
        sell_th: float,
        dna: str,
        *,
        name: str | None = None,
    ) -> None:
        from ..ml.symbolic_gp import StreamingGpEvaluator, canonicalize_tree, is_nontrivial_tree, parse_gp_dna

        if not (math.isfinite(buy_th) and math.isfinite(sell_th)) or buy_th < 0.0 or sell_th < 0.0:
            raise ValueError(f"SymbolicGpGridSignal thresholds must be finite >= 0: buy={buy_th!r}, sell={sell_th!r}")
        if buy_th > 3.0 or sell_th > 3.0:
            raise ValueError(f"SymbolicGpGridSignal thresholds must be <= 3.0: buy={buy_th!r}, sell={sell_th!r}")
        node = canonicalize_tree(parse_gp_dna(dna))
        if not is_nontrivial_tree(node, allow_funding=True):
            raise ValueError(f"trivial or invalid Symbolic GP tree DNA: {dna!r}")
        self.buy_th = float(buy_th)
        self.sell_th = float(sell_th)
        self.dna = node.to_dna()
        self._eval = StreamingGpEvaluator(node)
        self._name = name or f"gp_{self.buy_th:g}_{self.sell_th:g}_{self.dna}"
        self._funding_sorted: list[tuple[int, float]] = []
        self._fund_idx = 0
        self._cur_funding = 0.0
        self._state = 1

    @property
    def name(self) -> str:
        return self._name

    def bind_funding_rates(self, funding_rates_8h: Mapping[int, float] | None) -> None:
        if not funding_rates_8h:
            self._funding_sorted = []
        else:
            self._funding_sorted = sorted(
                (int(ts), float(rate))
                for ts, rate in funding_rates_8h.items()
                if math.isfinite(float(rate))
            )
        self._fund_idx = 0
        self._cur_funding = 0.0

    def reset(self) -> None:
        self._eval.reset()
        self._fund_idx = 0
        self._cur_funding = 0.0
        self._state = 1

    def on_closed_bar(self, bar: Bar) -> int:
        # Advance funding pointer causally: strictly settled funding_ts <= bar.close_time_ms
        n_f = len(self._funding_sorted)
        close_ms = int(bar.close_time_ms)
        while self._fund_idx < n_f and self._funding_sorted[self._fund_idx][0] <= close_ms:
            self._cur_funding = self._funding_sorted[self._fund_idx][1]
            self._fund_idx += 1

        score = self._eval.step(
            float(bar.open),
            float(bar.high),
            float(bar.low),
            float(bar.close),
            float(bar.volume),
            self._cur_funding,
        )
        if score <= -self.sell_th:
            self._state = -1
        elif score >= self.buy_th:
            self._state = 1
        return self._state


def parse_beta_model_spec_full(
    spec: str,
    *,
    default_spacing: str = "fixed_0.20",
    default_tp: str = "legacy_ppc",
    default_size: str = "size_fixed_0.01",
) -> tuple[str, str, str, str]:
    """Split `<signal>[@<spacing>[@<tp>[@<size>]]]` into `(signal_spec, spacing_spec, tp_spec, size_spec)`."""
    raw = spec.strip()
    if not raw:
        raise ValueError("model spec must be non-empty")
    parts = [p.strip() for p in raw.split("@")]
    if any(not p for p in parts) or len(parts) > 4:
        raise ValueError(f"invalid beta model spec {spec!r}; expected <signal>[@<spacing>[@<tp>[@<size>]]]")
    if len(parts) == 1:
        return parts[0], default_spacing, default_tp, default_size
    if len(parts) == 2:
        return parts[0], parts[1], "net_dyn", default_size
    if len(parts) == 3:
        return parts[0], parts[1], parts[2], default_size
    return parts[0], parts[1], parts[2], parts[3]


def parse_beta_model_spec(
    spec: str,
    *,
    default_spacing: str = "fixed_0.20",
    default_tp: str = "legacy_ppc",
) -> tuple[str, str, str]:
    """Split a Beta candidate spec `<signal>[@<spacing>[@<tp>[@<size>]]]` into `(signal_spec, spacing_spec, tp_spec)`."""
    sig_s, sp_s, tp_s, _sz_s = parse_beta_model_spec_full(
        spec, default_spacing=default_spacing, default_tp=default_tp
    )
    return sig_s, sp_s, tp_s


def create_signal_provider(spec: str) -> SignalProvider:
    """Factory creating built-in SignalProviders from compact CLI names (supports `<signal>@<spacing>[@<tp>[@<size>]]`).

    Supported specs:
    - `pure_grid` / `always_on` (Simultaneous two-sided Pure Grid without indicator gating)
    - `ha_1m` (Baseline LGB154 V3 Heikin-Ashi)
    - `ema_cross` or `ema_9_21` / `ema_<fast>_<slow>`
    - `rsi_reversion` or `rsi_reversion_<period>_<buy>_<sell>`
    - `rsi_trend` or `rsi_trend_<period>_<low>_<high>`
    - `supertrend` or `supertrend_<atr>_<mult>`
    """
    sig_only, spacing_part, tp_part, size_part = parse_beta_model_spec_full(spec)
    if "@" in spec:
        # Validate companion spacing/TP/size specs eagerly so invalid queue entries fail fast
        create_spacing_provider(spacing_part)
        create_tp_policy(tp_part)
        create_size_provider(size_part)
    key = sig_only.strip().lower()
    if key.startswith("tf") and ":" in key:
        tf_prefix, inner_key = key.split(":", 1)
        tf_label = tf_prefix[2:].strip()
        if tf_label not in BETA_SIGNAL_TIMEFRAME_MS:
            raise ValueError(
                f"Beta signal timeframe {tf_label!r} not allowed in {spec!r}; "
                f"expected one of {tuple(BETA_SIGNAL_TIMEFRAME_MS)} (>1m and <1h)"
            )
        if not inner_key or ":" in inner_key:
            raise ValueError(f"invalid nested/empty signal in {spec!r}")
        inner_prov = create_signal_provider(inner_key)
        inner_label = "ha" if inner_key in {"ha", "ha_1m", "baseline"} else inner_prov.name
        return TimeframeSignalAdapter(tf_label, inner_prov, name=f"tf{tf_label}:{inner_label}")
    if key in {"pure_grid", "always_on", "grid_only"}:
        return PureGridSignal(name="pure_grid")
    if key in {"ha", "ha_1m", "baseline"}:
        return HeikinAshiSignal(name="ha_1m")
    if key == "ema_cross":
        return EmaCrossSignal(9, 21)
    if key.startswith("ema_"):
        parts = key.split("_")
        if len(parts) == 3 and parts[1].isdigit() and parts[2].isdigit():
            return EmaCrossSignal(int(parts[1]), int(parts[2]), name=key)
    if key == "rsi_reversion":
        return RsiRegimeSignal(14, buy_below=40.0, sell_above=60.0, mode="reversion")
    if key.startswith("rsi_reversion_"):
        parts = key.split("_")
        if len(parts) == 5:
            return RsiRegimeSignal(
                int(parts[2]),
                buy_below=float(parts[3]),
                sell_above=float(parts[4]),
                mode="reversion",
                name=key,
            )
    if key == "rsi_trend":
        return RsiRegimeSignal(14, buy_below=50.0, sell_above=50.0, mode="trend")
    if key.startswith("rsi_trend_"):
        parts = key.split("_")
        if len(parts) == 5:
            return RsiRegimeSignal(
                int(parts[2]),
                buy_below=float(parts[3]),
                sell_above=float(parts[4]),
                mode="trend",
                name=key,
            )
    if key == "supertrend":
        return SupertrendSignal(10, 3.0)
    if key.startswith("supertrend_"):
        parts = key.split("_")
        if len(parts) == 3:
            val_mult = float(parts[2])
            if not math.isfinite(val_mult):
                raise ValueError(f"invalid supertrend multiplier: {spec!r}")
            return SupertrendSignal(int(parts[1]), val_mult, name=key)
    if key.startswith("kalman_er_"):
        parts = key.split("_")
        if len(parts) == 4:
            return KalmanEfficiencySignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("vwap_z_"):
        parts = key.split("_")
        if len(parts) == 5:
            return VwapZScoreSignal(int(parts[2]), float(parts[3]), float(parts[4]), name=key)
    if key.startswith("sweep_rev_"):
        parts = key.split("_")
        if len(parts) == 3:
            return LiquiditySweepGridSignal(int(parts[2]), name=key)
    if key.startswith("spring_hooke_"):
        parts = key.split("_")
        if len(parts) == 5:
            return SpringHookeSignal(int(parts[2]), float(parts[3]), float(parts[4]), name=key)
    if key.startswith("reynolds_lam_"):
        parts = key.split("_")
        if len(parts) == 4:
            return ReynoldsLaminarSignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("kinematic_brake_"):
        parts = key.split("_")
        if len(parts) == 4:
            return KinematicBrakeSignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("thermo_grid_"):
        parts = key.split("_")
        if len(parts) == 5:
            return ThermoEntropyGridSignal(int(parts[2]), int(parts[3]), float(parts[4]), name=key)
    if key.startswith("asym_skew_"):
        parts = key.split("_")
        if len(parts) == 4:
            return AsymmetricSemivarianceGridSignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("squeeze_pulse_"):
        parts = key.split("_")
        if len(parts) == 5:
            return VolatilitySqueezeGridSignal(int(parts[2]), float(parts[3]), float(parts[4]), name=key)
    if key.startswith("hawkes_flow_"):
        parts = key.split("_")
        if len(parts) == 5:
            return HawkesExhaustionGridSignal(int(parts[2]), float(parts[3]), float(parts[4]), name=key)
    if key.startswith("choppiness_grid_"):
        parts = key.split("_")
        if len(parts) == 4:
            return ChoppinessGridSignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("hurst_vr_"):
        parts = key.split("_")
        if len(parts) == 5:
            return HurstVarianceRatioGridSignal(int(parts[2]), int(parts[3]), float(parts[4]), name=key)
    if key.startswith("amihud_abs_"):
        parts = key.split("_")
        if len(parts) == 4:
            return AmihudAbsorptionGridSignal(int(parts[2]), float(parts[3]), name=key)
    if key.startswith("mtf_brake_"):
        parts = key.split("_")
        if len(parts) == 5:
            return MultiTfMacroBrakeSignal(int(parts[2]), int(parts[3]), int(parts[4]), name=key)
    if key.startswith("gp_"):
        parts = key.split("_", 3)
        if len(parts) == 4 and parts[3]:
            return SymbolicGpGridSignal(float(parts[1]), float(parts[2]), parts[3], name=key)
    raise ValueError(
        f"unknown signal spec {spec!r}; try one of: pure_grid, ha_1m, ema_9_21, "
        "rsi_reversion, rsi_trend, supertrend_10_3, kalman_er_30_0.55, vwap_z_60_-0.6_0.4, "
        "sweep_rev_30, spring_hooke_45_-0.5_0.6, reynolds_lam_30_0.45, kinematic_brake_20_0.25, "
        "thermo_grid_36_6_0.82, asym_skew_32_0.25, squeeze_pulse_20_2.0_1.5, hawkes_flow_24_0.85_1.4, "
        "choppiness_grid_20_50, hurst_vr_4_48_1.15, amihud_abs_30_0.35, mtf_brake_8_24_6"
    )


# =============================================================================
# Pluggable Closed-Bar SpacingProvider (5 Families) & Cost-Protected Dynamic TP
# =============================================================================


def _clamp_float(val: float, lo: float, hi: float) -> float:
    if val < lo:
        return lo
    if val > hi:
        return hi
    return val


class SpacingProvider(Protocol):
    """Strictly causal closed-bar grid spacing controller (`%` distance between orders)."""

    @property
    def name(self) -> str: ...

    @property
    def mode(self) -> str: ...

    @property
    def is_dynamic(self) -> bool: ...

    @property
    def min_spacing_pct(self) -> float: ...

    @property
    def max_spacing_pct(self) -> float: ...

    def reset(self) -> None: ...

    def on_closed_bar(self, bar: Bar) -> None: ...

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float: ...


class FixedSpacing:
    """Family 1 (`fixed_pct`): Unlocked static geometric spacing at any chosen percentage."""

    def __init__(self, spacing_pct: float = 0.20, *, name: str | None = None) -> None:
        if not math.isfinite(spacing_pct) or not (0.02 <= spacing_pct <= 25.0):
            raise ValueError(f"fixed spacing_pct must be in [0.02, 25.0], got {spacing_pct!r}")
        self._pct = float(spacing_pct)
        self._name = name or f"fixed_{self._pct:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "fixed_pct"

    @property
    def is_dynamic(self) -> bool:
        return False

    @property
    def min_spacing_pct(self) -> float:
        return self._pct

    @property
    def max_spacing_pct(self) -> float:
        return self._pct

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> None:
        return None

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        return self._pct


class AtrRangeSpacing:
    """Family 2 (`atr_range`): Wilder True-Range ATR% or Parkinson High-Low Range Volatility spacing."""

    def __init__(
        self,
        period: int = 60,
        multiplier: float = 3.5,
        *,
        estimator: str = "parkinson",
        min_pct: float = 0.16,
        max_pct: float = 1.40,
        name: str | None = None,
    ) -> None:
        if period < 2 or not math.isfinite(multiplier) or multiplier <= 0.0:
            raise ValueError("AtrRangeSpacing requires period >= 2 and multiplier > 0")
        if estimator not in {"atr", "parkinson"}:
            raise ValueError(f"unsupported estimator {estimator!r}; expected 'atr' or 'parkinson'")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.period = int(period)
        self.multiplier = float(multiplier)
        self.estimator = estimator
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._default_pct = _clamp_float(0.25, self._min_pct, self._max_pct)
        self._name = name or f"{estimator}_{self.period}_{self.multiplier:g}"
        self._prev_close: float | None = None
        self._atr: float | None = None
        self._tr_sum = 0.0
        self._count = 0
        self._hl_sq_buf: deque[float] = deque()
        self._hl_sq_sum = 0.0
        self._last_vol_pct: float | None = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "atr_range"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._prev_close = None
        self._atr = None
        self._tr_sum = 0.0
        self._count = 0
        self._hl_sq_buf.clear()
        self._hl_sq_sum = 0.0
        self._last_vol_pct = None

    def on_closed_bar(self, bar: Bar) -> None:
        c = max(bar.close, 1e-9)
        h = max(bar.high, c)
        l = max(min(bar.low, c), 1e-9)
        self._count += 1
        if self.estimator == "atr":
            tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
            self._prev_close = c
            if self._count < self.period:
                self._tr_sum += tr
                return
            if self._count == self.period:
                self._tr_sum += tr
                self._atr = self._tr_sum / self.period
            else:
                assert self._atr is not None
                self._atr = (self._atr * (self.period - 1) + tr) / self.period
            self._last_vol_pct = (self._atr / c) * 100.0
        else:
            lr = math.log(h / l)
            sq = lr * lr
            self._hl_sq_buf.append(sq)
            self._hl_sq_sum += sq
            if len(self._hl_sq_buf) > self.period:
                self._hl_sq_sum -= self._hl_sq_buf.popleft()
            if (self._count & 8191) == 0:
                self._hl_sq_sum = sum(self._hl_sq_buf)
            n = len(self._hl_sq_buf)
            if n >= min(10, self.period):
                denom = 4.0 * n * math.log(2.0)
                self._last_vol_pct = 100.0 * math.sqrt(max(0.0, self._hl_sq_sum / denom))

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        if self._last_vol_pct is None:
            return self._default_pct
        return _clamp_float(self.multiplier * self._last_vol_pct, self._min_pct, self._max_pct)


class LogReturnVolSpacing:
    """Family 3 (`log_return_vol`): Rolling close-to-close log-return standard deviation (z * sigma)."""

    def __init__(
        self,
        window: int = 90,
        z_mult: float = 4.2,
        *,
        min_pct: float = 0.16,
        max_pct: float = 1.40,
        name: str | None = None,
    ) -> None:
        if window < 5 or not math.isfinite(z_mult) or z_mult <= 0.0:
            raise ValueError("LogReturnVolSpacing requires window >= 5 and z_mult > 0")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.window = int(window)
        self.z_mult = float(z_mult)
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._default_pct = _clamp_float(0.25, self._min_pct, self._max_pct)
        self._name = name or f"logret_{self.window}_{self.z_mult:g}"
        self._prev_close: float | None = None
        self._buf: deque[float] = deque()
        self._sum = 0.0
        self._sum2 = 0.0
        self._steps = 0
        self._sigma_pct: float | None = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "log_return_vol"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._prev_close = None
        self._buf.clear()
        self._sum = 0.0
        self._sum2 = 0.0
        self._steps = 0
        self._sigma_pct = None

    def on_closed_bar(self, bar: Bar) -> None:
        c = max(bar.close, 1e-9)
        if self._prev_close is None:
            self._prev_close = c
            return
        r = math.log(c / self._prev_close)
        self._prev_close = c
        self._buf.append(r)
        self._sum += r
        self._sum2 += r * r
        if len(self._buf) > self.window:
            old = self._buf.popleft()
            self._sum -= old
            self._sum2 -= old * old
        self._steps += 1
        if (self._steps & 8191) == 0:
            self._sum = sum(self._buf)
            self._sum2 = sum(x * x for x in self._buf)
        n = len(self._buf)
        if n >= min(10, self.window):
            var = max(0.0, (self._sum2 - (self._sum * self._sum) / n) / max(1, n - 1))
            self._sigma_pct = 100.0 * math.sqrt(var)

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        if self._sigma_pct is None:
            return self._default_pct
        return _clamp_float(self.z_mult * self._sigma_pct, self._min_pct, self._max_pct)


class EwmaAsymmetricSpacing:
    """Family 4 (`ewma_asymmetric`): EWMA log-return volatility with downside-waterfall amplification."""

    def __init__(
        self,
        halflife: int = 45,
        mult: float = 4.0,
        down_boost: float = 1.6,
        *,
        min_pct: float = 0.16,
        max_pct: float = 1.50,
        name: str | None = None,
    ) -> None:
        if halflife < 2 or not math.isfinite(mult) or mult <= 0.0 or down_boost < 1.0:
            raise ValueError("EwmaAsymmetricSpacing requires halflife >= 2, mult > 0, down_boost >= 1.0")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.halflife = int(halflife)
        self.mult = float(mult)
        self.down_boost = float(down_boost)
        self._decay = math.pow(0.5, 1.0 / self.halflife)
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._default_pct = _clamp_float(0.25, self._min_pct, self._max_pct)
        self._name = name or f"ewma_logret_{self.halflife}_{self.mult:g}_{self.down_boost:g}"
        self._prev_close: float | None = None
        self._var: float | None = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "ewma_asymmetric"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._prev_close = None
        self._var = None

    def on_closed_bar(self, bar: Bar) -> None:
        c = max(bar.close, 1e-9)
        if self._prev_close is None:
            self._prev_close = c
            return
        r = math.log(c / self._prev_close)
        self._prev_close = c
        eff_r = r * self.down_boost if r < 0.0 else r
        r2 = eff_r * eff_r
        if self._var is None:
            self._var = r2
        else:
            self._var = self._decay * self._var + (1.0 - self._decay) * r2

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        if self._var is None:
            return self._default_pct
        sigma_pct = 100.0 * math.sqrt(max(0.0, self._var))
        return _clamp_float(self.mult * sigma_pct, self._min_pct, self._max_pct)


class InventoryHybridSpacing:
    """Family 5 (`inventory_hybrid`): Calm-market tight base spacing + progressive inventory & log-vol expansion."""

    def __init__(
        self,
        base_pct: float = 0.20,
        vol_mult: float = 3.0,
        inv_gain: float = 2.2,
        *,
        window: int = 60,
        min_pct: float = 0.16,
        max_pct: float = 1.60,
        name: str | None = None,
    ) -> None:
        if base_pct <= 0.0 or vol_mult < 0.0 or inv_gain < 0.0 or window < 5:
            raise ValueError("invalid InventoryHybridSpacing parameters")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.base_pct = float(base_pct)
        self.vol_mult = float(vol_mult)
        self.inv_gain = float(inv_gain)
        self._vol = LogReturnVolSpacing(window=window, z_mult=max(vol_mult, 1e-6), min_pct=0.02, max_pct=25.0)
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._name = name or f"inv_step_{self.base_pct:g}_{self.vol_mult:g}_{self.inv_gain:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "inventory_hybrid"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._vol.reset()

    def on_closed_bar(self, bar: Bar) -> None:
        self._vol.on_closed_bar(bar)

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        rho = _clamp_float(float(inventory_ratio), 0.0, 1.0)
        vol_component = self._vol.current_spacing_pct() if self.vol_mult > 0.0 else 0.0
        core = max(self.base_pct, vol_component)
        scaled = core * (1.0 + self.inv_gain * (rho ** 1.25))
        return _clamp_float(scaled, self._min_pct, self._max_pct)


class AsymmetricDownsideVolSpacing:
    """Family 6 (`asym_downside_vol`): Separates upside vs downside semideviation.

    Tightens spacing during calm/upward regimes (`up_mult * sigma_up`) to maximize weekly
    Activity and Turnover, while immediately widening (`down_mult * sigma_down`) during
    downside cascades to preserve inventory cap.
    """

    def __init__(
        self,
        window: int = 60,
        up_mult: float = 2.8,
        down_mult: float = 5.5,
        *,
        min_pct: float = 0.2,
        max_pct: float = 1.6,
        name: str | None = None,
    ) -> None:
        if window < 5 or up_mult <= 0.0 or down_mult <= 0.0:
            raise ValueError("invalid AsymmetricDownsideVolSpacing parameters")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.window = int(window)
        self.up_mult = float(up_mult)
        self.down_mult = float(down_mult)
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._default_pct = _clamp_float(0.5 * (self._min_pct + self._max_pct), self._min_pct, self._max_pct)
        self._name = name or f"asym_vol_{self.window}_{self.up_mult:g}_{self.down_mult:g}_{self._min_pct:g}_{self._max_pct:g}"
        self._up_sq: deque[float] = deque(maxlen=self.window)
        self._dn_sq: deque[float] = deque(maxlen=self.window)
        self._prev_close: float | None = None
        self._last_ret: float = 0.0

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "asym_downside_vol"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._up_sq.clear()
        self._dn_sq.clear()
        self._prev_close = None
        self._last_ret = 0.0

    def on_closed_bar(self, bar: Bar) -> None:
        c = float(bar.close)
        if self._prev_close is not None and self._prev_close > 0.0 and c > 0.0:
            r = math.log(c / self._prev_close)
            self._last_ret = r
            self._up_sq.append(r * r if r > 0.0 else 0.0)
            self._dn_sq.append(r * r if r < 0.0 else 0.0)
        self._prev_close = c

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        n = len(self._up_sq)
        if n < 5:
            return self._default_pct
        sig_up_pct = 100.0 * math.sqrt(sum(self._up_sq) / n)
        sig_dn_pct = 100.0 * math.sqrt(sum(self._dn_sq) / n)
        if self._last_ret < 0.0 or sig_dn_pct > sig_up_pct * 1.15:
            raw = self.down_mult * max(sig_dn_pct, sig_up_pct * 0.5)
        else:
            raw = self.up_mult * max(sig_up_pct, sig_dn_pct * 0.5)
        return _clamp_float(raw, self._min_pct, self._max_pct)


class InventoryConvexSpacing:
    """Family 7 (`inventory_convex`): Tight low-inventory turnover + quadratic convexity near cap."""

    def __init__(
        self,
        base_pct: float = 0.2,
        vol_mult: float = 2.8,
        convex_gain: float = 4.0,
        *,
        window: int = 60,
        min_pct: float = 0.2,
        max_pct: float = 1.8,
        name: str | None = None,
    ) -> None:
        if base_pct <= 0.0 or vol_mult < 0.0 or convex_gain < 0.0 or window < 5:
            raise ValueError("invalid InventoryConvexSpacing parameters")
        if not (0.02 <= min_pct <= max_pct <= 25.0):
            raise ValueError(f"invalid spacing bounds [{min_pct}, {max_pct}]")
        self.base_pct = float(base_pct)
        self.vol_mult = float(vol_mult)
        self.convex_gain = float(convex_gain)
        self._vol = LogReturnVolSpacing(window=window, z_mult=max(vol_mult, 1e-6), min_pct=0.02, max_pct=25.0)
        self._min_pct = float(min_pct)
        self._max_pct = float(max_pct)
        self._name = name or f"inv_convex_{self.base_pct:g}_{self.vol_mult:g}_{self.convex_gain:g}_{self._min_pct:g}_{self._max_pct:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "inventory_convex"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_spacing_pct(self) -> float:
        return self._min_pct

    @property
    def max_spacing_pct(self) -> float:
        return self._max_pct

    def reset(self) -> None:
        self._vol.reset()

    def on_closed_bar(self, bar: Bar) -> None:
        self._vol.on_closed_bar(bar)

    def current_spacing_pct(self, inventory_ratio: float = 0.0) -> float:
        rho = _clamp_float(float(inventory_ratio), 0.0, 1.0)
        vol_comp = self._vol.current_spacing_pct() if self.vol_mult > 0.0 else 0.0
        core = max(self.base_pct, vol_comp)
        scaled = core * (1.0 + self.convex_gain * (rho * rho))
        return _clamp_float(scaled, self._min_pct, self._max_pct)


def create_spacing_provider(spec: str) -> SpacingProvider:
    """Factory creating built-in SpacingProviders across all 7 spacing families.

    Supported formats:
    1. `fixed_<pct>` (e.g. `fixed_0.20`, `fixed_0.35`, `fixed_0.45`)
    2. `atr_<period>_<mult>[_<min>_<max>]` or `parkinson_<period>_<mult>[_<min>_<max>]`
    3. `logret_<window>_<z_mult>[_<min>_<max>]`
    4. `ewma_logret_<halflife>_<mult>_<down_boost>[_<min>_<max>]`
    5. `inv_step_<base>_<vol_mult>_<inv_gain>[_<min>_<max>]`
    6. `asym_vol_<window>_<up_mult>_<down_mult>[_<min>_<max>]`
    7. `inv_convex_<base>_<vol_mult>_<convex_gain>[_<min>_<max>]`
    """
    key = spec.strip().lower()
    parts = key.split("_")
    if parts[0] == "fixed" and len(parts) == 2:
        return FixedSpacing(float(parts[1]), name=key)
    if parts[0] in {"atr", "parkinson"} and len(parts) in {3, 5}:
        kw = {"min_pct": float(parts[3]), "max_pct": float(parts[4])} if len(parts) == 5 else {}
        return AtrRangeSpacing(int(parts[1]), float(parts[2]), estimator=parts[0], name=key, **kw)
    if parts[0] == "logret" and len(parts) in {3, 5}:
        kw = {"min_pct": float(parts[3]), "max_pct": float(parts[4])} if len(parts) == 5 else {}
        return LogReturnVolSpacing(int(parts[1]), float(parts[2]), name=key, **kw)
    if len(parts) in {5, 7} and parts[0] == "ewma" and parts[1] == "logret":
        kw = {"min_pct": float(parts[5]), "max_pct": float(parts[6])} if len(parts) == 7 else {}
        return EwmaAsymmetricSpacing(int(parts[2]), float(parts[3]), float(parts[4]), name=key, **kw)
    if len(parts) in {5, 7} and parts[0] == "inv" and parts[1] == "step":
        kw = {"min_pct": float(parts[5]), "max_pct": float(parts[6])} if len(parts) == 7 else {}
        return InventoryHybridSpacing(float(parts[2]), float(parts[3]), float(parts[4]), name=key, **kw)
    if len(parts) in {5, 7} and parts[0] == "asym" and parts[1] == "vol":
        kw = {"min_pct": float(parts[5]), "max_pct": float(parts[6])} if len(parts) == 7 else {}
        return AsymmetricDownsideVolSpacing(int(parts[2]), float(parts[3]), float(parts[4]), name=key, **kw)
    if len(parts) in {5, 7} and parts[0] == "inv" and parts[1] == "convex":
        kw = {"min_pct": float(parts[5]), "max_pct": float(parts[6])} if len(parts) == 7 else {}
        return InventoryConvexSpacing(float(parts[2]), float(parts[3]), float(parts[4]), name=key, **kw)
    raise ValueError(
        f"unknown spacing spec {spec!r}; try fixed_0.35, parkinson_60_3.8, atr_60_3.5, "
        "logret_90_4.2, ewma_logret_45_4.0_1.6, inv_step_0.20_3.0_2.2, "
        "asym_vol_60_2.8_5.5_0.2_1.6, or inv_convex_0.2_2.8_4.0_0.2_1.8"
    )


@dataclass(frozen=True)
class DynamicTpPolicy:
    """Take-Profit policy supporting legacy flat markup, NET Dynamic TP, or guaranteed-profit Time-Decay TP."""

    name: str = "legacy_ppc"
    use_net_protection: bool = False
    beta_to_spacing: float = 0.85
    min_net_pct: float = 0.20
    max_net_pct: float = 1.20
    inv_relief_factor: float = 0.35
    exit_fee_buffer_pct: Decimal = Decimal("0.05")  # 5 bps safe exit fee buffer (>= 2 bps maker)
    decay_halflife_hours: float = 0.0  # >0 enables time-decay toward decay_floor_pct (strictly >= +0.10% NET profit)
    decay_floor_pct: float = 0.20

    def target_net_pct(
        self,
        entry_spacing_pct: float,
        inventory_ratio: float = 0.0,
        *,
        hold_hours: float = 0.0,
    ) -> float:
        rho = _clamp_float(float(inventory_ratio), 0.0, 1.0)
        relief = max(0.35, 1.0 - self.inv_relief_factor * rho)
        raw = self.beta_to_spacing * float(entry_spacing_pct) * relief
        base_pct = _clamp_float(raw, self.min_net_pct, self.max_net_pct)
        if self.decay_halflife_hours > 0.0 and hold_hours > 0.0:
            floor_pct = max(0.10, min(base_pct, self.decay_floor_pct))
            decay = math.exp(-math.log(2.0) * float(hold_hours) / self.decay_halflife_hours)
            return max(floor_pct, floor_pct + (base_pct - floor_pct) * decay)
        return base_pct


def create_tp_policy(spec: str) -> DynamicTpPolicy:
    """Parse TP policy spec (`legacy_ppc`, `net_dyn`, `net_dyn_<beta>_<min>_<max>_<relief>`, `net_fixed_<pct>`, `net_decay_<init>_<floor>_<halflife_h>`)."""
    key = spec.strip().lower()
    if key in {"legacy", "legacy_ppc", "ppc"}:
        return DynamicTpPolicy(name="legacy_ppc", use_net_protection=False)
    if key == "net_dyn":
        return DynamicTpPolicy(name="net_dyn", use_net_protection=True)
    parts = key.split("_")
    if len(parts) == 6 and parts[0] == "net" and parts[1] == "dyn":
        beta = float(parts[2])
        lo = float(parts[3])
        hi = float(parts[4])
        rel = float(parts[5])
        if beta <= 0.0 or not (0.02 <= lo <= hi <= 10.0) or not (0.0 <= rel < 1.0):
            raise ValueError(f"invalid net_dyn TP spec {spec!r}")
        return DynamicTpPolicy(
            name=key,
            use_net_protection=True,
            beta_to_spacing=beta,
            min_net_pct=lo,
            max_net_pct=hi,
            inv_relief_factor=rel,
        )
    if len(parts) == 3 and parts[0] == "net" and parts[1] == "fixed":
        pct = float(parts[2])
        if not (0.02 <= pct <= 10.0):
            raise ValueError(f"invalid net_fixed TP spec {spec!r}")
        return DynamicTpPolicy(
            name=key,
            use_net_protection=True,
            beta_to_spacing=1.0,
            min_net_pct=pct,
            max_net_pct=pct,
            inv_relief_factor=0.0,
        )
    if len(parts) == 5 and parts[0] == "net" and parts[1] == "decay":
        init_pct = float(parts[2])
        floor_pct = float(parts[3])
        halflife_h = float(parts[4])
        if not (0.10 <= floor_pct <= init_pct <= 10.0) or not (1.0 <= halflife_h <= 720.0):
            raise ValueError(f"invalid net_decay TP spec {spec!r}")
        return DynamicTpPolicy(
            name=key,
            use_net_protection=True,
            beta_to_spacing=1.0,
            min_net_pct=init_pct,
            max_net_pct=init_pct,
            inv_relief_factor=0.0,
            decay_halflife_hours=halflife_h,
            decay_floor_pct=floor_pct,
        )
    raise ValueError(
        f"unknown TP policy spec {spec!r}; try legacy_ppc, net_dyn, net_fixed_0.8, or net_decay_1.2_0.25_24"
    )


# =============================================================================
# Pluggable Closed-Bar SizeProvider (Fixed & Dynamic Order Sizing under <=2 ETH)
# =============================================================================


class SizeProvider(Protocol):
    """Strictly causal closed-bar / level-aware order sizing controller (ETH per grid entry)."""

    @property
    def name(self) -> str: ...

    @property
    def mode(self) -> str: ...

    @property
    def is_dynamic(self) -> bool: ...

    @property
    def min_order_qty(self) -> float: ...

    @property
    def max_order_qty(self) -> float: ...

    def reset(self) -> None: ...

    def on_closed_bar(self, bar: Bar) -> None: ...

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float: ...


class FixedOrderSize:
    """Mode 1 (`fixed_qty`): Static ETH quantity per grid level (e.g. `0.01` or `0.03` ETH)."""

    def __init__(self, qty: float = 0.01, *, name: str | None = None) -> None:
        if not math.isfinite(qty) or not (0.001 <= qty <= 2.0):
            raise ValueError(f"FixedOrderSize qty must be in [0.001, 2.0], got {qty!r}")
        self._qty = float(qty)
        self._name = name or f"size_fixed_{self._qty:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "fixed_qty"

    @property
    def is_dynamic(self) -> bool:
        return False

    @property
    def min_order_qty(self) -> float:
        return self._qty

    @property
    def max_order_qty(self) -> float:
        return self._qty

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> None:
        return None

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        return self._qty


class ConstantUsdSize:
    """Mode 2 (`constant_usd`): Value-averaging sizing (`target_usd / level_price`), buying more ETH at lower prices."""

    def __init__(
        self,
        target_usd: float = 85.0,
        *,
        min_qty: float = 0.005,
        max_qty: float = 0.25,
        name: str | None = None,
    ) -> None:
        if not math.isfinite(target_usd) or not (5.0 <= target_usd <= 5000.0):
            raise ValueError(f"ConstantUsdSize target_usd must be in [5, 5000], got {target_usd!r}")
        if not (0.001 <= min_qty <= max_qty <= 2.0):
            raise ValueError(f"invalid ConstantUsdSize bounds [{min_qty}, {max_qty}]")
        self.target_usd = float(target_usd)
        self._min_qty = float(min_qty)
        self._max_qty = float(max_qty)
        self._name = name or f"size_usd_{self.target_usd:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "constant_usd"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_order_qty(self) -> float:
        return self._min_qty

    @property
    def max_order_qty(self) -> float:
        return self._max_qty

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> None:
        return None

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        raw = self.target_usd / max(float(level_price), 1e-6)
        return _clamp_float(raw, self._min_qty, self._max_qty)


class DepthProgressiveSize:
    """Mode 3 (`depth_progressive`): Light initial/top size scaling up on deeper 30d drawdowns & inventory depth."""

    def __init__(
        self,
        base_qty: float = 0.015,
        max_qty: float = 0.055,
        power: float = 1.15,
        *,
        lookback_bars: int = 43_200,
        full_dd_pct: float = 35.0,
        name: str | None = None,
    ) -> None:
        if not (
            0.001 <= base_qty <= max_qty <= 2.0
            and 0.0 < power < math.inf
            and lookback_bars >= 10
            and 1.0 < full_dd_pct < math.inf
        ):
            raise ValueError("invalid DepthProgressiveSize parameters")
        self.base_qty = float(base_qty)
        self._max_qty = float(max_qty)
        self.power = float(power)
        self.lookback_bars = int(lookback_bars)
        self.full_dd_pct = float(full_dd_pct)
        self._name = name or f"size_prog_{self.base_qty:g}_{self._max_qty:g}"
        self._idx = 0
        self._max_deque: deque[tuple[int, float]] = deque()

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "depth_progressive"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_order_qty(self) -> float:
        return self.base_qty

    @property
    def max_order_qty(self) -> float:
        return self._max_qty

    def reset(self) -> None:
        self._idx = 0
        self._max_deque.clear()

    def on_closed_bar(self, bar: Bar) -> None:
        self._idx += 1
        h = max(bar.high, bar.close, 1e-9)
        cutoff = self._idx - self.lookback_bars
        while self._max_deque and self._max_deque[0][0] <= cutoff:
            self._max_deque.popleft()
        while self._max_deque and self._max_deque[-1][1] <= h:
            self._max_deque.pop()
        self._max_deque.append((self._idx, h))

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        ref_high = self._max_deque[0][1] if self._max_deque else max(float(level_price), 1e-6)
        dd_pct = max(0.0, (ref_high - float(level_price)) / max(ref_high, 1e-6) * 100.0)
        dd_prog = _clamp_float(dd_pct / self.full_dd_pct, 0.0, 1.0)
        inv_prog = _clamp_float(float(inventory_ratio), 0.0, 1.0)
        prog = max(dd_prog, inv_prog)
        raw = self.base_qty + (self._max_qty - self.base_qty) * (prog ** self.power)
        return _clamp_float(raw, self.base_qty, self._max_qty)


class InverseVolSize:
    """Mode 4 (`inverse_vol`): Causal closed-bar Wilder ATR% volatility-targeted sizing (smaller in crashes, larger in calm chop)."""

    def __init__(
        self,
        base_qty: float = 0.03,
        period: int = 60,
        ref_atr_pct: float = 0.10,
        *,
        min_mult: float = 0.40,
        max_mult: float = 1.80,
        name: str | None = None,
    ) -> None:
        if not (0.001 <= base_qty <= 1.0) or period < 2 or ref_atr_pct <= 0.0 or not (0.1 <= min_mult <= max_mult <= 4.0):
            raise ValueError("invalid InverseVolSize parameters")
        self.base_qty = float(base_qty)
        self.period = int(period)
        self.ref_atr_pct = float(ref_atr_pct)
        self.min_mult = float(min_mult)
        self.max_mult = float(max_mult)
        self._min_qty = max(0.001, self.base_qty * self.min_mult)
        self._max_qty = min(2.0, self.base_qty * self.max_mult)
        self._name = name or f"size_invvol_{self.base_qty:g}_{self.period}_{self.ref_atr_pct:g}"
        self._prev_close: float | None = None
        self._atr: float | None = None
        self._tr_sum = 0.0
        self._count = 0
        self._atr_pct: float | None = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "inverse_vol"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_order_qty(self) -> float:
        return self._min_qty

    @property
    def max_order_qty(self) -> float:
        return self._max_qty

    def reset(self) -> None:
        self._prev_close = None
        self._atr = None
        self._tr_sum = 0.0
        self._count = 0
        self._atr_pct = None

    def on_closed_bar(self, bar: Bar) -> None:
        c = max(bar.close, 1e-9)
        h = max(bar.high, c)
        l = max(min(bar.low, c), 1e-9)
        self._count += 1
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self._prev_close = c
        if self._count < self.period:
            self._tr_sum += tr
            return
        if self._count == self.period:
            self._tr_sum += tr
            self._atr = self._tr_sum / self.period
        else:
            assert self._atr is not None
            self._atr = (self._atr * (self.period - 1) + tr) / self.period
        self._atr_pct = (self._atr / c) * 100.0

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        if self._atr_pct is None:
            return self.base_qty
        mult = _clamp_float(self.ref_atr_pct / max(self._atr_pct, 0.015), self.min_mult, self.max_mult)
        return _clamp_float(self.base_qty * mult, self._min_qty, self._max_qty)


class EquityPctSize:
    """Mode 5 (`equity_pct`): Allocates `pct%` of current realized equity (`usd / level_price`) per bullet."""

    def __init__(
        self,
        equity_pct: float = 0.85,
        *,
        min_qty: float = 0.005,
        max_qty: float = 0.25,
        name: str | None = None,
    ) -> None:
        if not math.isfinite(equity_pct) or not (0.05 <= equity_pct <= 20.0):
            raise ValueError(f"EquityPctSize equity_pct must be in [0.05, 20.0], got {equity_pct!r}")
        if not (0.001 <= min_qty <= max_qty <= 2.0):
            raise ValueError(f"invalid EquityPctSize bounds [{min_qty}, {max_qty}]")
        self.equity_pct = float(equity_pct)
        self._min_qty = float(min_qty)
        self._max_qty = float(max_qty)
        self._name = name or f"size_eqpct_{self.equity_pct:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "equity_pct"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_order_qty(self) -> float:
        return self._min_qty

    @property
    def max_order_qty(self) -> float:
        return self._max_qty

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> None:
        return None

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        usd_alloc = max(1000.0, float(current_equity_usd)) * (self.equity_pct / 100.0)
        return _clamp_float(usd_alloc / max(float(level_price), 1e-6), self._min_qty, self._max_qty)


class DrawdownThrottledUsdSize:
    """Mode 6 (`usd_dd_throttle`): Constant-USD base that smoothly throttles size as inventory utilization rises.

    Preserves full turnover velocity when inventory is light (`rho -> 0`) and stretches remaining
    ammo smoothly during deep drawdowns (`usd_eff = target_usd / (1 + throttle_gain * rho)`).
    """

    def __init__(
        self,
        target_usd: float = 55.0,
        *,
        min_qty: float = 0.01,
        max_qty: float = 0.05,
        throttle_gain: float = 1.2,
        name: str | None = None,
    ) -> None:
        if not math.isfinite(target_usd) or not (10.0 <= target_usd <= 2000.0):
            raise ValueError(f"DrawdownThrottledUsdSize target_usd out of range: {target_usd!r}")
        if not (0.001 <= min_qty <= max_qty <= 2.0) or not (0.0 <= throttle_gain <= 10.0):
            raise ValueError("invalid DrawdownThrottledUsdSize bounds")
        self.target_usd = float(target_usd)
        self._min_qty = float(min_qty)
        self._max_qty = float(max_qty)
        self.throttle_gain = float(throttle_gain)
        self._name = name or f"size_usddd_{self.target_usd:g}_{self._min_qty:g}_{self._max_qty:g}_{self.throttle_gain:g}"

    @property
    def name(self) -> str:
        return self._name

    @property
    def mode(self) -> str:
        return "usd_dd_throttle"

    @property
    def is_dynamic(self) -> bool:
        return True

    @property
    def min_order_qty(self) -> float:
        return self._min_qty

    @property
    def max_order_qty(self) -> float:
        return self._max_qty

    def reset(self) -> None:
        return None

    def on_closed_bar(self, bar: Bar) -> None:
        return None

    def compute_order_qty(
        self,
        *,
        level_price: float,
        zone_high: float,
        zone_low: float,
        inventory_ratio: float = 0.0,
        current_equity_usd: float = 10000.0,
    ) -> float:
        rho = _clamp_float(float(inventory_ratio), 0.0, 1.0)
        usd_eff = self.target_usd / (1.0 + self.throttle_gain * rho)
        return _clamp_float(usd_eff / max(float(level_price), 1e-6), self._min_qty, self._max_qty)


def create_size_provider(spec: str) -> SizeProvider:
    """Factory creating built-in SizeProviders from compact spec strings.

    Supported formats:
    1. `size_fixed_<qty>` (e.g. `size_fixed_0.01`, `size_fixed_0.03`)
    2. `size_usd_<usd>[_<min_q>_<max_q>]` (e.g. `size_usd_85`)
    3. `size_prog_<base_q>_<max_q>[_<power>[_<full_dd_pct>]]` (e.g. `size_prog_0.015_0.03_1.15_50`)
       Full depth is the price decline from the rolling high, expressed in percentage points.
    4. `size_invvol_<base_q>_<period>[_<ref_atr_pct>]` (e.g. `size_invvol_0.03_60_0.10`)
    5. `size_eqpct_<pct>[_<min_q>_<max_q>]` (e.g. `size_eqpct_0.85`)
    6. `size_usddd_<usd>_<min_q>_<max_q>_<throttle_gain>` (e.g. `size_usddd_55_0.01_0.05_1.2`)
    """
    key = spec.strip().lower()
    parts = key.split("_")
    if len(parts) == 3 and parts[0] == "size" and parts[1] == "fixed":
        return FixedOrderSize(float(parts[2]), name=key)
    if len(parts) in {3, 5} and parts[0] == "size" and parts[1] == "usd":
        kw = {"min_qty": float(parts[3]), "max_qty": float(parts[4])} if len(parts) == 5 else {}
        return ConstantUsdSize(float(parts[2]), name=key, **kw)
    if len(parts) == 6 and parts[0] == "size" and parts[1] == "usddd":
        return DrawdownThrottledUsdSize(
            float(parts[2]),
            min_qty=float(parts[3]),
            max_qty=float(parts[4]),
            throttle_gain=float(parts[5]),
            name=key,
        )
    if len(parts) in {4, 5, 6} and parts[0] == "size" and parts[1] == "prog":
        power = float(parts[4]) if len(parts) >= 5 else 1.15
        full_dd_pct = float(parts[5]) if len(parts) == 6 else 35.0
        return DepthProgressiveSize(float(parts[2]), float(parts[3]), power, full_dd_pct=full_dd_pct, name=key)
    if len(parts) in {4, 5} and parts[0] == "size" and parts[1] == "invvol":
        ref_atr = float(parts[4]) if len(parts) == 5 else 0.10
        return InverseVolSize(float(parts[2]), int(parts[3]), ref_atr, name=key)
    if len(parts) in {3, 5} and parts[0] == "size" and parts[1] == "eqpct":
        kw = {"min_qty": float(parts[3]), "max_qty": float(parts[4])} if len(parts) == 5 else {}
        return EquityPctSize(float(parts[2]), name=key, **kw)
    raise ValueError(
        f"unknown size spec {spec!r}; try size_fixed_0.03, size_usd_85, "
        "size_usddd_55_0.01_0.05_1.2, size_prog_0.015_0.055, size_invvol_0.03_60_0.10, or size_eqpct_0.85"
    )
