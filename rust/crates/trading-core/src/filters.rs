use rust_decimal::{Decimal, RoundingStrategy};
use serde::{Deserialize, Serialize};

use crate::error::{CoreError, CoreResult};

/// Floor `value` to an exact multiple of `step` (1:1 parity with Python `ROUND_FLOOR`).
pub fn round_down(value: Decimal, step: Decimal) -> CoreResult<Decimal> {
    if step <= Decimal::ZERO {
        return Err(CoreError::InvalidParameter(format!(
            "step must be positive, got {step}"
        )));
    }
    let units = (value / step).round_dp_with_strategy(0, RoundingStrategy::ToNegativeInfinity);
    Ok(units * step)
}

/// Ceil `value` to an exact multiple of `step` (1:1 parity with Python `ROUND_CEILING`).
pub fn round_up(value: Decimal, step: Decimal) -> CoreResult<Decimal> {
    if step <= Decimal::ZERO {
        return Err(CoreError::InvalidParameter(format!(
            "step must be positive, got {step}"
        )));
    }
    let units = (value / step).round_dp_with_strategy(0, RoundingStrategy::ToPositiveInfinity);
    Ok(units * step)
}

/// Truncate `value` toward zero to a multiple of `step` (1:1 parity with Python `ROUND_DOWN`).
pub fn round_trunc(value: Decimal, step: Decimal) -> CoreResult<Decimal> {
    if step <= Decimal::ZERO {
        return Err(CoreError::InvalidParameter(format!(
            "step must be positive, got {step}"
        )));
    }
    let units = (value / step).round_dp_with_strategy(0, RoundingStrategy::ToZero);
    Ok(units * step)
}

/// Exchange symbol filter metadata using exact fixed-point `Decimal` arithmetic.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct SymbolFilters {
    pub symbol: String,
    pub tick_size: Decimal,
    pub step_size: Decimal,
    pub min_qty: Decimal,
    pub min_notional: Decimal,
    pub pct_up: Decimal,
    pub pct_down: Decimal,
    pub quote_asset: String,
}

impl SymbolFilters {
    pub fn validate(&self) -> CoreResult<()> {
        if self.symbol.trim().is_empty() {
            return Err(CoreError::InvalidParameter(
                "symbol must be non-empty".into(),
            ));
        }
        if self.tick_size <= Decimal::ZERO || self.step_size <= Decimal::ZERO {
            return Err(CoreError::InvalidParameter(
                "tick_size and step_size must be positive".into(),
            ));
        }
        if self.min_qty <= Decimal::ZERO || self.min_notional < Decimal::ZERO {
            return Err(CoreError::InvalidParameter(
                "min_qty must be positive and min_notional non-negative".into(),
            ));
        }
        if self.pct_down <= Decimal::ZERO || self.pct_up <= self.pct_down {
            return Err(CoreError::InvalidParameter(
                "percent price filter requires 0 < pct_down < pct_up".into(),
            ));
        }
        Ok(())
    }

    pub fn round_price_down(&self, price: Decimal) -> CoreResult<Decimal> {
        round_down(price, self.tick_size)
    }

    pub fn round_price_up(&self, price: Decimal) -> CoreResult<Decimal> {
        round_up(price, self.tick_size)
    }

    pub fn round_qty_down(&self, qty: Decimal) -> CoreResult<Decimal> {
        round_trunc(qty, self.step_size)
    }

    pub fn round_qty_up(&self, qty: Decimal) -> CoreResult<Decimal> {
        round_up(qty, self.step_size)
    }

    /// Safe Binance percent-price collar around `mark_price` matching `engine.py::_percent_price_bounds`.
    pub fn percent_price_bounds(&self, mark_price: Decimal) -> CoreResult<(Decimal, Decimal)> {
        if mark_price <= Decimal::ZERO {
            return Err(CoreError::InvalidParameter(
                "mark_price must be positive".into(),
            ));
        }
        let safety_low = Decimal::new(1005, 3); // 1.005
        let safety_high = Decimal::new(995, 3); // 0.995
        let low = self.round_price_up(mark_price * self.pct_down * safety_low)?;
        let high = self.round_price_down(mark_price * self.pct_up * safety_high)?;
        Ok((low, high))
    }
}

/// Compute step-aligned order quantity matching `exchange_client.py::compute_safe_order_qty`.
pub fn compute_safe_order_qty(
    price: Decimal,
    filters: &SymbolFilters,
    base_qty: Decimal,
    min_notional_usdc: Decimal,
    auto_min_notional: bool,
) -> CoreResult<Decimal> {
    filters.validate()?;
    if price <= Decimal::ZERO {
        return Err(CoreError::InvalidParameter(format!(
            "price must be positive, got {price}"
        )));
    }
    let raw = if auto_min_notional {
        (min_notional_usdc / price).max(filters.min_qty)
    } else {
        base_qty.max(filters.min_qty)
    };
    let qty = filters.round_qty_up(raw)?;
    Ok(qty.max(filters.min_qty))
}
