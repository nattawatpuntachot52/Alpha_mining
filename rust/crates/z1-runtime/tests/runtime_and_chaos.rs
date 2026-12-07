use std::str::FromStr;
use std::sync::Arc;

use axum::body::Body;
use axum::http::{Request, StatusCode};
use exchange_binance::{BookTicker, OptionQuote, OrderTradeUpdate};
use ledger_store::LedgerStore;
use risk_gate::{KillSwitchState, RiskRejection, ThetaStackProposal};
use rust_decimal::Decimal;
use serde_json::{json, Value};
use tempfile::tempdir;
use tower::ServiceExt;
use trading_core::{Bar, OptionKind, SignalValue, SymbolFilters, SyntheticChoice};
use z1_runtime::{
    build_router, evaluate_gate_h_options_cycle, AppState, EngineDecision, ExecutionMode,
    GateHOptionsInput, RuntimeConfig, Z1RuntimeEngine,
};

fn dec(s: &str) -> Decimal {
    Decimal::from_str(s).expect("valid decimal")
}

fn ethusdc_filters() -> SymbolFilters {
    SymbolFilters {
        symbol: "ETHUSDC".into(),
        tick_size: dec("0.01"),
        step_size: dec("0.001"),
        min_qty: dec("0.001"),
        min_notional: dec("20"),
        pct_up: dec("1.05"),
        pct_down: dec("0.95"),
        quote_asset: "USDC".into(),
    }
}

