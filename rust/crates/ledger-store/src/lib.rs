//! Crash-safe SQLite WAL Ledger & Append-Only Audit Store (`ledger-store`).
//!
//! 100% schema backward-compatible with the live Python Plan Z1 SQLite ledger
//! (`data/live_z1/state.db`), adding an immutable `audit_events` table for
//! deterministic RiskGate & Shadow/Canary execution traceability.

#![forbid(unsafe_code)]

pub mod error;
pub mod models;
pub mod store;

pub use error::{LedgerError, LedgerResult};
pub use models::{
    AuditEvent, CapitalAdjustment, CapitalEventRow, EventRow, LedgerSummary, LotRecord, LotStatus,
    SeenTradeInput,
};
pub use store::LedgerStore;
