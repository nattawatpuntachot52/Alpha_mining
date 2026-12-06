use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use trading_core::SignalValue;

use crate::types::{
    CandidateOrder, KillSwitchState, MarketHealth, OrderInstrument, OrderSide, PortfolioState,
    RiskPolicy, RiskRejection,
};

/// Sealed proof token representing an order that passed ALL `RiskGate` invariants.
///
/// Fields are private by design so downstream execution adapters (`exchange-binance`,
/// `exchange-deribit`) can require `ApprovedOrder` in their type signatures, making it
/// a compile-time error to submit any unchecked order.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct ApprovedOrder {
    order: CandidateOrder,
    approved_at_ms: i64,
    policy_prefix: String,
}

impl ApprovedOrder {
    #[must_use]
    pub fn order(&self) -> &CandidateOrder {
        &self.order
    }

    #[must_use]
    pub const fn approved_at_ms(&self) -> i64 {
        self.approved_at_ms
    }

    #[must_use]
    pub fn policy_prefix(&self) -> &str {
        &self.policy_prefix
    }
}

/// Deterministic, fail-closed Risk & Invariant Kernel.
#[derive(Debug, Clone)]
pub struct RiskGate {
    policy: RiskPolicy,
}

impl RiskGate {
    pub fn new(policy: RiskPolicy) -> Result<Self, RiskRejection> {
        validate_policy(&policy)?;
        Ok(Self { policy })
    }

    #[must_use]
    pub fn policy(&self) -> &RiskPolicy {
        &self.policy
    }