#[tokio::test]
async fn axum_serves_embedded_warroom_ui_enforces_csrf_and_persists_capital() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let engine = Z1RuntimeEngine::new(RuntimeConfig::default(), ethusdc_filters(), ledger).unwrap();
    let state = AppState::new(engine);
    let csrf = state.csrf_token.clone();
    let app = build_router(state);

    // 1. GET / serves embedded HTML with injected CSRF token and security headers
    let resp = app
        .clone()
        .oneshot(Request::builder().uri("/").body(Body::empty()).unwrap())
        .await
        .unwrap();
    assert_eq!(resp.status(), StatusCode::OK);
    assert_eq!(resp.headers().get("x-frame-options").unwrap(), "DENY");
    let html = String::from_utf8(
        axum::body::to_bytes(resp.into_body(), 2 * 1024 * 1024)
            .await
            .unwrap()
            .to_vec(),
    )
    .unwrap();
    assert!(html.contains(&csrf));
    assert!(!html.contains("__Z1_CSRF_TOKEN__"));
    assert!(html.contains("shadow_readonly"));

    // 2. POST /api/capital without CSRF -> 403 FORBIDDEN
    let forbidden = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/capital")
                .header("host", "127.0.0.1:8789")
                .body(Body::from(r#"{"amount_usdc":500,"mode":"add"}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(forbidden.status(), StatusCode::FORBIDDEN);

    // 3. POST /api/capital with valid CSRF -> 200 OK & persisted to SQLite WAL
    let ok = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/capital")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(
                    r#"{"amount_usdc":2600,"mode":"set","note":"rust_test","max_open_qty":1.0}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(ok.status(), StatusCode::OK);
    let body_bytes = axum::body::to_bytes(ok.into_body(), 2 * 1024 * 1024)
        .await
        .unwrap();
    let parsed: Value = serde_json::from_slice(&body_bytes).unwrap();
    assert_eq!(
        parsed["state"]["analytics"]["capital_base_usd"],
        json!(2600.0)
    );
    assert_eq!(parsed["state"]["runtime_engine"], json!("rust-z1-runtime"));
    assert_eq!(parsed["state"]["logged_in"], json!(false));
    assert_eq!(
        parsed["state"]["rust_runtime"]["shadow_readonly"],
        json!(true)
    );
    assert_eq!(parsed["state"]["telemetry"]["fast_poll_ms"], json!(0.0));
    assert_eq!(parsed["state"]["telemetry"]["last_loop_ms"], json!(0.0));

    // 4. GET /api/health returns live engine telemetry
    let health = app
        .oneshot(
            Request::builder()
                .uri("/api/health")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(health.status(), StatusCode::OK);
}

#[test]
fn shadow_mode_canary_cap_watchdog_and_duplicate_ws_fill_chaos() {
    let dir = tempdir().unwrap();
    let db_path = dir.path().join("state.db");
    let ledger = Arc::new(LedgerStore::open(&db_path, "Z1B218").unwrap());

    // Verify Canary hard ceiling clamps requested max_open_qty = 1.00 down to 0.05 ETH
    let canary_cfg = RuntimeConfig {
        mode: ExecutionMode::Canary,
        max_open_qty: dec("1.00"),
        canary_max_open_qty: dec("0.05"),
        ..RuntimeConfig::default()
    };
    assert_eq!(canary_cfg.effective_max_open_qty(), dec("0.05"));

    // Shadow mode full cycle with deterministic falling bars -> Hooke 5m ARMED (+1)
    let cfg = RuntimeConfig {
        mode: ExecutionMode::Shadow,
        max_open_qty: dec("1.00"),
        ..RuntimeConfig::default()
    };
    let mut engine = Z1RuntimeEngine::new(cfg, ethusdc_filters(), Arc::clone(&ledger)).unwrap();

    let base_ts = 1_796_200_200_000i64;
    let mut last_sig = SignalValue::Neutral;
    for i in 0..80 {
        let px = 1450.0 - (i as f64) * 0.45;
        let bar = Bar {
            open_time_ms: base_ts + i * 60_000,
            open: px + 0.5,
            high: px + 2.0,
            low: px - 2.0,
            close: px,
            volume: 100.0,
            close_time_ms: base_ts + i * 60_000 + 59_999,
        };
        last_sig = engine.on_closed_bar(&bar);
    }
    assert_eq!(last_sig, SignalValue::Armed);

    let now_ms = base_ts + 80 * 60_000;
    let bt = BookTicker {
        symbol: "ETHUSDC".into(),
        bid: dec("1414.00"),
        ask: dec("1414.01"),
        event_time_ms: now_ms,
    };
    match engine.on_book_ticker(&bt, now_ms) {
        EngineDecision::ShadowWouldBuy { price, qty, .. } => {
            assert_eq!(price, dec("1414.00"));
            assert!(qty > Decimal::ZERO);
        }
        other => panic!("expected ShadowWouldBuy, got {other:?}"),
    }
    assert_eq!(engine.telemetry.shadow_would_buy_count, 1);
    assert!(!engine.telemetry.last_bar_open_utc.is_empty());
    assert!(engine.telemetry.last_loop_ms > 0.0);
    assert!(engine.telemetry.fast_poll_ms > 0.0);

    // CHAOS 1: Stale feed > 5s triggers Watchdog SoftKillCarry automatically
    assert!(engine.check_watchdog(now_ms + 6_500));
    assert_eq!(engine.telemetry.kill_switch, KillSwitchState::SoftKillCarry);
    assert!(matches!(
        engine.on_book_ticker(&bt, now_ms + 6_600),
        EngineDecision::RejectedByRiskGate(RiskRejection::SoftKillCarryActive)
    ));

    // CHAOS 2: WebSocket BUY fill still generates Reduce-Only TP even during SoftKillCarry,
    // AND duplicate replay of the same trade_id is idempotently ignored!
    let ws_fill = OrderTradeUpdate {
        symbol: "ETHUSDC".into(),
        client_order_id: "Z1B218_B206_E1414_1_BUY".into(),
        order_id: "555101".into(),
        side: "BUY".into(),
        execution_type: "TRADE".into(),
        order_status: "FILLED".into(),
        last_filled_qty: dec("0.015"),
        cumulative_filled_qty: dec("0.015"),
        last_filled_price: dec("1414.00"),
        avg_price: dec("1414.00"),
        commission: dec("0.004"),
        realized_profit: dec("0"),
        trade_id: "T-CHAOS-999".into(),
        is_maker: true,
        event_time_ms: now_ms + 6_700,
    };
    let first = engine.on_user_trade_update(&ws_fill, now_ms + 6_700);
    assert!(matches!(
        first,
        Some(EngineDecision::SubmitApprovedOrder(ref ord)) if ord.order().reduce_only
    ));

    // Duplicate replay with identical trade_id MUST be ignored
    let dup = engine.on_user_trade_update(&ws_fill, now_ms + 6_750);
    assert_eq!(
        dup,
        Some(EngineDecision::NoAction("DUPLICATE_TRADE_IGNORED".into()))
    );

    // CHAOS 3: Crash recovery — reopen WAL DB and verify audit trail persisted cleanly
    drop(engine);
    drop(ledger);
    let reopened = LedgerStore::open(&db_path, "Z1B218").unwrap();
    let audits = reopened.recent_audit_events(20).unwrap();
    assert!(audits.iter().any(|a| a.event_type == "SHADOW_WOULD_BUY"));
    assert!(audits.iter().any(|a| a.event_type == "KILL_SWITCH"));
}

#[test]
fn gate_h_options_cycle_validates_o3_surface_synthetic_and_o13_o14_theta_stack() {
    let clean_chain = vec![
        OptionQuote {
            underlying: "ETH".into(),
            expiry_utc: "2026-12-25T08:00:00Z".into(),
            strike: dec("1400"),
            kind: OptionKind::Call,
            bid: dec("255"),
            ask: dec("265"),
        },
        OptionQuote {
            underlying: "ETH".into(),
            expiry_utc: "2026-12-25T08:00:00Z".into(),
            strike: dec("1600"),
            kind: OptionKind::Call,
            bid: dec("115"),
            ask: dec("125"),
        },
        OptionQuote {
            underlying: "ETH".into(),
            expiry_utc: "2026-12-25T08:00:00Z".into(),
            strike: dec("1800"),
            kind: OptionKind::Call,
            bid: dec("35"),
            ask: dec("45"),
        },
    ];

    let ok_input = GateHOptionsInput {
        spot_0: dec("1600"),
        strike_ref: dec("1600"),
        ref_call_mid: dec("135"),
        ref_put_mid: dec("120"),
        discount_factor: dec("1"),
        friction_cost_usd: dec("5"),
        surface_tolerance: dec("0.01"),
        chain_quotes: clean_chain.clone(),
        stack_proposal: ThetaStackProposal {
            core_theta_daily_usd: dec("-12"),
            carry_theta_daily_usd: dec("10"),
            max_negative_theta_budget_daily_usd: dec("4"),
            core_premium_usd: dec("250"),
            segregated_cashflow_reserve_usd: dec("100"),
            stack_worst_case_loss_usd: dec("250"),
            max_portfolio_loss_usd: dec("400"),
            has_naked_short_leg: false,
        },
    };
    let dec_ok = evaluate_gate_h_options_cycle(&ok_input);
    assert!(dec_ok.approved);
    assert_eq!(dec_ok.recommended_kill_switch, KillSwitchState::Normal);
    assert_eq!(
        dec_ok.synthetic_long_call_choice,
        SyntheticChoice::SyntheticLongCallViaFuturesAndPut
    );

    // Corrupt O3 convexity -> must reject and recommend SoftKillCarry (protecting convex core)
    let mut bad_input = ok_input;
    bad_input.chain_quotes[1].bid = dec("210");
    bad_input.chain_quotes[1].ask = dec("220");
    let dec_bad = evaluate_gate_h_options_cycle(&bad_input);
    assert!(!dec_bad.approved);
    assert_eq!(
        dec_bad.recommended_kill_switch,
        KillSwitchState::SoftKillCarry
    );
    assert_eq!(dec_bad.rejection, Some(RiskRejection::SurfaceSanityFailed));
}
