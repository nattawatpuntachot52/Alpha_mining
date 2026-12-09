use std::collections::HashMap;
use std::str::FromStr;
use std::sync::{Arc, Mutex};

use async_trait::async_trait;
use axum::body::Body;
use axum::http::{Request, StatusCode};
use exchange_binance::{
    AccountSummary, BookTicker, ExchangeError, ExchangeOrder, ExchangeResult, ExchangeVenue,
    OptionQuote, OrderBookLevel, OrderBookSnapshot, OrderReceipt, OrderTradeUpdate, UserTrade,
    UserWsEvent,
};
use ledger_store::{LedgerStore, LotStatus};
use risk_gate::{ApprovedOrder, KillSwitchState, OrderSide, RiskRejection, ThetaStackProposal};
use rust_decimal::Decimal;
use serde_json::{json, Value};
use tempfile::tempdir;
use tower::ServiceExt;
use trading_core::{Bar, OptionKind, SignalValue, SymbolFilters, SyntheticChoice};
use z1_runtime::{
    build_router, cancel_all_owned_with_venue, evaluate_gate_h_options_cycle,
    execute_live_buy_tick, handle_live_user_ws_event, reconcile_with_venue, AppState,
    EngineDecision, ExecutionMode, GateHOptionsInput, RuntimeConfig, Z1RuntimeEngine,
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
    assert!(html.contains("chartMarket"));
    assert!(html.contains("connectModal"));
    assert!(html.contains("brokerOrderbookPanel"));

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

#[test]
fn paper_mode_full_cycle_buy_fill_tp_close_analytics_and_sector_heatmap() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let cfg = RuntimeConfig {
        mode: ExecutionMode::Paper,
        max_open_qty: dec("0.20"),
        ..RuntimeConfig::default()
    };
    let mut engine = Z1RuntimeEngine::new(cfg, ethusdc_filters(), Arc::clone(&ledger)).unwrap();

    // Warm up with falling 1m bars -> Hooke 5m ARMED (+1)
    let base_ts = 1_796_200_200_000i64;
    for i in 0..80 {
        let px = 1450.0 - (i as f64) * 0.45;
        engine.on_closed_bar(&Bar {
            open_time_ms: base_ts + i * 60_000,
            open: px + 0.5,
            high: px + 2.0,
            low: px - 2.0,
            close: px,
            volume: 100.0,
            close_time_ms: base_ts + i * 60_000 + 59_999,
        });
    }
    assert_eq!(engine.telemetry.signal_value, 1);

    // Tick 1: Place resting simulated BUY @ 1414.00
    let t1 = base_ts + 80 * 60_000;
    let d1 = engine.on_book_ticker(
        &BookTicker {
            symbol: "ETHUSDC".into(),
            bid: dec("1414.00"),
            ask: dec("1414.01"),
            event_time_ms: t1,
        },
        t1,
    );
    assert!(matches!(d1, EngineDecision::SubmitApprovedOrder(_)));
    let open_buys = ledger.list_lots(Some(&[LotStatus::OpenBuy])).unwrap();
    assert_eq!(open_buys.len(), 1);
    assert!((open_buys[0].target_buy_price - 1414.00).abs() < 1e-6);

    // Tick 2: Ask drops to 1413.95 <= 1414.00 -> passive Maker BUY fills & auto-posts OPEN_TP
    let t2 = t1 + 1_000;
    let _ = engine.on_book_ticker(
        &BookTicker {
            symbol: "ETHUSDC".into(),
            bid: dec("1413.94"),
            ask: dec("1413.95"),
            event_time_ms: t2,
        },
        t2,
    );
    let open_tps = ledger.list_lots(Some(&[LotStatus::OpenTp])).unwrap();
    assert_eq!(open_tps.len(), 1, "expected BUY fill to auto-post OPEN_TP");
    let tp_px = open_tps[0].tp_price;
    assert!(tp_px > 1414.00);

    // Tick 3: Bid rises above tp_px -> passive Maker TP fills & closes lot with net positive CF
    let t3 = t2 + 60_000;
    let exit_bid = Decimal::from_str(&format!("{:.2}", tp_px + 0.50)).unwrap();
    let _ = engine.on_book_ticker(
        &BookTicker {
            symbol: "ETHUSDC".into(),
            bid: exit_bid,
            ask: exit_bid + dec("0.01"),
            event_time_ms: t3,
        },
        t3,
    );
    let closed = ledger.list_lots(Some(&[LotStatus::Closed])).unwrap();
    assert_eq!(closed.len(), 1);
    assert!(
        closed[0].realized_pnl_usd > 0.0,
        "expected positive realized net CF, got {}",
        closed[0].realized_pnl_usd
    );

    // Verify full native Rust analytics & Sector Heatmap
    let ana = ledger
        .analytics(1430.0, 0.20, 1000.0, 2000.0, 20.0)
        .unwrap();
    assert_eq!(ana.weekly_realized_cf.len(), 1);
    assert_eq!(ana.accumulated_cf_series.len(), 1);
    assert_eq!(ana.executed_volume.matched_trade_count, 2);
    assert_eq!(ana.executed_volume.maker_trade_count, 2);
    assert!(ana.price_zone_profile.poc_bin.is_some());
    assert!(ana.price_zone_profile.top_cf_bin.is_some());
    assert_eq!(ana.price_zone_profile.total_entries, 1);
    assert_eq!(ana.price_zone_profile.total_exits, 1);
}

