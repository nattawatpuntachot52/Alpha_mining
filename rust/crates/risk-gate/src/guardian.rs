//! Pure deterministic Margin Guardian decision engine (1:1 parity with `margin_guardian.py`).

use rust_decimal::{Decimal, RoundingStrategy};
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct GuardianConfig {
    pub enabled: bool,
    pub dry_run: bool,
    pub asset: String,
    pub min_unimmr: Decimal,
    pub min_available_usd: Decimal,
    pub transfer_amount_usd: Decimal,
    pub option_reserve_usd: Decimal,
    pub max_daily_transfer_usd: Decimal,
    pub cooldown_sec: i64,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct GuardianInput {
    pub is_portfolio_margin: bool,
    pub uni_mmr: Decimal,
    pub available_balance_usd: Decimal,
    pub option_available_usd: Option<Decimal>,
    pub used_today_usd: Decimal,
    pub seconds_since_last_auto: Option<i64>,
    pub pending_spot_hop2_usd: Option<Decimal>,
    pub force_manual: bool,
    pub manual_amount_usd: Option<Decimal>,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub enum GuardianAction {
    Disabled,
    Healthy,
    Cooldown {
        remaining_sec: i64,
    },
    DailyCapReached {
        used_today_usd: Decimal,
    },
    OptionBalanceUnavailable,
    OptionLowBalance {
        option_available_usd: Decimal,
    },
    ResumeHop2FromSpot {
        amount_usd: Decimal,
    },
    Transfer {
        dry_run: bool,
        amount_usd: Decimal,
        route: String,
        reason: String,
    },
}

/// Evaluate margin health deterministically without performing network I/O.
#[must_use]
pub fn evaluate_margin_guardian(cfg: &GuardianConfig, input: &GuardianInput) -> GuardianAction {
    // 1. Always resume interrupted 2-hop Spot -> PM transfer first when live
    if !cfg.dry_run {
        if let Some(pending_amt) = input.pending_spot_hop2_usd {
            if pending_amt > Decimal::ZERO {
                return GuardianAction::ResumeHop2FromSpot {
                    amount_usd: pending_amt,
                };
            }
        }
    }

    // 2. Evaluate trigger conditions
    let reason = if input.force_manual {
        "MANUAL_TOPUP".to_string()
    } else {
        if !cfg.enabled {
            return GuardianAction::Disabled;
        }
        let mut reasons = Vec::new();
        if cfg.min_unimmr > Decimal::ZERO
            && input.uni_mmr > Decimal::ZERO
            && input.uni_mmr < cfg.min_unimmr
        {
            reasons.push(format!("uniMMR {} < {}", input.uni_mmr, cfg.min_unimmr));
        }
        if cfg.min_available_usd > Decimal::ZERO
            && input.available_balance_usd < cfg.min_available_usd
        {
            reasons.push(format!(
                "avail {} < {}",
                input.available_balance_usd, cfg.min_available_usd
            ));
        }
        if reasons.is_empty() {
            return GuardianAction::Healthy;
        }
        if let Some(elapsed) = input.seconds_since_last_auto {
            if elapsed < cfg.cooldown_sec {
                return GuardianAction::Cooldown {
                    remaining_sec: cfg.cooldown_sec - elapsed,
                };
            }
        }
        reasons.join(" & ")
    };

    // 3. Enforce persistent daily transfer cap
    let remaining_daily = (cfg.max_daily_transfer_usd - input.used_today_usd).max(Decimal::ZERO);
    if remaining_daily < Decimal::ONE {
        return GuardianAction::DailyCapReached {
            used_today_usd: input.used_today_usd,
        };
    }

    // 4. Enforce Option wallet reserve floor
    let Some(opt_avail) = input.option_available_usd else {
        return GuardianAction::OptionBalanceUnavailable;
    };
    let transferable_opt = (opt_avail - cfg.option_reserve_usd).max(Decimal::ZERO);
    let req_amt = input.manual_amount_usd.unwrap_or(cfg.transfer_amount_usd);
    let raw_amt = req_amt.min(remaining_daily).min(transferable_opt);
    let actual_amt = raw_amt.round_dp_with_strategy(2, RoundingStrategy::ToZero);
    if actual_amt < Decimal::ONE {
        return GuardianAction::OptionLowBalance {
            option_available_usd: opt_avail,
        };
    }

    let route = if input.is_portfolio_margin {
        "OPTION->MAIN->PORTFOLIO_MARGIN"
    } else {
        "OPTION->UMFUTURE"
    };

    GuardianAction::Transfer {
        dry_run: cfg.dry_run,
        amount_usd: actual_amt,
        route: route.to_string(),
        reason,
    }
}
