use std::str::FromStr;

use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};

use crate::error::{CoreError, CoreResult};
use crate::filters::SymbolFilters;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum TpMode {
    NetDyn,
    Fixed,
}

/// Take-profit policy matching `lgb154.py::DynamicTpPolicy`.
#[derive(Debug, Clone, PartialEq)]
pub struct DynamicTpPolicy {
    pub name: String,
    pub use_net_protection: bool,
    pub beta_to_spacing: f64,
    pub min_net_pct: f64,
    pub max_net_pct: f64,
    pub inv_relief_factor: f64,
    pub exit_fee_buffer_pct: Decimal,
    pub decay_halflife_hours: f64,
    pub decay_floor_pct: f64,
}

impl Default for DynamicTpPolicy {
    fn default() -> Self {
        Self {
            name: "net_dyn".into(),
            use_net_protection: true,
            beta_to_spacing: 0.85,
            min_net_pct: 0.20,
            max_net_pct: 1.20,
            inv_relief_factor: 0.35,
            exit_fee_buffer_pct: Decimal::new(5, 2), // 0.05%
            decay_halflife_hours: 0.0,
            decay_floor_pct: 0.20,
        }
    }
}

impl DynamicTpPolicy {
    #[must_use]
    pub fn target_net_pct(
        &self,
        entry_spacing_pct: f64,
        inventory_ratio: f64,
        hold_hours: f64,
    ) -> f64 {
        let rho = inventory_ratio.clamp(0.0, 1.0);
        let relief = (1.0 - self.inv_relief_factor * rho).max(0.35);
        let raw = self.beta_to_spacing * entry_spacing_pct * relief;
        let base_pct = raw.clamp(self.min_net_pct, self.max_net_pct);
        if self.decay_halflife_hours > 0.0 && hold_hours > 0.0 {
            let floor_pct = base_pct.min(self.decay_floor_pct).max(0.10);
            let decay = (-std::f64::consts::LN_2 * hold_hours / self.decay_halflife_hours).exp();
            return (floor_pct + (base_pct - floor_pct) * decay).max(floor_pct);
        }
        base_pct
    }
}

/// Parse TP policy specification (`net_dyn`, `net_dyn_<beta>_<min>_<max>_<relief>`, `net_fixed_<pct>`).
pub fn create_tp_policy(spec: &str) -> CoreResult<DynamicTpPolicy> {
    let key = spec.trim().to_ascii_lowercase();
    if key == "net_dyn" {
        return Ok(DynamicTpPolicy::default());
    }
    if matches!(key.as_str(), "legacy" | "legacy_ppc" | "ppc") {
        return Ok(DynamicTpPolicy {
            name: "legacy_ppc".into(),
            use_net_protection: false,
            ..DynamicTpPolicy::default()
        });
    }
    let parts: Vec<&str> = key.split('_').collect();
    if parts.len() == 6 && parts[0] == "net" && parts[1] == "dyn" {
        let beta: f64 = parts[2]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        let lo: f64 = parts[3]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        let hi: f64 = parts[4]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        let rel: f64 = parts[5]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        if beta <= 0.0
            || !(0.02..=10.0).contains(&lo)
            || !(lo..=10.0).contains(&hi)
            || !(0.0..1.0).contains(&rel)
        {
            return Err(CoreError::InvalidParameter(format!(
                "invalid net_dyn TP spec {spec:?}"
            )));
        }
        return Ok(DynamicTpPolicy {
            name: key,
            use_net_protection: true,
            beta_to_spacing: beta,
            min_net_pct: lo,
            max_net_pct: hi,
            inv_relief_factor: rel,
            ..DynamicTpPolicy::default()
        });
    }
    if parts.len() == 3 && parts[0] == "net" && parts[1] == "fixed" {
        let pct: f64 = parts[2]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        if !(0.02..=10.0).contains(&pct) {
            return Err(CoreError::InvalidParameter(format!(
                "invalid net_fixed TP spec {spec:?}"
            )));
        }
        return Ok(DynamicTpPolicy {
            name: key,
            use_net_protection: true,
            beta_to_spacing: 1.0,
            min_net_pct: pct,
            max_net_pct: pct,
            inv_relief_factor: 0.0,
            ..DynamicTpPolicy::default()
        });
    }
    Err(CoreError::UnknownSpec(spec.to_string()))
}

/// Exact 1:1 TP sell price calculation matching `engine.py::_sync_holding_tps`.
#[allow(clippy::too_many_arguments)]
pub fn compute_tp_price(
    filters: &SymbolFilters,
    tp_mode: TpMode,
    policy: &DynamicTpPolicy,
    avg_entry: Decimal,
    qty: Decimal,
    filled_buy_qty: Decimal,
    raw_buy_fee: Decimal,
    eff_tp_pct: f64,
    tp_net_pct: Decimal,
    tp_fee_buffer_pct: Decimal,
    bid: Decimal,
) -> CoreResult<Decimal> {
    filters.validate()?;
    if avg_entry <= Decimal::ZERO || qty <= Decimal::ZERO {
        return Err(CoreError::InvalidParameter(
            "avg_entry and qty must be positive".into(),
        ));
    }
    let min_maker_sell = filters.round_price_down(bid)? + filters.tick_size;
    let hundred = Decimal::from(100);

    match tp_mode {
        TpMode::NetDyn => {
            let net_pct_str = format!("{eff_tp_pct:.5}");
            let net_pct_d = Decimal::from_str(&net_pct_str)
                .map_err(|e| CoreError::NumericInvariant(format!("invalid eff_tp_pct: {e}")))?;
            let cost_basis = avg_entry * qty;
            let eps = Decimal::new(1, 12);
            let buy_fee = if filled_buy_qty > eps {
                raw_buy_fee.max(Decimal::ZERO) * (qty / filled_buy_qty)
            } else {
                Decimal::ZERO
            };
            let exit_buf = policy.exit_fee_buffer_pct.max(tp_fee_buffer_pct);
            let profit = cost_basis * net_pct_d / hundred;
            let denom = qty * (Decimal::ONE - exit_buf / hundred);
            if denom <= Decimal::ZERO {
                return Err(CoreError::NumericInvariant(
                    "TP denominator must be positive".into(),
                ));
            }
            let target_tp = filters.round_price_up((cost_basis + profit + buy_fee) / denom)?;
            Ok(target_tp.max(min_maker_sell))
        }
        TpMode::Fixed => {
            let markup = Decimal::ONE + (tp_net_pct + tp_fee_buffer_pct) / hundred;
            let target_tp = filters.round_price_up(avg_entry * markup)?;
            Ok(target_tp.max(min_maker_sell))
        }
    }
}