#[derive(Default)]
struct MockExchangeState {
    next_oid: u64,
    open_orders: HashMap<String, ExchangeOrder>,
    all_orders: HashMap<String, ExchangeOrder>,
    trades: Vec<UserTrade>,
    account: Option<AccountSummary>,
    prefix: String,
}

struct MockExchange {
    inner: Mutex<MockExchangeState>,
}

impl MockExchange {
    fn new(prefix: &str) -> Self {
        let mut st = MockExchangeState {
            next_oid: 10_000,
            prefix: prefix.to_string(),
            account: Some(AccountSummary {
                account_type: "TESTNET".into(),
                equity_usd: dec("2500.00"),
                wallet_balance_usd: dec("2500.00"),
                available_balance_usd: dec("1800.00"),
                uni_mmr: dec("8.50"),
                position_qty: dec("0"),
                unrealized_pnl_usd: dec("0"),
            }),
            ..MockExchangeState::default()
        };
        // Seed a foreign manual order that MANAGED_ONLY must NEVER cancel!
        st.open_orders.insert(
            "MANUAL_USER_ORDER_999".into(),
            ExchangeOrder {
                order_id: "999".into(),
                client_order_id: "MANUAL_USER_ORDER_999".into(),
                symbol: "ETHUSDC".into(),
                side: "BUY".into(),
                status: "NEW".into(),
                price: dec("1200.00"),
                orig_qty: dec("0.500"),
                executed_qty: dec("0"),
                avg_price: dec("0"),
                reduce_only: false,
            },
        );
        Self {
            inner: Mutex::new(st),
        }
    }
}

#[async_trait]
impl ExchangeVenue for MockExchange {
    async fn fetch_symbol_filters(&self, _symbol: &str) -> ExchangeResult<SymbolFilters> {
        Ok(ethusdc_filters())
    }
    async fn fetch_klines_1m(&self, _symbol: &str, _limit: usize) -> ExchangeResult<Vec<Bar>> {
        Ok(vec![])
    }
    async fn fetch_book_ticker(&self, symbol: &str) -> ExchangeResult<BookTicker> {
        Ok(BookTicker {
            symbol: symbol.into(),
            bid: dec("1414.00"),
            ask: dec("1414.01"),
            event_time_ms: 1_796_205_000_000,
        })
    }
    async fn fetch_mark_price(&self, _symbol: &str) -> ExchangeResult<Decimal> {
        Ok(dec("1414.00"))
    }
    async fn fetch_account_summary(&self, _symbol: &str) -> ExchangeResult<AccountSummary> {
        Ok(self.inner.lock().unwrap().account.clone().unwrap())
    }
    async fn fetch_owned_open_orders(&self, _symbol: &str) -> ExchangeResult<Vec<ExchangeOrder>> {
        let st = self.inner.lock().unwrap();
        Ok(st
            .open_orders
            .values()
            .filter(|o| o.client_order_id.starts_with(&st.prefix))
            .cloned()
            .collect())
    }
    async fn fetch_order_by_client_id(
        &self,
        _symbol: &str,
        client_order_id: &str,
        _order_id: Option<&str>,
    ) -> ExchangeResult<Option<ExchangeOrder>> {
        let st = self.inner.lock().unwrap();
        if !client_order_id.starts_with(&st.prefix) {
            return Err(ExchangeError::PrefixOwnershipViolation {
                cid: client_order_id.into(),
                prefix: st.prefix.clone(),
            });
        }
        Ok(st.all_orders.get(client_order_id).cloned())
    }
    async fn fetch_user_trades(
        &self,
        _symbol: &str,
        _limit: usize,
    ) -> ExchangeResult<Vec<UserTrade>> {
        Ok(self.inner.lock().unwrap().trades.clone())
    }
    async fn submit_order(&self, approved: ApprovedOrder) -> ExchangeResult<OrderReceipt> {
        let ord = approved.order();
        let mut st = self.inner.lock().unwrap();
        st.next_oid += 1;
        let oid = st.next_oid.to_string();
        let ex_ord = ExchangeOrder {
            order_id: oid.clone(),
            client_order_id: ord.client_order_id.clone(),
            symbol: ord.symbol.clone(),
            side: match ord.side {
                OrderSide::Buy => "BUY".into(),
                OrderSide::Sell => "SELL".into(),
            },
            status: "NEW".into(),
            price: ord.price,
            orig_qty: ord.qty,
            executed_qty: Decimal::ZERO,
            avg_price: Decimal::ZERO,
            reduce_only: ord.reduce_only,
        };
        st.open_orders
            .insert(ord.client_order_id.clone(), ex_ord.clone());
        st.all_orders.insert(ord.client_order_id.clone(), ex_ord);
        Ok(OrderReceipt {
            order_id: oid,
            client_order_id: ord.client_order_id.clone(),
            status: "NEW".into(),
            price: ord.price,
            orig_qty: ord.qty,
            executed_qty: Decimal::ZERO,
        })
    }
    async fn cancel_owned_order(
        &self,
        _symbol: &str,
        client_order_id: &str,
    ) -> ExchangeResult<OrderReceipt> {
        let mut st = self.inner.lock().unwrap();
        if !client_order_id.starts_with(&st.prefix) {
            return Err(ExchangeError::PrefixOwnershipViolation {
                cid: client_order_id.into(),
                prefix: st.prefix.clone(),
            });
        }
        st.open_orders.remove(client_order_id);
        if let Some(o) = st.all_orders.get_mut(client_order_id) {
            o.status = "CANCELED".into();
        }
        Ok(OrderReceipt {
            order_id: "0".into(),
            client_order_id: client_order_id.into(),
            status: "CANCELED".into(),
            price: Decimal::ZERO,
            orig_qty: Decimal::ZERO,
            executed_qty: Decimal::ZERO,
        })
    }
}

