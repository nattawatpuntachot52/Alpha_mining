use std::str::FromStr;

use proptest::prelude::*;
use risk_gate::{
    evaluate_margin_guardian, evaluate_rp_upgrade, evaluate_theta_convex_stack, CandidateOrder,
    GuardianAction, GuardianConfig, GuardianInput, KillSwitchState, MarketHealth, OrderInstrument,
    OrderSide, PortfolioState, RiskGate, RiskPolicy, RiskRejection, RpUpgradeRequest,
    ThetaStackProposal, TimeInForce,
};
use rust_decimal::Decimal;
use trading_core::SignalValue;

fn dec(s: &str) -> Decimal {
    Decimal::from_str(s).expect("valid decimal")
}

fn base_policy() -> RiskPolicy {
    RiskPolicy {
        symbol: "ETHUSDC".into(),
        client_prefix: "Z1B218".into(),
        zone_low: dec("1000"),
        zone_high: dec("2000"),
        max_open_qty: dec("1.00"),
        max_order_qty: dec("0.20"),
        max_portfolio_loss_usd: dec("400"),
        max_carry_wing_loss_usd: dec("100"),
        min_unimmr: dec("2.50"),
        min_available_usd: dec("100"),
        max_feed_stale_ms: 5_000,
        max_spread_bps: dec("25"),
        enforce_long_put_markup: false,
        require_armed_signal_for_buy: true,
    }
}

fn healthy_market() -> MarketHealth {
    MarketHealth {
        now_ms: 1_796_200_500_000,
        last_tick_ms: 1_796_200_499_500,
        bid: dec("1430.98"),
        ask: dec("1430.99"),
        mark_price: dec("1431.10"),
        lower_collar_price: dec("1366.35"),
        upper_collar_price: dec("1495.14"),
        signal: SignalValue::Armed,
        surface_sanity_ok: true,
    }
}

fn healthy_portfolio() -> PortfolioState {
    PortfolioState {
        bot_open_qty: dec("0.191"),
        bot_pending_buy_qty: dec("0"),
        held_spot_inventory_qty: dec("0.435"),
        available_cash_usd: dec("847.42"),
        segregated_profit_reserve_usd: dec("103.45"),
        uni_mmr: dec("8.50"),
        current_worst_case_loss_usd: dec("50"),
        long_put_coverage_qty: dec("0.50"),
        long_put_markup_strike: Some(dec("1500")),
        kill_switch: KillSwitchState::Normal,
    }
}

fn sample_z1_buy() -> CandidateOrder {
    CandidateOrder {
        client_order_id: "Z1B218_B206_E1430p98_001_BUY".into(),
        symbol: "ETHUSDC".into(),
        instrument: OrderInstrument::FuturesLinear,
        side: OrderSide::Buy,
        price: dec("1430.98"),
        qty: dec("0.032"),
        time_in_force: TimeInForce::Gtx,
        reduce_only: false,
        incremental_worst_case_loss_usd: dec("20"),
    }
}

#[test]
fn approves_valid_z1_buy_and_blocks_managed_only_or_signal_violations() {
    let gate = RiskGate::new(base_policy()).expect("valid policy");
    let approved = gate
        .evaluate_order(sample_z1_buy(), &healthy_portfolio(), &healthy_market())
        .expect("healthy buy must pass");
    assert_eq!(approved.policy_prefix(), "Z1B218");
    assert_eq!(approved.order().qty, dec("0.032"));

    // MANAGED_ONLY prefix mismatch rejected
    let mut bad_prefix = sample_z1_buy();
    bad_prefix.client_order_id = "MANUAL_001".into();
    assert!(matches!(
        gate.evaluate_order(bad_prefix, &healthy_portfolio(), &healthy_market()),
        Err(RiskRejection::PrefixMismatch { .. })
    ));

    // Signal PAUSED blocks new Buy entry
    let mut paused_mkt = healthy_market();
    paused_mkt.signal = SignalValue::Paused;
    assert_eq!(
        gate.evaluate_order(sample_z1_buy(), &healthy_portfolio(), &paused_mkt),
        Err(RiskRejection::SignalNotArmed(SignalValue::Paused))
    );

    // Reduce-only TP Sell is STILL permitted when signal is PAUSED
    let tp_sell = CandidateOrder {
        client_order_id: "Z1B218_B206_X1445p00_002_TP1".into(),
        symbol: "ETHUSDC".into(),
        instrument: OrderInstrument::FuturesLinear,
        side: OrderSide::Sell,
        price: dec("1445.00"),
        qty: dec("0.031"),
        time_in_force: TimeInForce::Gtx,
        reduce_only: true,
        incremental_worst_case_loss_usd: dec("0"),
    };
    assert!(gate
        .evaluate_order(tp_sell, &healthy_portfolio(), &paused_mkt)
        .is_ok());
}