    /// Evaluate a `CandidateOrder` against all compile-time and runtime hard invariants.
    pub fn evaluate_order(
        &self,
        order: CandidateOrder,
        portfolio: &PortfolioState,
        market: &MarketHealth,
    ) -> Result<ApprovedOrder, RiskRejection> {
        let p = &self.policy;

        // 1. Structural & MANAGED_ONLY clientOrderId prefix isolation
        if order.symbol != p.symbol {
            return Err(RiskRejection::SymbolMismatch {
                expected: p.symbol.clone(),
                actual: order.symbol,
            });
        }
        if order.client_order_id.trim().is_empty()
            || order.client_order_id.len() > 36
            || !order.client_order_id.starts_with(&p.client_prefix)
        {
            return Err(RiskRejection::PrefixMismatch {
                cid: order.client_order_id,
                prefix: p.client_prefix.clone(),
            });
        }
        if order.price <= Decimal::ZERO || order.qty <= Decimal::ZERO {
            return Err(RiskRejection::InvalidOrder(
                "price and qty must be strictly positive".into(),
            ));
        }
        if order.incremental_worst_case_loss_usd < Decimal::ZERO {
            return Err(RiskRejection::InvalidOrder(
                "incremental_worst_case_loss_usd must be non-negative".into(),
            ));
        }
        if order.qty > p.max_order_qty {
            return Err(RiskRejection::OrderQtyExceedsCap {
                qty: order.qty,
                max_order_qty: p.max_order_qty,
            });
        }

        // 2. Kill-Switch Enforcement (O11 / O14)
        let is_protective_long_opt = matches!(order.instrument, OrderInstrument::LongOption { .. })
            && order.side == OrderSide::Buy;
        match portfolio.kill_switch {
            KillSwitchState::HardKillAll => {
                if !order.reduce_only {
                    return Err(RiskRejection::HardKillActive);
                }
            }
            KillSwitchState::SoftKillCarry => {
                if !order.reduce_only && !is_protective_long_opt {
                    return Err(RiskRejection::SoftKillCarryActive);
                }
            }
            KillSwitchState::Normal => {}
        }

        // 3. Stale Feed Dead-Man's Switch & O10 Microstructure Spread Bound
        let age_ms = market.now_ms.saturating_sub(market.last_tick_ms);
        if market.last_tick_ms <= 0 || age_ms > p.max_feed_stale_ms {
            return Err(RiskRejection::StaleMarketFeed {
                age_ms,
                max_stale_ms: p.max_feed_stale_ms,
            });
        }
        if market.bid <= Decimal::ZERO || market.ask < market.bid {
            return Err(RiskRejection::ExecutionSpreadTooWide {
                bid: market.bid,
                ask: market.ask,
                spread_bps: Decimal::MAX,
                max_spread_bps: p.max_spread_bps,
            });
        }
        let mid = (market.bid + market.ask) / Decimal::from(2);
        let spread_bps = ((market.ask - market.bid) / mid) * Decimal::from(10_000);
        if !order.reduce_only && spread_bps > p.max_spread_bps {
            return Err(RiskRejection::ExecutionSpreadTooWide {
                bid: market.bid,
                ask: market.ask,
                spread_bps,
                max_spread_bps: p.max_spread_bps,
            });
        }

        // 4. Exchange percent-price collar (applies to both entries & TP orders)
        if market.lower_collar_price > Decimal::ZERO
            && market.upper_collar_price >= market.lower_collar_price
            && (order.price < market.lower_collar_price || order.price > market.upper_collar_price)
        {
            return Err(RiskRejection::OutsidePriceCollar {
                price: order.price,
                lower: market.lower_collar_price,
                upper: market.upper_collar_price,
            });
        }

        // Reduce-only risk-reducing exits (e.g., Plan Z1 TP sells) are permitted after structural + collar + feed checks.
        if order.reduce_only {
            return Ok(ApprovedOrder {
                order,
                approved_at_ms: market.now_ms,
                policy_prefix: p.client_prefix.clone(),
            });
        }

        // 5. O12 Worst-Case Portfolio Loss Bound (L_max)
        let projected_loss =
            portfolio.current_worst_case_loss_usd + order.incremental_worst_case_loss_usd;
        if projected_loss > p.max_portfolio_loss_usd {
            return Err(RiskRejection::WorstCaseLossExceeded {
                projected_loss_usd: projected_loss,
                max_loss_usd: p.max_portfolio_loss_usd,
            });
        }

        // 6. Margin Health Gate (Portfolio Margin uniMMR & Available USD)
        let unimmr_breach = p.min_unimmr > Decimal::ZERO
            && portfolio.uni_mmr > Decimal::ZERO
            && portfolio.uni_mmr < p.min_unimmr;
        let avail_breach = p.min_available_usd > Decimal::ZERO
            && portfolio.available_cash_usd < p.min_available_usd;
        if unimmr_breach || avail_breach {
            return Err(RiskRejection::MarginHealthBreach {
                uni_mmr: portfolio.uni_mmr,
                min_unimmr: p.min_unimmr,
                available_usd: portfolio.available_cash_usd,
                min_available_usd: p.min_available_usd,
            });
        }

        // 7. Instrument-Specific Hard Invariants
        match &order.instrument {
            OrderInstrument::FuturesLinear => {
                if order.side == OrderSide::Buy {
                    if p.require_armed_signal_for_buy && market.signal != SignalValue::Armed {
                        return Err(RiskRejection::SignalNotArmed(market.signal));
                    }
                    if order.price < p.zone_low || order.price > p.zone_high {
                        return Err(RiskRejection::OutsideZone {
                            price: order.price,
                            zone_low: p.zone_low,
                            zone_high: p.zone_high,
                        });
                    }
                    let projected_qty = portfolio.committed_futures_qty() + order.qty;
                    if projected_qty > p.max_open_qty {
                        return Err(RiskRejection::ExposureCapExceeded {
                            projected: projected_qty,
                            max_open_qty: p.max_open_qty,
                        });
                    }
                    // Owner Doctrine Layer 3: Long Put Mark-Up Coverage Rule
                    if p.enforce_long_put_markup {
                        if projected_qty > portfolio.long_put_coverage_qty {
                            return Err(RiskRejection::FuturesExceedsLongPutCoverage {
                                projected_futures: projected_qty,
                                long_put_coverage: portfolio.long_put_coverage_qty,
                            });
                        }
                        match portfolio.long_put_markup_strike {
                            Some(markup_k) if order.price <= markup_k => {}
                            other => {
                                return Err(RiskRejection::PriceAboveLongPutMarkUp {
                                    price: order.price,
                                    markup_strike: other,
                                });
                            }
                        }
                    }
                }
            }
            OrderInstrument::Spot => {
                if order.side == OrderSide::Buy
                    && (order.price < p.zone_low || order.price > p.zone_high)
                {
                    return Err(RiskRejection::OutsideZone {
                        price: order.price,
                        zone_low: p.zone_low,
                        zone_high: p.zone_high,
                    });
                }
            }
            OrderInstrument::LongOption { .. } => {
                if !market.surface_sanity_ok {
                    return Err(RiskRejection::SurfaceSanityFailed);
                }
            }
            OrderInstrument::ShortPut {
                strike,
                capped_wing_max_loss_usd,
            } => {
                if !market.surface_sanity_ok {
                    return Err(RiskRejection::SurfaceSanityFailed);
                }
                let cash_secured = portfolio.available_cash_usd >= (*strike * order.qty);
                let wing_capped = capped_wing_max_loss_usd
                    .is_some_and(|w| w > Decimal::ZERO && w <= p.max_carry_wing_loss_usd);
                if !cash_secured && !wing_capped {
                    return Err(RiskRejection::NakedShortForbidden);
                }
            }
            OrderInstrument::ShortCall {
                capped_wing_max_loss_usd,
                ..
            } => {
                if !market.surface_sanity_ok {
                    return Err(RiskRejection::SurfaceSanityFailed);
                }
                let covered = portfolio.held_spot_inventory_qty >= order.qty;
                let wing_capped = capped_wing_max_loss_usd
                    .is_some_and(|w| w > Decimal::ZERO && w <= p.max_carry_wing_loss_usd);
                if !covered && !wing_capped {
                    return Err(RiskRejection::NakedShortForbidden);
                }
            }
        }

        Ok(ApprovedOrder {
            order,
            approved_at_ms: market.now_ms,
            policy_prefix: p.client_prefix.clone(),
        })
    }
}