#[tokio::test]
async fn live_dispatcher_mock_exchange_full_lifecycle_user_ws_and_managed_only() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let cfg = RuntimeConfig {
        mode: ExecutionMode::Canary,
        max_open_qty: dec("1.00"),
        canary_max_open_qty: dec("0.05"),
        ..RuntimeConfig::default()
    };
    let mut raw_eng = Z1RuntimeEngine::new(cfg, ethusdc_filters(), Arc::clone(&ledger)).unwrap();
    raw_eng.telemetry.running = true;

    let base_ts = 1_796_200_200_000i64;
    for i in 0..80 {
        let px = 1450.0 - (i as f64) * 0.45;
        raw_eng.on_closed_bar(&Bar {
            open_time_ms: base_ts + i * 60_000,
            open: px + 0.5,
            high: px + 2.0,
            low: px - 2.0,
            close: px,
            volume: 100.0,
            close_time_ms: base_ts + i * 60_000 + 59_999,
        });
    }
    let engine = Mutex::new(raw_eng);
    let venue = MockExchange::new("Z1B218");

    // 1. Live Canary tick places BUY through RiskGate + write-ahead SQLite
    let now_ms = base_ts + 80 * 60_000;
    let bt = BookTicker {
        symbol: "ETHUSDC".into(),
        bid: dec("1414.00"),
        ask: dec("1414.01"),
        event_time_ms: now_ms,
    };
    let res = execute_live_buy_tick(&engine, &venue, &bt, now_ms)
        .await
        .unwrap();
    assert!(res.starts_with("PLACED:Z1B218_"));

    let open_buys = ledger.list_lots(Some(&[LotStatus::OpenBuy])).unwrap();
    assert_eq!(open_buys.len(), 1);
    let buy_cid = open_buys[0].client_buy_id.clone();
    let buy_oid = open_buys[0].buy_order_id.clone();
    assert!(!buy_oid.is_empty());

    // 2. User WS BUY FILLED -> marks lot HOLDING and IMMEDIATELY auto-submits Maker TP!
    let fill_upd = OrderTradeUpdate {
        symbol: "ETHUSDC".into(),
        client_order_id: buy_cid.clone(),
        order_id: buy_oid.clone(),
        side: "BUY".into(),
        execution_type: "TRADE".into(),
        order_status: "FILLED".into(),
        last_filled_qty: dec("0.015"),
        cumulative_filled_qty: dec("0.015"),
        last_filled_price: dec("1414.00"),
        avg_price: dec("1414.00"),
        commission: dec("0.0042"),
        realized_profit: dec("0"),
        trade_id: "MOCK-T-101".into(),
        is_maker: true,
        event_time_ms: now_ms + 500,
    };
    handle_live_user_ws_event(
        &engine,
        &venue,
        UserWsEvent::OrderTradeUpdate(Box::new(fill_upd.clone())),
        now_ms + 500,
    )
    .await
    .unwrap();

    // Duplicate WS replay must be safely ignored
    handle_live_user_ws_event(
        &engine,
        &venue,
        UserWsEvent::OrderTradeUpdate(Box::new(fill_upd)),
        now_ms + 600,
    )
    .await
    .unwrap();

    let open_tps = ledger.list_lots(Some(&[LotStatus::OpenTp])).unwrap();
    assert_eq!(open_tps.len(), 1);
    assert!(open_tps[0].client_sell_id.ends_with("_TP1"));
    assert!(!open_tps[0].sell_order_id.is_empty());
    let tp_cid = open_tps[0].client_sell_id.clone();
    let tp_oid = open_tps[0].sell_order_id.clone();
    let tp_px_dec = Decimal::from_str(&format!("{:.2}", open_tps[0].tp_price)).unwrap();

    // 3. User WS TP FILLED -> closes lot with positive realized PnL
    let tp_fill = OrderTradeUpdate {
        symbol: "ETHUSDC".into(),
        client_order_id: tp_cid,
        order_id: tp_oid,
        side: "SELL".into(),
        execution_type: "TRADE".into(),
        order_status: "FILLED".into(),
        last_filled_qty: dec("0.015"),
        cumulative_filled_qty: dec("0.015"),
        last_filled_price: tp_px_dec,
        avg_price: tp_px_dec,
        commission: dec("0.0042"),
        realized_profit: dec("0.15"),
        trade_id: "MOCK-T-102".into(),
        is_maker: true,
        event_time_ms: now_ms + 5_000,
    };
    handle_live_user_ws_event(
        &engine,
        &venue,
        UserWsEvent::OrderTradeUpdate(Box::new(tp_fill)),
        now_ms + 5_000,
    )
    .await
    .unwrap();
    let closed = ledger.list_lots(Some(&[LotStatus::Closed])).unwrap();
    assert_eq!(closed.len(), 1);
    assert!(closed[0].realized_pnl_usd > 0.0);

    // 4. Cancel all owned orders must cancel bot orders ONLY and preserve MANUAL_USER_ORDER_999
    let _ = execute_live_buy_tick(&engine, &venue, &bt, now_ms + 6_000)
        .await
        .unwrap();
    let canceled = cancel_all_owned_with_venue(&engine, &venue).await.unwrap();
    assert!(canceled >= 1);
    let foreign_still_open = venue
        .inner
        .lock()
        .unwrap()
        .open_orders
        .contains_key("MANUAL_USER_ORDER_999");
    assert!(
        foreign_still_open,
        "MANAGED_ONLY violated: foreign manual order disappeared!"
    );
}

