//! Async Binance Futures / Portfolio Margin Venue Adapter & Real-Time WebSocket Streams.
//!
//! Safety guarantees:
//! - RAM-only credentials zeroized on drop (`ZeroizedCredentials`) with redacted `Debug`.
//! - Order placement accepts ONLY `risk_gate::ApprovedOrder` (compile-time unbypassable).
//! - Single-order cancellation enforces `MANAGED_ONLY` prefix ownership; bulk `cancelAll` is absent.
//! - Exposes venue-agnostic `ExchangeVenue` and Gate H `OptionsVenue` traits for Phase 5 Deribit expansion.

#![forbid(unsafe_code)]

pub mod client;
pub mod error;
pub mod signing;
pub mod venue;
pub mod ws;

pub use client::{AccountType, BinanceClient, BinanceEndpoints};
pub use error::{ExchangeError, ExchangeResult};
pub use signing::{sign_query, ZeroizedCredentials};
pub use venue::{
    validate_options_chain_o3, AccountSummary, BookTicker, ExchangeOrder, ExchangeVenue,
    OptionQuote, OptionsSurfaceReport, OptionsVenue, OrderBookLevel, OrderBookSnapshot,
    OrderReceipt, UserTrade,
};
pub use ws::{
    parse_market_ws_frame, parse_user_ws_frame, spawn_public_market_stream, spawn_user_data_stream,
    MarketWsEvent, OrderTradeUpdate, UserWsEvent,
};