#[test]
fn enforces_soft_kill_hard_kill_and_stale_feed_deadman_switch() {
    let gate = RiskGate::new(base_policy()).expect("valid policy");

    // SoftKillCarry blocks Futures Buy, allows protective Long Option & Reduce-Only TP
    let mut soft_port = healthy_portfolio();
    soft_port.kill_switch = KillSwitchState::SoftKillCarry;
    assert_eq!(
        gate.evaluate_order(sample_z1_buy(), &soft_port, &healthy_market()),
        Err(RiskRejection::SoftKillCarryActive)
    );

    let long_put_hedge = CandidateOrder {
        client_order_id: "Z1B218_OPT_PUT_HEDGE_1".into(),
        symbol: "ETHUSDC".into(),
        instrument: OrderInstrument::LongOption {
            strike: dec("1300"),
            is_call: false,
        },
        side: OrderSide::Buy,
        price: dec("1400"),
        qty: dec("0.10"),
        time_in_force: TimeInForce::Gtc,
        reduce_only: false,
        incremental_worst_case_loss_usd: dec("25"),
    };
    assert!(gate
        .evaluate_order(long_put_hedge.clone(), &soft_port, &healthy_market())
        .is_ok());

    // HardKillAll blocks even new Long Option, allows only Reduce-Only exits
    let mut hard_port = healthy_portfolio();
    hard_port.kill_switch = KillSwitchState::HardKillAll;
    assert_eq!(
        gate.evaluate_order(long_put_hedge, &hard_port, &healthy_market()),
        Err(RiskRejection::HardKillActive)
    );

    // Stale feed > 5s rejected (Dead-Man's Switch)
    let mut stale = healthy_market();
    stale.last_tick_ms = stale.now_ms - 6_500;
    assert!(matches!(
        gate.evaluate_order(sample_z1_buy(), &healthy_portfolio(), &stale),
        Err(RiskRejection::StaleMarketFeed { .. })
    ));
}

