//! Gate H Options & O13/O14 Theta-Neutral Convex Stack Coordinator.
//!
//! Combines O3 pure-math surface sanity (`exchange-binance::validate_options_chain_o3`),
//! O1 Put-Call Parity synthetic routing (`trading-core::options`), and O13/O14 Theta Stack
//! validation (`risk-gate::evaluate_theta_convex_stack`) into one auditable pre-trade gate.

use exchange_binance::{validate_options_chain_o3, OptionQuote, OptionsSurfaceReport};
use risk_gate::{evaluate_theta_convex_stack, KillSwitchState, RiskRejection, ThetaStackProposal};
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use trading_core::{recommend_synthetic_long_call, recommend_synthetic_long_put, SyntheticChoice};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct GateHOptionsInput {
    pub spot_0: Decimal,
    pub strike_ref: Decimal,
    pub ref_call_mid: Decimal,
    pub ref_put_mid: Decimal,
    pub discount_factor: Decimal,
    pub friction_cost_usd: Decimal,
    pub surface_tolerance: Decimal,
    pub chain_quotes: Vec<OptionQuote>,
    pub stack_proposal: ThetaStackProposal,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct GateHOptionsDecision {
    pub approved: bool,
    pub recommended_kill_switch: KillSwitchState,
    pub surface_report: OptionsSurfaceReport,
    pub synthetic_long_call_choice: SyntheticChoice,
    pub synthetic_long_put_choice: SyntheticChoice,
    pub rejection: Option<RiskRejection>,
}

/// Evaluate an entire Gate H options cycle deterministically.
///
/// Per O14 §6: if O3 surface sanity breaks, engages `SoftKillCarry` (disables carry
/// without destroying protective convex core wings).
#[must_use]
pub fn evaluate_gate_h_options_cycle(input: &GateHOptionsInput) -> GateHOptionsDecision {
    let surface_report = validate_options_chain_o3(
        input.spot_0,
        input.discount_factor,
        input.surface_tolerance,
        &input.chain_quotes,
    );
    let synthetic_long_call_choice = recommend_synthetic_long_call(
        input.ref_call_mid,
        input.ref_put_mid,
        input.spot_0,
        input.strike_ref,
        input.discount_factor,
        input.friction_cost_usd,
    );
    let synthetic_long_put_choice = recommend_synthetic_long_put(
        input.ref_call_mid,
        input.ref_put_mid,
        input.spot_0,
        input.strike_ref,
        input.discount_factor,
        input.friction_cost_usd,
    );

    if !surface_report.surface_sanity_ok {
        return GateHOptionsDecision {
            approved: false,
            recommended_kill_switch: KillSwitchState::SoftKillCarry,
            surface_report,
            synthetic_long_call_choice,
            synthetic_long_put_choice,
            rejection: Some(RiskRejection::SurfaceSanityFailed),
        };
    }

    match evaluate_theta_convex_stack(&input.stack_proposal) {
        Ok(()) => GateHOptionsDecision {
            approved: true,
            recommended_kill_switch: KillSwitchState::Normal,
            surface_report,
            synthetic_long_call_choice,
            synthetic_long_put_choice,
            rejection: None,
        },
        Err(rej) => {
            let ks = match rej {
                RiskRejection::WorstCaseLossExceeded { .. }
                | RiskRejection::NakedShortForbidden => KillSwitchState::HardKillAll,
                _ => KillSwitchState::SoftKillCarry,
            };
            GateHOptionsDecision {
                approved: false,
                recommended_kill_switch: ks,
                surface_report,
                synthetic_long_call_choice,
                synthetic_long_put_choice,
                rejection: Some(rej),
            }
        }
    }
}
