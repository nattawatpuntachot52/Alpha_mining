use async_trait::async_trait;
use risk_gate::ApprovedOrder;
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use trading_core::{
    check_butterfly_convexity, check_call_bounds, check_put_bounds, check_strike_monotonicity, Bar,
    OptionKind, SymbolFilters,
};

use crate::error::ExchangeResult;

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct BookTicker {
    pub symbol: String,
    pub bid: Decimal,
    pub ask: Decimal,
    pub event_time_ms: i64,
}

#[derive(Debug, Clone, Copy, PartialEq, Serialize, Deserialize)]
pub struct OrderBookLevel {
    pub price: f64,
    pub qty: f64,
}

#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
pub struct OrderBookSnapshot {
    pub symbol: String,
    pub event_time_ms: i64,
    pub bids: Vec<OrderBookLevel>,
    pub asks: Vec<OrderBookLevel>,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct AccountSummary {
    pub account_type: String,
    pub equity_usd: Decimal,
    pub wallet_balance_usd: Decimal,
    pub available_balance_usd: Decimal,
    pub uni_mmr: Decimal,
    pub position_qty: Decimal,
    pub unrealized_pnl_usd: Decimal,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ExchangeOrder {
    pub order_id: String,
    pub client_order_id: String,
    pub symbol: String,
    pub side: String,
    pub status: String,
    pub price: Decimal,
    pub orig_qty: Decimal,
    pub executed_qty: Decimal,
    pub avg_price: Decimal,
    pub reduce_only: bool,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct OrderReceipt {
    pub order_id: String,
    pub client_order_id: String,
    pub status: String,
    pub price: Decimal,
    pub orig_qty: Decimal,
    pub executed_qty: Decimal,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct UserTrade {
    pub trade_id: String,
    pub order_id: String,
    pub symbol: String,
    pub side: String,
    pub qty: Decimal,
    pub price: Decimal,
    pub quote_qty: Decimal,
    pub commission: Decimal,
    pub realized_pnl: Decimal,
    pub is_maker: bool,
    pub time_ms: i64,
}

/// Venue-agnostic execution interface.
///
/// Notice `submit_order` requires a sealed `risk_gate::ApprovedOrder`, making it a
/// compile-time error to send any order that did not pass the RiskGate Invariant Kernel.
#[async_trait]
pub trait ExchangeVenue: Send + Sync {
    async fn fetch_symbol_filters(&self, symbol: &str) -> ExchangeResult<SymbolFilters>;
    async fn fetch_klines_1m(&self, symbol: &str, limit: usize) -> ExchangeResult<Vec<Bar>>;
    async fn fetch_book_ticker(&self, symbol: &str) -> ExchangeResult<BookTicker>;
    async fn fetch_mark_price(&self, symbol: &str) -> ExchangeResult<Decimal>;
    async fn fetch_account_summary(&self, symbol: &str) -> ExchangeResult<AccountSummary>;
    async fn fetch_owned_open_orders(&self, symbol: &str) -> ExchangeResult<Vec<ExchangeOrder>>;
    async fn fetch_order_by_client_id(
        &self,
        symbol: &str,
        client_order_id: &str,
        order_id: Option<&str>,
    ) -> ExchangeResult<Option<ExchangeOrder>>;
    async fn fetch_user_trades(&self, symbol: &str, limit: usize)
        -> ExchangeResult<Vec<UserTrade>>;
    async fn submit_order(&self, approved: ApprovedOrder) -> ExchangeResult<OrderReceipt>;
    async fn cancel_owned_order(
        &self,
        symbol: &str,
        client_order_id: &str,
    ) -> ExchangeResult<OrderReceipt>;
}

/// Gate H Options quote snapshot for O1/O3 non-predictive surface sanity checks.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct OptionQuote {
    pub underlying: String,
    pub expiry_utc: String,
    pub strike: Decimal,
    pub kind: OptionKind,
    pub bid: Decimal,
    pub ask: Decimal,
}

impl OptionQuote {
    #[must_use]
    pub fn mid(&self) -> Decimal {
        (self.bid + self.ask) / Decimal::from(2)
    }
}

/// Deterministic O3 Surface Sanity report for a single expiry options chain.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct OptionsSurfaceReport {
    pub surface_sanity_ok: bool,
    pub checked_quotes: usize,
    pub violations: Vec<String>,
}

/// Validate an expiry options chain against O1/O3 pure-math no-arbitrage invariants:
/// price bounds, call strike monotonicity, and discrete butterfly convexity.
#[must_use]
pub fn validate_options_chain_o3(
    spot_0: Decimal,
    discount_factor: Decimal,
    tolerance: Decimal,
    quotes: &[OptionQuote],
) -> OptionsSurfaceReport {
    let mut violations = Vec::new();
    let mut calls: Vec<(Decimal, Decimal)> = Vec::new();

    for q in quotes {
        if q.bid < Decimal::ZERO || q.ask < q.bid {
            violations.push(format!(
                "invalid bid/ask quote at {:?} K={}: bid={} ask={}",
                q.kind, q.strike, q.bid, q.ask
            ));
            continue;
        }
        let mid = q.mid();
        match q.kind {
            OptionKind::Call => {
                if !check_call_bounds(mid, spot_0, q.strike, discount_factor, tolerance) {
                    violations.push(format!("call bound violation at K={}: mid={mid}", q.strike));
                }
                calls.push((q.strike, mid));
            }
            OptionKind::Put => {
                if !check_put_bounds(mid, spot_0, q.strike, discount_factor, tolerance) {
                    violations.push(format!("put bound violation at K={}: mid={mid}", q.strike));
                }
            }
        }
    }

    calls.sort_unstable_by_key(|(k, _)| *k);
    for pair in calls.windows(2) {
        let (k1, c1) = pair[0];
        let (k2, c2) = pair[1];
        if k1 < k2 && !check_strike_monotonicity(k1, c1, k2, c2, tolerance).unwrap_or(false) {
            violations.push(format!(
                "call monotonicity violation: C({k1})={c1} < C({k2})={c2}"
            ));
        }
    }
    for tri in calls.windows(3) {
        let (k1, c1) = tri[0];
        let (k2, c2) = tri[1];
        let (k3, c3) = tri[2];
        if k1 < k2
            && k2 < k3
            && !check_butterfly_convexity(k1, c1, k2, c2, k3, c3, tolerance).unwrap_or(false)
        {
            violations.push(format!(
                "butterfly convexity violation across strikes ({k1}, {k2}, {k3})"
            ));
        }
    }

    OptionsSurfaceReport {
        surface_sanity_ok: violations.is_empty() && !quotes.is_empty(),
        checked_quotes: quotes.len(),
        violations,
    }
}

/// Gate H Options venue trait (Phase 5 Deribit / Binance Options drop-in boundary).
#[async_trait]
pub trait OptionsVenue: Send + Sync {
    async fn fetch_options_chain(
        &self,
        underlying: &str,
        expiry_utc: &str,
    ) -> ExchangeResult<Vec<OptionQuote>>;
}
