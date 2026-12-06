use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use thiserror::Error;
use trading_core::SignalValue;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "UPPERCASE")]
pub enum OrderSide {
    Buy,
    Sell,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "UPPERCASE")]
pub enum TimeInForce {
    Gtx,
    Gtc,
    Ioc,
}

/// Instrument classification so options invariants (No Naked Short / Mark-Up) are checked statically.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub enum OrderInstrument {
    /// Linear USD-M or Portfolio Margin Perpetual / Futures (e.g. Plan Z1 `ETHUSDC`).
    FuturesLinear,
    /// Spot asset.
    Spot,
    /// Buying Call or Put (bounded loss = premium paid).
    LongOption { strike: Decimal, is_call: bool },
    /// Selling Put (requires 100% cash-secured reserve OR explicit defined-risk wing loss cap).
    ShortPut {
        strike: Decimal,
        capped_wing_max_loss_usd: Option<Decimal>,
    },
    /// Selling Call (requires 100% held spot inventory OR explicit defined-risk wing loss cap).
    ShortCall {
        strike: Decimal,
        capped_wing_max_loss_usd: Option<Decimal>,
    },
}

/// Unchecked order intent produced by a strategy or operator before `RiskGate` approval.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct CandidateOrder {
    pub client_order_id: String,
    pub symbol: String,
    pub instrument: OrderInstrument,
    pub side: OrderSide,
    pub price: Decimal,
    pub qty: Decimal,
    pub time_in_force: TimeInForce,
    pub reduce_only: bool,
    /// Explicit worst-case incremental loss in USD contributed by this intent (`O12` contract).
    pub incremental_worst_case_loss_usd: Decimal,
}

/// O11 / O14 two-tier kill switch state.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
pub enum KillSwitchState {
    /// Normal trading permitted within all invariants.
    Normal,
    /// O14 Soft Kill: blocks new Buy/Carry/Short-Option entries; permits reduce-only exits and protective Long Options.
    SoftKillCarry,
    /// O11 Hard Kill: blocks all new risk; permits only explicit emergency reduce-only exits.
    HardKillAll,
}

/// Real-time market feed & microstructure health (`O10` + Dead-Man's Switch).
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct MarketHealth {
    pub now_ms: i64,
    pub last_tick_ms: i64,
    pub bid: Decimal,
    pub ask: Decimal,
    pub mark_price: Decimal,
    pub lower_collar_price: Decimal,
    pub upper_collar_price: Decimal,
    pub signal: SignalValue,
    pub surface_sanity_ok: bool,
}

/// Current live account, inventory, and options coverage snapshot.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct PortfolioState {
    pub bot_open_qty: Decimal,
    pub bot_pending_buy_qty: Decimal,
    pub held_spot_inventory_qty: Decimal,
    pub available_cash_usd: Decimal,
    pub segregated_profit_reserve_usd: Decimal,
    pub uni_mmr: Decimal,
    pub current_worst_case_loss_usd: Decimal,
    /// Active Long Put quantity providing downside Mark-Up protection (Owner Doctrine Layer 3).
    pub long_put_coverage_qty: Decimal,
    /// Highest Long Put strike acting as Mark-Up ceiling when Mark-Up mode is active.
    pub long_put_markup_strike: Option<Decimal>,
    pub kill_switch: KillSwitchState,
}

impl PortfolioState {
    #[must_use]
    pub fn committed_futures_qty(&self) -> Decimal {
        self.bot_open_qty + self.bot_pending_buy_qty
    }
}

/// Hard Risk Policy enforced deterministically by `RiskGate`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct RiskPolicy {
    pub symbol: String,
    pub client_prefix: String,
    pub zone_low: Decimal,
    pub zone_high: Decimal,
    pub max_open_qty: Decimal,
    pub max_order_qty: Decimal,
    pub max_portfolio_loss_usd: Decimal,
    pub max_carry_wing_loss_usd: Decimal,
    pub min_unimmr: Decimal,
    pub min_available_usd: Decimal,
    pub max_feed_stale_ms: i64,
    pub max_spread_bps: Decimal,
    /// When true, non-reduce-only Long Futures must obey Owner's Long Put Mark-Up rule.
    pub enforce_long_put_markup: bool,
    /// When true, non-reduce-only Futures Buy requires `signal == SignalValue::Armed`.
    pub require_armed_signal_for_buy: bool,
}

