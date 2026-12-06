//! Fail-closed, compile-time type-state Risk & Invariant Kernel (`risk-gate`).
//!
//! Enforces the Owner's 4-Layer Non-Predictive Cashflow-Convexity Doctrine and
//! O1–O15 Pure-Math Options Invariants BEFORE any order can reach an exchange venue:
//! - `MANAGED_ONLY` client-order prefix isolation (no bulk `cancelAll`).
//! - `RP Scenario B` profit-only budget upgrades (never touch principal capital).
//! - `No Naked Short Options Ever` (100% Cash-Secured Put, 100% Covered Call, or capped wings).
//! - `Long Put Mark-Up Rule`: `long_futures_qty <= long_put_coverage_qty` & `price <= markup_strike`.
//! - `O10`/`O11`/`O12` execution spread bounds, stale-feed dead-man's switch, `L_max`,
//!   and `SoftKillCarry` vs `HardKillAll` actions.
//! - Pure deterministic `MarginGuardian` top-up evaluator.

#![forbid(unsafe_code)]

pub mod guardian;
pub mod kernel;
pub mod types;

pub use guardian::{evaluate_margin_guardian, GuardianAction, GuardianConfig, GuardianInput};
pub use kernel::{
    evaluate_rp_upgrade, evaluate_theta_convex_stack, ApprovedOrder, RiskGate, RpUpgradeApproval,
    RpUpgradeRequest, ThetaStackProposal,
};
pub use types::{
    CandidateOrder, KillSwitchState, MarketHealth, OrderInstrument, OrderSide, PortfolioState,
    RiskPolicy, RiskRejection, TimeInForce,
};
