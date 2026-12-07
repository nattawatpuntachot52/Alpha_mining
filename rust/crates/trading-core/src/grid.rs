use rust_decimal::Decimal;

use crate::error::{CoreError, CoreResult};
use crate::filters::{round_down, SymbolFilters};

/// Exact LGB154 / Plan Z1 proximity guard preventing overlapping grid orders:
/// `lower <= 0 || |a - b| < lower * spacing_pct / 100 - tick * 0.01`.
#[must_use]
pub fn within_spacing(a: Decimal, b: Decimal, spacing_pct: Decimal, tick: Decimal) -> bool {
    let lower = a.min(b);
    if lower <= Decimal::ZERO {
        return true;
    }
    let hundred = Decimal::from(100);
    let tick_eps = Decimal::new(1, 2); // 0.01
    let threshold = (lower * spacing_pct / hundred) - (tick * tick_eps);
    (a - b).abs() < threshold
}

/// Generate descending geometric grid levels rounded down to tick, inclusive of `low`.
pub fn build_grid_levels(
    high: Decimal,
    low: Decimal,
    spacing_pct: Decimal,
    tick: Decimal,
    limit: usize,
) -> CoreResult<Vec<(usize, Decimal)>> {
    let hundred = Decimal::from(100);
    if low <= Decimal::ZERO || high <= low || spacing_pct <= Decimal::ZERO || spacing_pct >= hundred
    {
        return Err(CoreError::InvalidParameter(format!(
            "invalid grid parameters: high={high}, low={low}, spacing_pct={spacing_pct}"
        )));
    }
    let ratio = Decimal::ONE - (spacing_pct / hundred);
    let mut levels = Vec::new();
    let mut price = high;
    for idx in 0..limit {
        if price < low {
            return Ok(levels);
        }
        levels.push((idx, round_down(price, tick)?));
        price *= ratio;
    }
    Err(CoreError::InvalidParameter(format!(
        "grid exceeds limit={limit} levels"
    )))
}

/// Partial-fill recovery quantity; never subtracts sells and guards against overbuy.
pub fn missing_qty(
    target_qty: Decimal,
    cumulative_buy_qty: Decimal,
    active_buy_qty: Decimal,
    step: Decimal,
) -> CoreResult<Decimal> {
    let raw = (target_qty - cumulative_buy_qty - active_buy_qty).max(Decimal::ZERO);
    round_down(raw, step)
}

/// Compute highest Maker BUY price `<= top-of-book` that clears `spacing_pct` of all held lots.
///
/// Exact 1:1 parity with `engine.py::_resolve_target_buy_price`.
pub fn resolve_target_buy_price(
    filters: &SymbolFilters,
    bid: Decimal,
    ask: Decimal,
    spacing_pct: Decimal,
    held_entries: &[Decimal],
) -> CoreResult<Decimal> {
    filters.validate()?;
    let raw_maker_bid = bid.min(ask - filters.tick_size);
    let mut candidate = filters.round_price_down(raw_maker_bid)?;
    if candidate <= Decimal::ZERO {
        return Ok(candidate);
    }

    let mut entries: Vec<Decimal> = held_entries
        .iter()
        .copied()
        .filter(|p| *p > Decimal::ZERO)
        .collect();
    entries.sort_unstable_by(|a, b| b.cmp(a));

    let spacing_ratio = Decimal::ONE + (spacing_pct / Decimal::from(100));
    for entry_p in entries {
        if within_spacing(candidate, entry_p, spacing_pct, filters.tick_size) {
            let mut step_down = filters.round_price_down(entry_p / spacing_ratio)?;
            while step_down > Decimal::ZERO
                && within_spacing(step_down, entry_p, spacing_pct, filters.tick_size)
            {
                step_down -= filters.tick_size;
            }
            if step_down < candidate {
                candidate = step_down;
            }
        }
    }
    Ok(candidate)
}