#[tokio::test]
async fn startup_reconcile_adopts_orphans_and_recovers_missed_offline_fills() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let cfg = RuntimeConfig {
        mode: ExecutionMode::Canary,
        ..RuntimeConfig::default()
    };
    let eng = Z1RuntimeEngine::new(cfg, ethusdc_filters(), Arc::clone(&ledger)).unwrap();

    // Seed local OPEN_BUY (lot #1) that filled while bot was offline
    let offline_buy_lot = ledger
        .create_open_buy(
            "Z1B218_OFFLINE_BUY_1",
            "55001",
            1410.0,
            0.02,
            "tf5m:spring_hooke_45_-0.5_0.6",
        )
        .unwrap();
    // Seed local OPEN_TP (lot #2) whose exchange TP was canceled while offline
    let offline_tp_lot = ledger
        .create_open_buy(
            "Z1B218_OFFLINE_BUY_2",
            "55002",
            1400.0,
            0.02,
            "tf5m:spring_hooke_45_-0.5_0.6",
        )
        .unwrap();
    ledger
        .mark_buy_filled(offline_tp_lot, 0.02, 1400.0, 0.005)
        .unwrap();
    ledger
        .attach_tp_order(offline_tp_lot, "Z1B218_OFFLINE_TP2", "55003", 1412.0)
        .unwrap();

    let venue = MockExchange::new("Z1B218");
    {
        let mut st = venue.inner.lock().unwrap();
        // Exchange has an orphan bot BUY absent from SQLite
        st.open_orders.insert(
            "Z1B218_ORPHAN_BUY_9".into(),
            ExchangeOrder {
                order_id: "77001".into(),
                client_order_id: "Z1B218_ORPHAN_BUY_9".into(),
                symbol: "ETHUSDC".into(),
                side: "BUY".into(),
                status: "NEW".into(),
                price: dec("1395.00"),
                orig_qty: dec("0.015"),
                executed_qty: dec("0"),
                avg_price: dec("0"),
                reduce_only: false,
            },
        );
        // Exchange history says Z1B218_OFFLINE_BUY_1 FILLED
        st.all_orders.insert(
            "Z1B218_OFFLINE_BUY_1".into(),
            ExchangeOrder {
                order_id: "55001".into(),
                client_order_id: "Z1B218_OFFLINE_BUY_1".into(),
                symbol: "ETHUSDC".into(),
                side: "BUY".into(),
                status: "FILLED".into(),
                price: dec("1410.00"),
                orig_qty: dec("0.020"),
                executed_qty: dec("0.020"),
                avg_price: dec("1410.00"),
                reduce_only: false,
            },
        );
        st.trades.push(UserTrade {
            trade_id: "OFFLINE-TR-1".into(),
            order_id: "55001".into(),
            symbol: "ETHUSDC".into(),
            side: "BUY".into(),
            qty: dec("0.020"),
            price: dec("1410.00"),
            quote_qty: dec("28.20"),
            commission: dec("0.0056"),
            realized_pnl: dec("0"),
            is_maker: true,
            time_ms: 1_796_205_000_000,
        });
        // Exchange history says Z1B218_OFFLINE_TP2 was CANCELED
        st.all_orders.insert(
            "Z1B218_OFFLINE_TP2".into(),
            ExchangeOrder {
                order_id: "55003".into(),
                client_order_id: "Z1B218_OFFLINE_TP2".into(),
                symbol: "ETHUSDC".into(),
                side: "SELL".into(),
                status: "CANCELED".into(),
                price: dec("1412.00"),
                orig_qty: dec("0.020"),
                executed_qty: dec("0"),
                avg_price: dec("0"),
                reduce_only: true,
            },
        );
    }

    let engine = Mutex::new(eng);
    let rep = reconcile_with_venue(&engine, &venue, 1_796_205_100_000)
        .await
        .unwrap();
    assert_eq!(rep.adopted_orphans, 1);
    assert_eq!(rep.recovered_fills, 1);
    assert_eq!(rep.canceled_missing, 1);
    assert!(rep.account.is_some());

    // Verify SQLite state matches exact crash recovery
    assert_eq!(
        ledger.get_lot(offline_buy_lot).unwrap().unwrap().status,
        "HOLDING"
    );
    assert_eq!(
        ledger.get_lot(offline_tp_lot).unwrap().unwrap().status,
        "HOLDING"
    );
    assert!(ledger
        .find_lot_by_client_buy_id("Z1B218_ORPHAN_BUY_9")
        .unwrap()
        .is_some());
}

