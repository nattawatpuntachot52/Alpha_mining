//! O1 Pure-Math Options Foundations (Non-Predictive, Distribution-Free).
//!
//! Encodes exact contract payoffs, no-arbitrage price bounds, Put-Call Parity
//! (`C_0(K) - P_0(K) = S_0 - K*D`), synthetic construction choice, and O1/O3
//! cross-strike monotonicity & butterfly convexity sanity checks.

use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};

use crate::error::{CoreError, CoreResult};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "UPPERCASE")]
pub enum OptionKind {
    Call,
    Put,
}

/// Four canonical contract components: underlying, expiry, strike, CALL/PUT.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct OptionContract {
    pub underlying: String,
    pub expiry_utc: String,
    pub strike: Decimal,
    pub kind: OptionKind,
}

/// European Call payoff at expiry: `(S_T - K)^+`.
#[must_use]
pub fn call_payoff(spot_t: Decimal, strike: Decimal) -> Decimal {
    (spot_t - strike).max(Decimal::ZERO)
}

/// European Put payoff at expiry: `(K - S_T)^+`.
#[must_use]
pub fn put_payoff(spot_t: Decimal, strike: Decimal) -> Decimal {
    (strike - spot_t).max(Decimal::ZERO)
}

/// Linear Forward / Futures payoff at expiry: `S_T - K`.
#[must_use]
pub fn forward_payoff(spot_t: Decimal, strike: Decimal) -> Decimal {
    spot_t - strike
}

/// O1 §3.1 distribution-free European Call bounds: `max(0, S_0 - K*D) <= C_0 <= S_0`.
#[must_use]
pub fn check_call_bounds(
    call_price: Decimal,
    spot_0: Decimal,
    strike: Decimal,
    discount_factor: Decimal,
    tolerance: Decimal,
) -> bool {
    let lower = (spot_0 - strike * discount_factor).max(Decimal::ZERO) - tolerance;
    let upper = spot_0 + tolerance;
    call_price >= lower && call_price <= upper
}

/// O1 §3.2 distribution-free European Put bounds: `max(0, K*D - S_0) <= P_0 <= K*D`.
#[must_use]
pub fn check_put_bounds(
    put_price: Decimal,
    spot_0: Decimal,
    strike: Decimal,
    discount_factor: Decimal,
    tolerance: Decimal,
) -> bool {
    let kd = strike * discount_factor;
    let lower = (kd - spot_0).max(Decimal::ZERO) - tolerance;
    let upper = kd + tolerance;
    put_price >= lower && put_price <= upper
}

/// O1 §4 Put-Call Parity deviation: `Delta_PC = (C_0 - P_0) - (S_0 - K*D)`.
///
/// Positive `Delta_PC` implies Call is rich relative to Put (synthetic Long Call via
/// `Long Futures + Long Put` is cheaper); negative implies Put is rich relative to Call
/// (synthetic Long Put via `Short Futures + Long Call` is cheaper).
#[must_use]
pub fn put_call_parity_deviation(
    call_price: Decimal,
    put_price: Decimal,
    spot_0: Decimal,
    strike: Decimal,
    discount_factor: Decimal,
) -> Decimal {
    (call_price - put_price) - (spot_0 - strike * discount_factor)
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
pub enum SyntheticChoice {
    DirectOption,
    SyntheticLongCallViaFuturesAndPut,
    SyntheticLongPutViaShortFuturesAndCall,
}

/// Choose between Direct Long Call and Synthetic Long Call (`Long Futures + Long Put`)
/// after factoring explicit friction (`fees + bid/ask + funding`).
#[must_use]
pub fn recommend_synthetic_long_call(
    call_price: Decimal,
    put_price: Decimal,
    spot_0: Decimal,
    strike: Decimal,
    discount_factor: Decimal,
    friction_cost: Decimal,
) -> SyntheticChoice {
    let dev = put_call_parity_deviation(call_price, put_price, spot_0, strike, discount_factor);
    if dev > friction_cost {
        SyntheticChoice::SyntheticLongCallViaFuturesAndPut
    } else {
        SyntheticChoice::DirectOption
    }
}

/// Choose between Direct Long Put and Synthetic Long Put (`Short Futures + Long Call`)
/// after factoring explicit friction (`fees + bid/ask + funding`).
#[must_use]
pub fn recommend_synthetic_long_put(
    call_price: Decimal,
    put_price: Decimal,
    spot_0: Decimal,
    strike: Decimal,
    discount_factor: Decimal,
    friction_cost: Decimal,
) -> SyntheticChoice {
    let dev = put_call_parity_deviation(call_price, put_price, spot_0, strike, discount_factor);
    if -dev > friction_cost {
        SyntheticChoice::SyntheticLongPutViaShortFuturesAndCall
    } else {
        SyntheticChoice::DirectOption
    }
}

/// O1 §5.1 Strike monotonicity for calls at fixed maturity: `K_1 < K_2 => C(K_1) >= C(K_2) - tol`.
pub fn check_strike_monotonicity(
    k1: Decimal,
    c1: Decimal,
    k2: Decimal,
    c2: Decimal,
    tolerance: Decimal,
) -> CoreResult<bool> {
    if k1 >= k2 {
        return Err(CoreError::InvalidParameter(
            "strike monotonicity requires k1 < k2".into(),
        ));
    }
    Ok(c1 + tolerance >= c2)
}

/// O1 §5.2 Discrete butterfly convexity across `K_1 < K_2 < K_3`:
/// for convex decreasing `C(K)`, the weighted butterfly spread
/// `w_1 C(K_1) + w_3 C(K_3) - C(K_2) >= -tolerance` where
/// `w_1 = (K_3 - K_2) / (K_3 - K_1)` and `w_3 = (K_2 - K_1) / (K_3 - K_1)`.
pub fn check_butterfly_convexity(
    k1: Decimal,
    c1: Decimal,
    k2: Decimal,
    c2: Decimal,
    k3: Decimal,
    c3: Decimal,
    tolerance: Decimal,
) -> CoreResult<bool> {
    if !(k1 < k2 && k2 < k3) {
        return Err(CoreError::InvalidParameter(
            "butterfly convexity requires k1 < k2 < k3".into(),
        ));
    }
    let w1 = (k3 - k2) / (k3 - k1);
    let w3 = (k2 - k1) / (k3 - k1);
    let butterfly_value = w1 * c1 + w3 * c3 - c2;
    Ok(butterfly_value >= -tolerance)
}