/// Deterministic, auditable rejection reasons returned by `RiskGate`.
#[derive(Debug, Error, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub enum RiskRejection {
    #[error("invalid policy configuration: {0}")]
    InvalidPolicy(String),

    #[error("invalid order field: {0}")]
    InvalidOrder(String),

    #[error("symbol mismatch: expected {expected}, got {actual}")]
    SymbolMismatch { expected: String, actual: String },

    #[error("MANAGED_ONLY violation: client_order_id {cid:?} lacks required prefix {prefix:?}")]
    PrefixMismatch { cid: String, prefix: String },

    #[error("hard kill switch active: only reduce-only exits permitted")]
    HardKillActive,

    #[error(
        "soft kill carry active: new entry or short carry blocked while core protection remains"
    )]
    SoftKillCarryActive,

    #[error("market feed stale: age {age_ms}ms exceeds limit {max_stale_ms}ms")]
    StaleMarketFeed { age_ms: i64, max_stale_ms: i64 },

    #[error("invalid quote or spread: bid={bid}, ask={ask}, spread_bps={spread_bps} > max={max_spread_bps}")]
    ExecutionSpreadTooWide {
        bid: Decimal,
        ask: Decimal,
        spread_bps: Decimal,
        max_spread_bps: Decimal,
    },

    #[error("O3 surface sanity check failed")]
    SurfaceSanityFailed,

    #[error("boolean signal gate blocked entry: signal={0:?}")]
    SignalNotArmed(SignalValue),

    #[error("price {price} outside configured zone [{zone_low}, {zone_high}]")]
    OutsideZone {
        price: Decimal,
        zone_low: Decimal,
        zone_high: Decimal,
    },

    #[error("price {price} outside exchange percent-price collar [{lower}, {upper}]")]
    OutsidePriceCollar {
        price: Decimal,
        lower: Decimal,
        upper: Decimal,
    },

    #[error("order qty {qty} exceeds single-order cap {max_order_qty}")]
    OrderQtyExceedsCap {
        qty: Decimal,
        max_order_qty: Decimal,
    },

    #[error("projected committed qty {projected} exceeds max_open_qty {max_open_qty}")]
    ExposureCapExceeded {
        projected: Decimal,
        max_open_qty: Decimal,
    },

    #[error("margin health below threshold: uniMMR={uni_mmr} (min {min_unimmr}), avail={available_usd} (min {min_available_usd})")]
    MarginHealthBreach {
        uni_mmr: Decimal,
        min_unimmr: Decimal,
        available_usd: Decimal,
        min_available_usd: Decimal,
    },

    #[error(
        "O12 worst-case loss bound breached: projected {projected_loss_usd} > L_max {max_loss_usd}"
    )]
    WorstCaseLossExceeded {
        projected_loss_usd: Decimal,
        max_loss_usd: Decimal,
    },

    #[error("naked short option strictly forbidden (must be 100% cash-secured/covered or wing-capped <= L_carry_max)")]
    NakedShortForbidden,

    #[error("Long Put Mark-Up violation: projected Long Futures {projected_futures} exceeds Long Put coverage {long_put_coverage}")]
    FuturesExceedsLongPutCoverage {
        projected_futures: Decimal,
        long_put_coverage: Decimal,
    },

    #[error("Long Put Mark-Up violation: entry price {price} exceeds Long Put Mark-Up strike {markup_strike:?}")]
    PriceAboveLongPutMarkUp {
        price: Decimal,
        markup_strike: Option<Decimal>,
    },

    #[error("RP Scenario B violation: requested increase {increase_usd} exceeds realized profit reserve {realized_profit_usd} (principal capital untouchable)")]
    RpUpgradeUsesPrincipalCapital {
        increase_usd: Decimal,
        realized_profit_usd: Decimal,
    },

    #[error("O13/O14 Theta Death violation: net theta {net_theta_daily} breaches budget -{theta_budget_daily} without cashflow reserve")]
    ThetaBudgetBreached {
        net_theta_daily: Decimal,
        theta_budget_daily: Decimal,
    },
}