#[tokio::test]
async fn axum_control_endpoints_speed_sizing_cancel_owned_and_analytics() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let engine = Z1RuntimeEngine::new(RuntimeConfig::default(), ethusdc_filters(), ledger).unwrap();
    let state = AppState::new(engine);
    let csrf = state.csrf_token.clone();
    let app = build_router(state);

    // Update speed
    let spd = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/speed")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(r#"{"poll_interval_sec":0.5}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(spd.status(), StatusCode::OK);

    // Update sizing + TP mode
    let sz = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/sizing")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(
                    r#"{"auto_min_notional":true,"min_notional_usdc":30,"tp_mode":"net_dyn","max_open_qty":0.5}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(sz.status(), StatusCode::OK);
    let body = axum::body::to_bytes(sz.into_body(), 2 * 1024 * 1024)
        .await
        .unwrap();
    let parsed: Value = serde_json::from_slice(&body).unwrap();
    assert_eq!(parsed["config"]["poll_interval_sec"], json!(0.5));
    assert!(parsed["analytics"]["price_zone_profile"].is_object());
    assert!(parsed["analytics"]["capital_utilization"].is_object());
    assert!(parsed["analytics"]["executed_volume"].is_object());
    assert!(parsed["analytics"]["beta"].is_object());

    // Cancel owned in Shadow/Paper mode returns 200 OK cleanly
    let cancel = app
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/cancel-owned")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(cancel.status(), StatusCode::OK);
}

