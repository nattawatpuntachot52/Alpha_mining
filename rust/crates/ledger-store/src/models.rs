use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "SCREAMING_SNAKE_CASE")]
pub enum LotStatus {
    OpenBuy,
    Holding,
    OpenTp,
    Closed,
    Canceled,
}

impl LotStatus {
    #[must_use]
    pub const fn as_str(self) -> &'static str {
        match self {
            Self::OpenBuy => "OPEN_BUY",
            Self::Holding => "HOLDING",
            Self::OpenTp => "OPEN_TP",
            Self::Closed => "CLOSED",
            Self::Canceled => "CANCELED",
        }
    }

    #[must_use]
    pub fn parse(raw: &str) -> Self {
        match raw.trim().to_ascii_uppercase().as_str() {
            "OPEN_BUY" => Self::OpenBuy,
            "HOLDING" => Self::Holding,
            "OPEN_TP" => Self::OpenTp,
            "CLOSED" => Self::Closed,
            _ => Self::Canceled,
        }
    }
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct LotRecord {
    pub lot_id: i64,
    pub client_buy_id: String,
    pub buy_order_id: String,
    pub target_buy_price: f64,
    pub target_qty: f64,
    pub avg_entry_price: f64,
    pub filled_buy_qty: f64,
    pub buy_fee_usd: f64,
    pub tp_price: f64,
    pub client_sell_id: String,
    pub sell_order_id: String,
    pub filled_sell_qty: f64,
    pub avg_exit_price: f64,
    pub sell_fee_usd: f64,
    pub realized_pnl_usd: f64,
    pub status: String,
    pub model_spec: String,
    pub created_utc: String,
    pub updated_utc: String,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct LedgerSummary {
    pub bot_open_qty: f64,
    pub bot_pending_buy_qty: f64,
    pub bot_committed_qty: f64,
    pub bot_unrealized_pnl: f64,
    pub bot_realized_cashflow: f64,
    pub closed_trades: usize,
    pub open_buy_orders: usize,
    pub open_tp_orders: usize,
    pub holding_lots: usize,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct CapitalAdjustment {
    pub ts_ms: i64,
    pub ts_utc: String,
    pub mode: String,
    pub delta_usdc: f64,
    pub capital_before_usdc: f64,
    pub capital_after_usdc: f64,
    pub note: String,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct CapitalEventRow {
    pub event_id: i64,
    pub ts_ms: i64,
    pub ts_utc: String,
    pub mode: String,
    pub delta_usdc: f64,
    pub capital_before_usdc: f64,
    pub capital_after_usdc: f64,
    pub note: String,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct EventRow {
    pub event_id: i64,
    pub ts_utc: String,
    pub level: String,
    pub code: String,
    pub message: String,
}

/// Immutable append-only RiskGate / Execution audit trail entry (CER Gate H invariant).
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct AuditEvent {
    pub audit_id: i64,
    pub ts_ms: i64,
    pub ts_utc: String,
    pub mode: String,
    pub event_type: String,
    pub client_order_id: String,
    pub symbol: String,
    pub decision: String,
    pub reason: String,
    pub payload_json: String,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct SeenTradeInput {
    pub trade_id: String,
    pub order_id: String,
    pub client_order_id: String,
    pub lot_id: i64,
    pub side: String,
    pub qty: f64,
    pub price: f64,
    pub quote_qty: f64,
    pub commission: f64,
    pub realized_pnl: f64,
    pub is_maker: bool,
    pub trade_time_ms: i64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct MatchedTradeRow {
    pub trade_id: String,
    pub order_id: String,
    pub client_order_id: String,
    pub lot_id: i64,
    pub side: String,
    pub qty: f64,
    pub price: f64,
    pub quote_qty: f64,
    pub commission: f64,
    pub realized_pnl: f64,
    pub is_maker: i32,
    pub trade_time_ms: i64,
    pub recorded_utc: String,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct EquitySnapshotRow {
    pub snap_id: i64,
    pub ts_ms: i64,
    pub ts_utc: String,
    pub eth_price: f64,
    pub bot_realized_cf: f64,
    pub bot_unrealized_pnl: f64,
    pub bot_equity_delta: f64,
    pub open_qty: f64,
    pub pending_buy_qty: f64,
    pub inventory_cost_usd: f64,
    pub pending_buy_usd: f64,
    pub cap_usd: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct WeeklyCashflowPoint {
    pub week: String,
    pub net_cf: f64,
    pub trades: usize,
    pub volume_usdc: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct AccumulatedCfPoint {
    pub ts: String,
    pub lot_id: i64,
    pub cashflow: f64,
    pub pnl: f64,
    pub cum_cf: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct EquityCurvePoint {
    pub ts: String,
    pub bot_ret_pct: f64,
    pub eth_ret_pct: f64,
    pub cap_util_pct: f64,
    pub inventory_cost_usd: f64,
    pub pending_buy_usd: f64,
    pub open_qty: f64,
    pub eth_price: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct CapitalUtilization {
    pub inventory_cost_usd: f64,
    pub pending_buy_usd: f64,
    pub total_committed_usd: f64,
    pub allocated_cap_usd: f64,
    pub qty_util_pct: f64,
    pub cost_util_pct: f64,
    pub open_qty: f64,
    pub pending_buy_qty: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct ExecutedVolumeSummary {
    pub buy_volume_eth: f64,
    pub sell_volume_eth: f64,
    pub total_volume_eth: f64,
    pub buy_turnover_usdc: f64,
    pub sell_turnover_usdc: f64,
    pub total_turnover_usdc: f64,
    pub total_fees_usdc: f64,
    pub matched_trade_count: usize,
    pub maker_trade_count: usize,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct BetaMetrics {
    pub realized_beta_vs_eth: f64,
    pub corr_vs_eth: f64,
    pub instant_exposure_beta: f64,
    pub sample_count: usize,
    pub inception_date: String,
    pub day_count: usize,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct PriceZoneOrderPoint {
    pub lot_id: i64,
    pub status: String,
    pub entry_price: f64,
    pub buy_qty: f64,
    pub rem_qty: f64,
    pub tp_price: f64,
    pub exit_price: f64,
    pub sell_qty: f64,
    pub realized_cf: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct PriceZoneBin {
    pub bin_low: f64,
    pub bin_high: f64,
    pub label: String,
    pub entry_count: usize,
    pub exit_count: usize,
    pub active_hold_count: usize,
    pub pending_tp_count: usize,
    pub entry_qty: f64,
    pub exit_qty: f64,
    pub active_hold_qty: f64,
    pub pending_tp_qty: f64,
    pub entry_notional_usd: f64,
    pub exit_notional_usd: f64,
    pub active_hold_cost_usd: f64,
    pub realized_cf_usd: f64,
    pub total_orders: usize,
    pub total_volume_eth: f64,
    pub total_notional_usd: f64,
    pub intensity_pct: f64,
    pub share_pct: f64,
    pub tier: String,
    pub is_live_sector: bool,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct PriceZoneProfile {
    pub bin_size: f64,
    pub order_points: Vec<PriceZoneOrderPoint>,
    pub bins: Vec<PriceZoneBin>,
    pub poc_bin: Option<PriceZoneBin>,
    pub top_cf_bin: Option<PriceZoneBin>,
    pub heaviest_hold_bin: Option<PriceZoneBin>,
    pub total_entries: usize,
    pub total_exits: usize,
    pub min_exec_price: f64,
    pub max_exec_price: f64,
    pub active_span_usd: f64,
    pub zone_low: f64,
    pub zone_high: f64,
    pub current_price: f64,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct LedgerAnalytics {
    pub capital_base_usd: f64,
    pub weekly_realized_cf: Vec<WeeklyCashflowPoint>,
    pub weekly_mean_cf: f64,
    pub accumulated_cf_series: Vec<AccumulatedCfPoint>,
    pub equity_vs_eth_series: Vec<EquityCurvePoint>,
    pub capital_utilization: CapitalUtilization,
    pub executed_volume: ExecutedVolumeSummary,
    pub beta: BetaMetrics,
    pub capital_events: Vec<CapitalEventRow>,
    pub price_zone_profile: PriceZoneProfile,
}
