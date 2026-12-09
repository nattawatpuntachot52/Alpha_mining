//! Standalone Rust Core Execution Runtime (`z1-engine`) for Plan Z1 & Gate H Options.
//!
//! Combines:
//! - Event-driven Tokio WebSocket market & fill engine (`exchange-binance`)
//! - Pure-math strategy core (`trading-core`)
//! - Fail-closed compile-time RiskGate Invariant Kernel (`risk-gate`)
//! - Crash-safe SQLite WAL + append-only audit store (`ledger-store`)
//! - Embedded War Room Web UI served directly via `axum` with zero Python runtime dependency.

#![forbid(unsafe_code)]

pub mod bootstrap;
pub mod config;
pub mod dispatcher;
pub mod doc_rag;
pub mod engine;
pub mod katherine_chat;
pub mod options_gate;
pub mod ovca_brain;
pub mod server;

pub use bootstrap::{start_runtime_server, RunningServer, RuntimeLaunchConfig};
pub use config::{ExecutionMode, RuntimeConfig};
pub use dispatcher::{
    cancel_all_owned_with_venue, execute_live_buy_tick, handle_live_user_ws_event,
    reconcile_with_venue, sync_holding_tps_with_venue, ReconcileReport,
};
pub use engine::{EngineDecision, LiveBuyAction, RuntimeTelemetry, Z1RuntimeEngine};
pub use options_gate::{evaluate_gate_h_options_cycle, GateHOptionsDecision, GateHOptionsInput};
pub use server::{build_router, AppState};
