use clap::ValueEnum;
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use trading_core::TpMode;

/// Safe Deployment Ladder execution modes (Step 2 Shadow -> Step 3 Canary -> Step 4 Live).
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize, ValueEnum)]
#[serde(rename_all = "SCREAMING_SNAKE_CASE")]
pub enum ExecutionMode {
    /// Connects to live WebSocket feeds, computes exact decisions & RiskGate audits, sends ZERO orders.
    Shadow,
    /// Simulates Maker order matching locally on live WebSocket ticks, sends ZERO real orders.
    Paper,
    /// Real exchange execution clamped strictly by `canary_max_open_qty` hard ceiling.
    Canary,
    /// Full live execution gated by `risk_gate::ApprovedOrder` and Kill Switches.
    Live,
}

impl ExecutionMode {
    #[must_use]
    pub const fn as_str(self) -> &'static str {
        match self {
            Self::Shadow => "SHADOW",
            Self::Paper => "PAPER",
            Self::Canary => "CANARY",
            Self::Live => "LIVE",
        }
    }

    #[must_use]
    pub const fn sends_live_orders(self) -> bool {
        matches!(self, Self::Canary | Self::Live)
    }
}

/// Complete Plan Z1 runtime configuration matching `engine.py::Z1BotConfig` + Canary/Safety caps.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct RuntimeConfig {
    pub mode: ExecutionMode,
    pub symbol: String,
    pub zone_low: Decimal,
    pub zone_high: Decimal,
    pub max_open_qty: Decimal,
    pub canary_max_open_qty: Decimal,
    pub base_order_qty: Decimal,
    pub auto_min_notional: bool,
    pub min_notional_usdc: Decimal,
    pub signal_spec: String,
    pub spacing_spec: String,
    pub tp_mode: TpMode,
    pub tp_net_pct: Decimal,
    pub tp_fee_buffer_pct: Decimal,
    pub time_in_force: String,
    pub client_prefix: String,
    pub poll_interval_sec: f64,
    pub account_refresh_sec: f64,
    pub max_feed_stale_ms: i64,
    pub max_spread_bps: Decimal,
    pub max_portfolio_loss_usd: Decimal,
    pub enforce_long_put_markup: bool,
}

impl Default for RuntimeConfig {
    fn default() -> Self {
        Self {
            mode: ExecutionMode::Shadow,
            symbol: "ETHUSDC".into(),
            zone_low: Decimal::from(1000),
            zone_high: Decimal::from(2000),
            max_open_qty: Decimal::new(20, 2),        // 0.20 ETH
            canary_max_open_qty: Decimal::new(10, 2), // 0.10 ETH hard ceiling in Canary mode
            base_order_qty: Decimal::new(12, 3),      // 0.012 ETH
            auto_min_notional: true,
            min_notional_usdc: Decimal::new(205, 1), // 20.5 USDC
            signal_spec: "tf5m:spring_hooke_45_-0.5_0.6".into(),
            spacing_spec: "atr_60_4.5_0.35_1.40".into(),
            tp_mode: TpMode::NetDyn,
            tp_net_pct: Decimal::new(15, 1),       // 1.5%
            tp_fee_buffer_pct: Decimal::new(5, 2), // 0.05%
            time_in_force: "GTX".into(),
            client_prefix: "Z1B218".into(),
            poll_interval_sec: 0.25,
            account_refresh_sec: 4.0,
            max_feed_stale_ms: 5_000,
            max_spread_bps: Decimal::from(25),
            max_portfolio_loss_usd: Decimal::from(400),
            enforce_long_put_markup: false,
        }
    }
}

impl RuntimeConfig {
    /// Effective exposure cap: strictly clamps `max_open_qty <= canary_max_open_qty` in `Canary` mode.
    #[must_use]
    pub fn effective_max_open_qty(&self) -> Decimal {
        match self.mode {
            ExecutionMode::Canary => self.max_open_qty.min(self.canary_max_open_qty),
            _ => self.max_open_qty,
        }
    }
}