#[test]
fn enforces_no_naked_short_options_and_long_put_markup_rule() {
    let gate = RiskGate::new(base_policy()).expect("valid policy");
    let mkt = healthy_market();

    // Naked Short Put: strike 1400 * 1.0 ETH = $1400 > available cash $847.42 and no wing -> FORBIDDEN
    let naked_short_put = CandidateOrder {
        client_order_id: "Z1B218_SHPUT_1".into(),
        symbol: "ETHUSDC".into(),
        instrument: OrderInstrument::ShortPut {
            strike: dec("1400"),
            capped_wing_max_loss_usd: None,
        },
        side: OrderSide::Sell,
        price: dec("1400"),
        qty: dec("0.20"), // wait: 1400 * 0.20 = $280 <= $847.42 -> cash-secured; test larger strike or lower cash
        time_in_force: TimeInForce::Gtc,
        reduce_only: false,
        incremental_worst_case_loss_usd: dec("80"),
    };
    let mut low_cash_port = healthy_portfolio();
    low_cash_port.available_cash_usd = dec("200");
    assert_eq!(
        gate.evaluate_order(naked_short_put.clone(), &low_cash_port, &mkt),
        Err(RiskRejection::NakedShortForbidden)
    );
    // Cash-Secured Put (available cash $847.42 >= $280) -> APPROVED
    assert!(gate
        .evaluate_order(naked_short_put, &healthy_portfolio(), &mkt)
        .is_ok());

    // Naked Short Call without held spot inventory -> FORBIDDEN
    let mut zero_spot_port = healthy_portfolio();
    zero_spot_port.held_spot_inventory_qty = dec("0");
    let naked_short_call = CandidateOrder {
        client_order_id: "Z1B218_SHCALL_1".into(),
        symbol: "ETHUSDC".into(),
        instrument: OrderInstrument::ShortCall {
            strike: dec("1600"),
            capped_wing_max_loss_usd: None,
        },
        side: OrderSide::Sell,
        price: dec("1450"),
        qty: dec("0.10"),
        time_in_force: TimeInForce::Gtc,
        reduce_only: false,
        incremental_worst_case_loss_usd: dec("50"),
    };
    assert_eq!(
        gate.evaluate_order(naked_short_call.clone(), &zero_spot_port, &mkt),
        Err(RiskRejection::NakedShortForbidden)
    );
    // Covered Call (0.435 ETH spot held >= 0.10 ETH) -> APPROVED
    assert!(gate
        .evaluate_order(naked_short_call, &healthy_portfolio(), &mkt)
        .is_ok());

    // Owner Doctrine Layer 3: Long Put Mark-Up Coverage Rule
    let mut markup_pol = base_policy();
    markup_pol.enforce_long_put_markup = true;
    let markup_gate = RiskGate::new(markup_pol).expect("valid markup policy");

    // 0.191 + 0.032 = 0.223 <= 0.50 Long Put coverage and 1430.98 <= 1500 strike -> APPROVED
    assert!(markup_gate
        .evaluate_order(sample_z1_buy(), &healthy_portfolio(), &mkt)
        .is_ok());

    // Exceeds Long Put coverage (coverage only 0.20 ETH < projected 0.223 ETH) -> REJECTED
    let mut low_cov = healthy_portfolio();
    low_cov.long_put_coverage_qty = dec("0.20");
    assert!(matches!(
        markup_gate.evaluate_order(sample_z1_buy(), &low_cov, &mkt),
        Err(RiskRejection::FuturesExceedsLongPutCoverage { .. })
    ));

    // Entry price above Mark-Up strike (1430.98 > 1400) -> REJECTED
    let mut low_strike = healthy_portfolio();
    low_strike.long_put_markup_strike = Some(dec("1400"));
    assert!(matches!(
        markup_gate.evaluate_order(sample_z1_buy(), &low_strike, &mkt),
        Err(RiskRejection::PriceAboveLongPutMarkUp { .. })
    ));
}

#[test]
fn enforces_rp_scenario_b_profit_only_and_o13_o14_theta_stack() {
    // Scenario A: buying below RP saves $50 -> approved with $50 cash surplus
    let sc_a = evaluate_rp_upgrade(&RpUpgradeRequest {
        current_rp_budget_usd: dec("1000"),
        requested_rp_budget_usd: dec("950"),
        available_realized_profit_usd: dec("0"),
    })
    .expect("Scenario A must succeed");
    assert_eq!(sc_a.cash_surplus_created_usd, dec("50"));
    assert_eq!(sc_a.profit_consumed_usd, dec("0"));

    // Scenario B funded by realized profit ($103.45 >= $80 increase) -> approved
    let sc_b_ok = evaluate_rp_upgrade(&RpUpgradeRequest {
        current_rp_budget_usd: dec("1000"),
        requested_rp_budget_usd: dec("1080"),
        available_realized_profit_usd: dec("103.45"),
    })
    .expect("Scenario B within realized profit must succeed");
    assert_eq!(sc_b_ok.profit_consumed_usd, dec("80"));

    // Scenario B exceeding realized profit (would touch principal capital) -> FORBIDDEN
    assert!(matches!(
        evaluate_rp_upgrade(&RpUpgradeRequest {
            current_rp_budget_usd: dec("1000"),
            requested_rp_budget_usd: dec("1200"),
            available_realized_profit_usd: dec("103.45"),
        }),
        Err(RiskRejection::RpUpgradeUsesPrincipalCapital { .. })
    ));

    // O13/O14 Theta Death check: standalone Long Straddle (-$15/day theta, budget $5/day, no cashflow reserve) -> REJECTED
    assert!(matches!(
        evaluate_theta_convex_stack(&ThetaStackProposal {
            core_theta_daily_usd: dec("-15"),
            carry_theta_daily_usd: dec("0"),
            max_negative_theta_budget_daily_usd: dec("5"),
            core_premium_usd: dec("300"),
            segregated_cashflow_reserve_usd: dec("50"),
            stack_worst_case_loss_usd: dec("300"),
            max_portfolio_loss_usd: dec("400"),
            has_naked_short_leg: false,
        }),
        Err(RiskRejection::ThetaBudgetBreached { .. })
    ));

    // Same core compensated by defined-risk carry (+$12/day -> net -$3/day >= -$5/day) -> APPROVED
    assert!(evaluate_theta_convex_stack(&ThetaStackProposal {
        core_theta_daily_usd: dec("-15"),
        carry_theta_daily_usd: dec("12"),
        max_negative_theta_budget_daily_usd: dec("5"),
        core_premium_usd: dec("300"),
        segregated_cashflow_reserve_usd: dec("50"),
        stack_worst_case_loss_usd: dec("300"),
        max_portfolio_loss_usd: dec("400"),
        has_naked_short_leg: false,
    })
    .is_ok());
}