fn validate_policy(p: &RiskPolicy) -> Result<(), RiskRejection> {
    if p.symbol.trim().is_empty() || p.client_prefix.trim().is_empty() {
        return Err(RiskRejection::InvalidPolicy(
            "symbol and client_prefix must be non-empty".into(),
        ));
    }
    if p.zone_low <= Decimal::ZERO || p.zone_high <= p.zone_low {
        return Err(RiskRejection::InvalidPolicy(
            "zone requires 0 < zone_low < zone_high".into(),
        ));
    }
    if p.max_open_qty <= Decimal::ZERO
        || p.max_order_qty <= Decimal::ZERO
        || p.max_portfolio_loss_usd <= Decimal::ZERO
    {
        return Err(RiskRejection::InvalidPolicy(
            "qty and loss caps must be positive".into(),
        ));
    }
    if p.max_feed_stale_ms <= 0 || p.max_spread_bps <= Decimal::ZERO {
        return Err(RiskRejection::InvalidPolicy(
            "max_feed_stale_ms and max_spread_bps must be positive".into(),
        ));
    }
    Ok(())
}

/// Request to adjust Risk Parameter (RP) budget under Owner Doctrine Layer 2 (Scenario A vs B).
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct RpUpgradeRequest {
    pub current_rp_budget_usd: Decimal,
    pub requested_rp_budget_usd: Decimal,
    pub available_realized_profit_usd: Decimal,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct RpUpgradeApproval {
    pub new_rp_budget_usd: Decimal,
    pub profit_consumed_usd: Decimal,
    pub cash_surplus_created_usd: Decimal,
}

/// Enforce Owner Doctrine Layer 2:
/// - Scenario A (`requested <= current`): saves capital & adds cash surplus.
/// - Scenario B (`requested > current`): MUST be funded exclusively by realized profit, NEVER principal capital.
pub fn evaluate_rp_upgrade(req: &RpUpgradeRequest) -> Result<RpUpgradeApproval, RiskRejection> {
    if req.current_rp_budget_usd < Decimal::ZERO
        || req.requested_rp_budget_usd <= Decimal::ZERO
        || req.available_realized_profit_usd < Decimal::ZERO
    {
        return Err(RiskRejection::InvalidOrder(
            "RP budgets and profit reserve must be non-negative (requested > 0)".into(),
        ));
    }
    if req.requested_rp_budget_usd <= req.current_rp_budget_usd {
        return Ok(RpUpgradeApproval {
            new_rp_budget_usd: req.requested_rp_budget_usd,
            profit_consumed_usd: Decimal::ZERO,
            cash_surplus_created_usd: req.current_rp_budget_usd - req.requested_rp_budget_usd,
        });
    }
    let increase = req.requested_rp_budget_usd - req.current_rp_budget_usd;
    if increase > req.available_realized_profit_usd {
        return Err(RiskRejection::RpUpgradeUsesPrincipalCapital {
            increase_usd: increase,
            realized_profit_usd: req.available_realized_profit_usd,
        });
    }
    Ok(RpUpgradeApproval {
        new_rp_budget_usd: req.requested_rp_budget_usd,
        profit_consumed_usd: increase,
        cash_surplus_created_usd: Decimal::ZERO,
    })
}

/// O13/O14 Theta-Neutral Convex Stack pre-trade verification proposal.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ThetaStackProposal {
    pub core_theta_daily_usd: Decimal,
    pub carry_theta_daily_usd: Decimal,
    pub max_negative_theta_budget_daily_usd: Decimal,
    pub core_premium_usd: Decimal,
    pub segregated_cashflow_reserve_usd: Decimal,
    pub stack_worst_case_loss_usd: Decimal,
    pub max_portfolio_loss_usd: Decimal,
    pub has_naked_short_leg: bool,
}

/// Enforce O13/O14 non-negotiable Theta-Neutral Convex Stack invariants.
pub fn evaluate_theta_convex_stack(prop: &ThetaStackProposal) -> Result<(), RiskRejection> {
    if prop.has_naked_short_leg {
        return Err(RiskRejection::NakedShortForbidden);
    }
    if prop.stack_worst_case_loss_usd > prop.max_portfolio_loss_usd {
        return Err(RiskRejection::WorstCaseLossExceeded {
            projected_loss_usd: prop.stack_worst_case_loss_usd,
            max_loss_usd: prop.max_portfolio_loss_usd,
        });
    }
    let net_theta = prop.core_theta_daily_usd + prop.carry_theta_daily_usd;
    let funded_by_cashflow = prop.segregated_cashflow_reserve_usd >= prop.core_premium_usd;
    if !funded_by_cashflow && net_theta < -prop.max_negative_theta_budget_daily_usd {
        return Err(RiskRejection::ThetaBudgetBreached {
            net_theta_daily: net_theta,
            theta_budget_daily: prop.max_negative_theta_budget_daily_usd,
        });
    }
    Ok(())
}
