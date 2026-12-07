//! Standalone Rust Core Execution Runtime (`z1-engine`) for Plan Z1 & Gate H Options.
//!
//! Combines:
//! - Event-driven Tokio WebSocket market & fill engine (`exchange-binance`)
//! - Pure-math strategy core (`trading-core`)
//! - Fail-closed compile-time RiskGate Invariant Kernel (`risk-gate`)
//! - Crash-safe SQLite WAL + append-only audit store (`ledger-store`)
//! - Embedded War Room Web UI served directly via `axum` with zero Python runtime dependency.

#![forbid(unsafe_code)]

pub mod config;
pub mod engine;
pub mod options_gate;
pub mod server;

pub use config::{ExecutionMode, RuntimeConfig};
pub use engine::{EngineDecision, RuntimeTelemetry, Z1RuntimeEngine};
pub use options_gate::{evaluate_gate_h_options_cycle, GateHOptionsDecision, GateHOptionsInput};
pub use server::{build_router, AppState};
