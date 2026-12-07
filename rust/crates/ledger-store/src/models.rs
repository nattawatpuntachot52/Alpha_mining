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