#[test]
fn margin_guardian_decisions_match_python_semantics() {
    let cfg = GuardianConfig {
        enabled: true,
        dry_run: true,
        asset: "USDT".into(),
        min_unimmr: dec("2.50"),
        min_available_usd: dec("100"),
        transfer_amount_usd: dec("100"),
        option_reserve_usd: dec("50"),
        max_daily_transfer_usd: dec("500"),
        cooldown_sec: 300,
    };
    let mut inp = GuardianInput {
        is_portfolio_margin: true,
        uni_mmr: dec("2.10"),
        available_balance_usd: dec("80"),
        option_available_usd: Some(dec("125.678")),
        used_today_usd: dec("100"),
        seconds_since_last_auto: None,
        pending_spot_hop2_usd: None,
        force_manual: false,
        manual_amount_usd: None,
    };

    // transferable_opt = 125.678 - 50 = 75.678 -> truncated to 75.67
    assert_eq!(
        evaluate_margin_guardian(&cfg, &inp),
        GuardianAction::Transfer {
            dry_run: true,
            amount_usd: dec("75.67"),
            route: "OPTION->MAIN->PORTFOLIO_MARGIN".into(),
            reason: "uniMMR 2.10 < 2.50 & avail 80 < 100".into(),
        }
    );

    inp.seconds_since_last_auto = Some(120);
    assert_eq!(
        evaluate_margin_guardian(&cfg, &inp),
        GuardianAction::Cooldown { remaining_sec: 180 }
    );

    inp.seconds_since_last_auto = None;
    inp.used_today_usd = dec("500");
    assert_eq!(
        evaluate_margin_guardian(&cfg, &inp),
        GuardianAction::DailyCapReached {
            used_today_usd: dec("500")
        }
    );
}

proptest! {
    #[test]
    fn prop_risk_gate_never_approves_over_exposure_or_over_lmax(
        qty_milli in 1i64..2_000,
        inc_loss in 0i64..1_000,
    ) {
        let pol = base_policy();
        let gate = RiskGate::new(pol.clone()).unwrap();
        let port = healthy_portfolio();
        let mkt = healthy_market();
        let mut ord = sample_z1_buy();
        ord.qty = Decimal::new(qty_milli, 3);
        ord.incremental_worst_case_loss_usd = Decimal::from(inc_loss);

        let res = gate.evaluate_order(ord.clone(), &port, &mkt);
        if port.committed_futures_qty() + ord.qty > pol.max_open_qty
            || ord.qty > pol.max_order_qty
            || port.current_worst_case_loss_usd + ord.incremental_worst_case_loss_usd > pol.max_portfolio_loss_usd
        {
            prop_assert!(res.is_err());
        }
    }
}