#[tokio::test]
async fn axum_candles_endpoint_aggregates_timeframes_and_returns_pending_markers() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let cfg = RuntimeConfig {
        mode: ExecutionMode::Paper,
        max_open_qty: dec("0.20"),
        ..RuntimeConfig::default()
    };
    let mut engine = Z1RuntimeEngine::new(cfg, ethusdc_filters(), ledger).unwrap();

    // Feed 80 aligned falling 1m bars -> Hooke 5m ARMED (+1)
    let base_ts = 1_796_200_200_000i64;
    for i in 0..80 {
        let px = 1450.0 - (i as f64) * 0.45;
        engine.on_closed_bar(&Bar {
            open_time_ms: base_ts + i * 60_000,
            open: px + 0.5,
            high: px + 2.0,
            low: px - 2.0,
            close: px,
            volume: 100.0,
            close_time_ms: base_ts + i * 60_000 + 59_999,
        });
    }
    let tick_ts = base_ts + 80 * 60_000 + 15_000;
    let _ = engine.on_book_ticker(
        &BookTicker {
            symbol: "ETHUSDC".into(),
            bid: dec("1414.00"),
            ask: dec("1414.01"),
            event_time_ms: tick_ts,
        },
        tick_ts,
    );

    let state = AppState::new(engine);
    let app = build_router(state);

    // 5m timeframe candles + pending BUY marker
    let resp_5m = app
        .clone()
        .oneshot(
            Request::builder()
                .uri("/api/candles?tf=5m&limit=100")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(resp_5m.status(), StatusCode::OK);
    let bytes_5m = axum::body::to_bytes(resp_5m.into_body(), 2 * 1024 * 1024)
        .await
        .unwrap();
    let json_5m: Value = serde_json::from_slice(&bytes_5m).unwrap();
    assert_eq!(json_5m["tf"], json!("5m"));
    assert_eq!(json_5m["symbol"], json!("ETHUSDC"));
    assert!(
        json_5m["candles"].as_array().unwrap().len() >= 16,
        "expected >= 16 aggregated 5m bars"
    );
    assert!(json_5m["live_price"].as_f64().unwrap() > 1400.0);
    assert!(json_5m["next_target_buy_price"].as_f64().unwrap() > 1000.0);
    assert_eq!(json_5m["pending_buys"].as_array().unwrap().len(), 1);
    assert!(json_5m["open_tps"].is_array());
    assert!(json_5m["holdings"].is_array());

    // 15m timeframe aggregation
    let resp_15m = app
        .clone()
        .oneshot(
            Request::builder()
                .uri("/api/candles?tf=15m&limit=100")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(resp_15m.status(), StatusCode::OK);
    let bytes_15m = axum::body::to_bytes(resp_15m.into_body(), 2 * 1024 * 1024)
        .await
        .unwrap();
    let json_15m: Value = serde_json::from_slice(&bytes_15m).unwrap();
    assert_eq!(json_15m["tf"], json!("15m"));
    assert!(json_15m["candles"].as_array().unwrap().len() >= 5);
}

#[tokio::test]
async fn axum_orderbook_endpoint_returns_l2_depth_and_my_order_ladder() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    // Seed 2 OPEN_TP lots and 1 OPEN_BUY lot to verify descending broker DOM ladder
    let lot_tp1 = ledger
        .create_open_buy("Z1B218_OB_BUY1", "1001", 1540.0, 0.015, "tf5m:hooke")
        .unwrap();
    ledger
        .mark_buy_filled(lot_tp1, 0.015, 1540.0, 0.004)
        .unwrap();
    ledger
        .attach_tp_order(lot_tp1, "Z1B218_OB_TP1", "1002", 1560.0)
        .unwrap();

    let lot_tp2 = ledger
        .create_open_buy("Z1B218_OB_BUY2", "1003", 1600.0, 0.020, "tf5m:hooke")
        .unwrap();
    ledger
        .mark_buy_filled(lot_tp2, 0.020, 1600.0, 0.005)
        .unwrap();
    ledger
        .attach_tp_order(lot_tp2, "Z1B218_OB_TP2", "1004", 1630.0)
        .unwrap();

    let _lot_buy = ledger
        .create_open_buy("Z1B218_OB_BUY3", "1005", 1455.0, 0.014, "tf5m:hooke")
        .unwrap();

    let mut engine =
        Z1RuntimeEngine::new(RuntimeConfig::default(), ethusdc_filters(), ledger).unwrap();
    engine.telemetry.mark_price = 1464.25;
    engine.telemetry.best_bid = 1464.25;
    engine.telemetry.best_ask = 1464.26;
    engine.on_order_book(OrderBookSnapshot {
        symbol: "ETHUSDC".into(),
        event_time_ms: 1_796_205_000_000,
        bids: vec![
            OrderBookLevel {
                price: 1464.25,
                qty: 12.5,
            },
            OrderBookLevel {
                price: 1464.20,
                qty: 8.0,
            },
        ],
        asks: vec![
            OrderBookLevel {
                price: 1464.26,
                qty: 4.2,
            },
            OrderBookLevel {
                price: 1464.30,
                qty: 9.1,
            },
        ],
    });

    let state = AppState::new(engine);
    let app = build_router(state);
    let resp = app
        .oneshot(
            Request::builder()
                .uri("/api/orderbook")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(resp.status(), StatusCode::OK);
    let bytes = axum::body::to_bytes(resp.into_body(), 2 * 1024 * 1024)
        .await
        .unwrap();
    let ob: Value = serde_json::from_slice(&bytes).unwrap();
    assert_eq!(ob["symbol"], json!("ETHUSDC"));
    assert_eq!(ob["bids"].as_array().unwrap().len(), 2);
    assert_eq!(ob["asks"].as_array().unwrap().len(), 2);
    let sells = ob["my_sell_orders"].as_array().unwrap();
    assert_eq!(sells.len(), 2);
    // Broker DOM descending order: higher TP ($1630) on top of lower TP ($1560)
    assert!((sells[0]["price"].as_f64().unwrap() - 1630.0).abs() < 1e-6);
    assert!((sells[1]["price"].as_f64().unwrap() - 1560.0).abs() < 1e-6);
    let buys = ob["my_buy_orders"].as_array().unwrap();
    assert_eq!(buys.len(), 1);
    assert!((buys[0]["price"].as_f64().unwrap() - 1455.0).abs() < 1e-6);
    assert!(ob["spread_usd"].as_f64().unwrap() > 0.0);
}

#[tokio::test]
async fn katherine_local_chat_is_csrf_protected_readonly_rate_limited_and_never_mutates_engine() {
    let dir = tempdir().unwrap();
    let ledger = Arc::new(LedgerStore::open(dir.path().join("state.db"), "Z1B218").unwrap());
    let engine = Z1RuntimeEngine::new(RuntimeConfig::default(), ethusdc_filters(), ledger).unwrap();
    let state = AppState::new(engine);
    let csrf = state.csrf_token.clone();
    let gate_clone = Arc::clone(&state.katherine_chat_gate);
    let app = build_router(Arc::clone(&state));

    // 1. War Room UI includes Katherine drawer button & /katherine standalone link
    let idx_resp = app
        .clone()
        .oneshot(Request::builder().uri("/").body(Body::empty()).unwrap())
        .await
        .unwrap();
    assert_eq!(idx_resp.status(), StatusCode::OK);
    let idx_html = String::from_utf8(
        axum::body::to_bytes(idx_resp.into_body(), 2 * 1024 * 1024)
            .await
            .unwrap()
            .to_vec(),
    )
    .unwrap();
    assert!(idx_html.contains("btnOpenKatherine"));
    assert!(idx_html.contains("katherineDrawer"));
    assert!(idx_html.contains("/katherine"));

    // 2. GET /katherine serves standalone Katherine HTML with injected CSRF & strict headers
    let kath_page = app
        .clone()
        .oneshot(
            Request::builder()
                .uri("/katherine")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(kath_page.status(), StatusCode::OK);
    assert_eq!(kath_page.headers().get("x-frame-options").unwrap(), "DENY");
    let kath_html = String::from_utf8(
        axum::body::to_bytes(kath_page.into_body(), 2 * 1024 * 1024)
            .await
            .unwrap()
            .to_vec(),
    )
    .unwrap();
    assert!(kath_html.contains(&csrf));
    assert!(!kath_html.contains("__Z1_CSRF_TOKEN__"));
    assert!(kath_html.contains("READ-ONLY"));

    // 3. GET /api/katherine/status returns advisory_only=true & can_execute_orders=false
    let status_resp = app
        .clone()
        .oneshot(
            Request::builder()
                .uri("/api/katherine/status")
                .body(Body::empty())
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(status_resp.status(), StatusCode::OK);
    let status_json: Value = serde_json::from_slice(
        &axum::body::to_bytes(status_resp.into_body(), 1024 * 1024)
            .await
            .unwrap(),
    )
    .unwrap();
    assert_eq!(status_json["advisory_only"], json!(true));
    assert_eq!(status_json["can_execute_orders"], json!(false));
    assert_eq!(status_json["paid_api_tokens"], json!(0));
    assert_eq!(status_json["portfolio_pulse"]["symbol"], json!("ETHUSDC"));

    // 4. POST /api/katherine/chat rejects missing CSRF -> 403
    let no_csrf = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/chat")
                .header("host", "127.0.0.1:8789")
                .body(Body::from(r#"{"message":"สรุปพอร์ตหน่อย"}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(no_csrf.status(), StatusCode::FORBIDDEN);

    // 5. POST /api/katherine/chat rejects cross-origin -> 403
    let cross_origin = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/chat")
                .header("host", "127.0.0.1:8789")
                .header("origin", "https://evil.example")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(r#"{"message":"สรุปพอร์ตหน่อย"}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(cross_origin.status(), StatusCode::FORBIDDEN);

    // 6. Concurrency guard returns 429 when semaphore permit is held (protects live engine)
    let held_permit = gate_clone.try_acquire_owned().unwrap();
    let busy_resp = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/chat")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(r#"{"message":"สรุปพอร์ตหน่อย"}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(busy_resp.status(), StatusCode::TOO_MANY_REQUESTS);
    drop(held_permit);

    // 7. Document RAG endpoints enforce CSRF, index chunks in memory, retrieve, and clear cleanly
    let rag_no_csrf = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/docs")
                .header("host", "127.0.0.1:8789")
                .body(Body::from(
                    r#"{"filename":"notes.md","content":"O15 Minimax LP"}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(rag_no_csrf.status(), StatusCode::FORBIDDEN);

    let rag_upload = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/docs")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(
                    r#"{"filename":"o15_strategy.md","content":"กฎ O15 Minimax LP คุม worst-case drawdown และห้าม Naked Short เด็ดขาด"}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(rag_upload.status(), StatusCode::OK);
    let rag_upload_json: Value = serde_json::from_slice(
        &axum::body::to_bytes(rag_upload.into_body(), 1024 * 1024)
            .await
            .unwrap(),
    )
    .unwrap();
    assert_eq!(rag_upload_json["ok"], json!(true));
    assert_eq!(rag_upload_json["docs"].as_array().unwrap().len(), 1);

    // 8. Opt-in Remember endpoint enforces CSRF and strict tenant allowlist
    let rem_no_csrf = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/remember")
                .header("host", "127.0.0.1:8789")
                .body(Body::from(
                    r#"{"tenant":"alpha_mining","summary":"ห้าม Naked Short ทุกกรณี"}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(rem_no_csrf.status(), StatusCode::FORBIDDEN);

    let rem_bad_tenant = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/remember")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(
                    r#"{"tenant":"transisquant","summary":"cross tenant write must be rejected"}"#,
                ))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(rem_bad_tenant.status(), StatusCode::BAD_REQUEST);

    // 9. Full end-to-end mock loopback Ollama + llama-server turns verify Vision images,
    //    OVCA Brain context, Document RAG citations, clean Thai brief, reasoning isolation & redaction
    let listener = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
    let mock_addr = listener.local_addr().unwrap();
    let mock_router = axum::Router::new()
        .route(
            "/api/tags",
            axum::routing::get(|| async {
                axum::Json(json!({ "models": [{ "name": "gemma4:12b-it-q4_K_M" }] }))
            }),
        )
        .route(
            "/api/chat",
            axum::routing::post(|axum::Json(body): axum::Json<Value>| async move {
                assert_eq!(body["options"]["num_ctx"], json!(6144));
                assert_eq!(body["options"]["num_predict"], json!(1280));
                assert_eq!(body["think"], json!(false));
                let sys = body["messages"][0]["content"].as_str().unwrap_or("");
                assert!(sys.contains("LIVE_PORTFOLIO_PULSE"));
                assert!(sys.contains("ETHUSDC"));
                assert!(sys.contains("Perpetual Futures"));
                assert!(sys.contains("Pure Math O1-O15"));
                assert!(sys.contains("o15_strategy.md"));
                let last_msg = body["messages"].as_array().unwrap().last().unwrap();
                let user = last_msg["content"].as_str().unwrap_or("");
                assert!(!user.contains("sk-leak99999"));
                assert_eq!(last_msg["images"][0], json!("iVBORw0KGgo="));
                axum::Json(json!({
                    "message": { "role": "assistant", "content": "พอร์ต ETHUSDC อยู่โหมด shadow ปลอดภัยตามกฎ O15 ค่ะ" },
                    "prompt_eval_count": 420,
                    "eval_count": 32
                }))
            }),
        )
        .route(
            "/v1/models",
            axum::routing::get(|| async {
                axum::Json(json!({ "data": [{ "id": "gemma4-26b-a4b" }] }))
            }),
        )
        .route(
            "/v1/chat/completions",
            axum::routing::post(|axum::Json(body): axum::Json<Value>| async move {
                assert_eq!(body["model"], json!("gemma4-26b-a4b"));
                assert_eq!(body["max_tokens"], json!(1280));
                let last_msg = body["messages"].as_array().unwrap().last().unwrap();
                assert_eq!(
                    last_msg["content"][1]["image_url"]["url"],
                    json!("data:image/png;base64,iVBORw0KGgo=")
                );
                axum::Json(json!({
                    "choices": [{
                        "message": {
                            "role": "assistant",
                            "reasoning_content": "private thought not shown",
                            "content": "พอร์ต ETHUSDC ชัดเจนและอ่านง่ายค่ะพี่"
                        }
                    }],
                    "usage": { "prompt_tokens": 510, "completion_tokens": 45 }
                }))
            }),
        );
    let mock_handle = tokio::spawn(async move {
        let _ = axum::serve(listener, mock_router).await;
    });

    let cfg = z1_runtime::katherine_chat::KatherineOllamaConfig {
        base_url: format!("http://{mock_addr}"),
        llama_server_url: None,
        preferred_model: "gemma4:12b-it-q4_K_M".to_owned(),
        timeout_secs: 15,
        num_ctx: 6144,
        num_predict: 1280,
    };
    let pulse = status_json["portfolio_pulse"].clone();
    let rag_hits = state.rag_store.retrieve("O15 Naked Short", 3, 2000);
    assert_eq!(rag_hits.len(), 1);
    let mock_memories = vec![z1_runtime::ovca_brain::BrainMemoryItem {
        id: "d8c05fa1".into(),
        tenant: "alpha_mining".into(),
        summary: "Pure Math O1-O15 Non-Predictive Cashflow-Convexity".into(),
        hamming_distance: 3953,
    }];
    let sample_req = z1_runtime::katherine_chat::KatherineChatRequest {
        message: "สรุปพอร์ตกับกราฟตามกฎ O15 หน่อย อย่าให้ sk-leak99999 หลุด".to_owned(),
        history: vec![],
        model: None,
        images: vec![z1_runtime::katherine_chat::ChatImageInput {
            mime_type: "image/png".into(),
            data_base64: "data:image/png;base64,iVBORw0KGgo=".into(),
            name: Some("eth_chart.png".into()),
        }],
    };
    let reply = z1_runtime::katherine_chat::run_katherine_chat_turn_with_context(
        &cfg,
        &sample_req,
        pulse.clone(),
        &mock_memories,
        &rag_hits,
        state.rag_store.doc_count(),
    )
    .await
    .unwrap();
    assert!(reply.advisory_only);
    assert!(!reply.can_execute_orders);
    assert_eq!(reply.paid_api_tokens, 0);
    assert_eq!(reply.local_prompt_tokens, 420);
    assert_eq!(reply.images_attached, 1);
    assert_eq!(reply.brain_memories_used.len(), 1);
    assert_eq!(reply.rag_sources_used.len(), 1);
    assert!(reply.reply.contains("ETHUSDC"));

    // Verify native llama-server OpenAI-compatible path (gemma4-26b-a4b + Vision + reasoning stripped)
    let llama_cfg = z1_runtime::katherine_chat::KatherineOllamaConfig {
        base_url: format!("http://{mock_addr}"),
        llama_server_url: Some(format!("http://{mock_addr}")),
        preferred_model: "gemma4-26b-a4b".to_owned(),
        timeout_secs: 15,
        num_ctx: 8192,
        num_predict: 1280,
    };
    let llama_reply = z1_runtime::katherine_chat::run_katherine_chat_turn_with_context(
        &llama_cfg,
        &sample_req,
        pulse,
        &mock_memories,
        &rag_hits,
        state.rag_store.doc_count(),
    )
    .await
    .unwrap();
    assert_eq!(llama_reply.model, "gemma4-26b-a4b");
    assert_eq!(llama_reply.paid_api_tokens, 0);
    assert_eq!(llama_reply.local_prompt_tokens, 510);
    assert!(!llama_reply.reply.contains("private thought"));
    assert!(llama_reply.reply.contains("อ่านง่ายค่ะพี่"));

    // Clear RAG docs via API and verify empty
    let rag_clear = app
        .clone()
        .oneshot(
            Request::builder()
                .method("POST")
                .uri("/api/katherine/docs/clear")
                .header("host", "127.0.0.1:8789")
                .header("origin", "http://127.0.0.1:8789")
                .header("x-z1-csrf", &csrf)
                .body(Body::from(r#"{}"#))
                .unwrap(),
        )
        .await
        .unwrap();
    assert_eq!(rag_clear.status(), StatusCode::OK);
    assert_eq!(state.rag_store.doc_count(), 0);

    // Verify engine kill_switch & running state stayed 100% untouched
    assert_eq!(
        state.engine.lock().unwrap().telemetry.kill_switch,
        KillSwitchState::Normal
    );
    mock_handle.abort();
}
