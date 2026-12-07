use std::str::FromStr;

use ledger_store::{LedgerStore, LotStatus, SeenTradeInput};
use rust_decimal::Decimal;
use tempfile::tempdir;

#[test]
fn full_lot_lifecycle_idempotency_capital_and_audit() {
    let dir = tempdir().expect("tempdir");
    let db_path = dir.path().join("state.db");
    let store = LedgerStore::open(&db_path, "Z1B218").expect("open store");

    // 1. Capital base & audit log
    assert!((store.get_capital_base_usdc().unwrap() - 750.0).abs() < 1e-9);
    let adj = store
        .adjust_capital(
            1850.0,
            "add",
            "owner topup to 2600",
            Some(1_796_200_000_000),
        )
        .expect("adjust capital");
    assert!((adj.capital_after_usdc - 2600.0).abs() < 1e-9);
    assert_eq!(store.list_capital_events(10).unwrap().len(), 1);

    // 2. Monotonic descriptive clientOrderId matching Python Z1Ledger format
    let cid_buy = store
        .next_client_id(
            "BUY",
            "tf5m:spring_hooke_45_-0.5_0.6",
            Some(Decimal::from_str("1327.86").unwrap()),
        )
        .expect("cid_buy");
    assert_eq!(cid_buy, "Z1B218_B206_E1327p86_1_BUY");
    assert!(cid_buy.len() <= 36);

    // 3. OPEN_BUY -> HOLDING -> OPEN_TP -> CLOSED lifecycle
    let lot_id = store
        .create_open_buy(
            &cid_buy,
            "9001",
            1327.86,
            0.031,
            "tf5m:spring_hooke_45_-0.5_0.6",
        )
        .expect("create_open_buy");
    let sum1 = store.summary(1330.0).unwrap();
    assert_eq!(sum1.open_buy_orders, 1);
    assert!((sum1.bot_pending_buy_qty - 0.031).abs() < 1e-9);

    store
        .mark_buy_filled(lot_id, 0.031, 1327.86, 0.0082)
        .expect("mark_buy_filled");
    let sum2 = store.summary(1340.0).unwrap();
    assert_eq!(sum2.holding_lots, 1);
    assert!((sum2.bot_open_qty - 0.031).abs() < 1e-9);

    let cid_tp = store
        .next_client_id(
            &format!("TP{lot_id}"),
            "tf5m:spring_hooke_45_-0.5_0.6",
            Some(Decimal::from_str("1345.00").unwrap()),
        )
        .expect("cid_tp");
    assert!(cid_tp.starts_with("Z1B218_B206_X1345_2_TP"));
    store
        .attach_tp_order(lot_id, &cid_tp, "9002", 1345.00)
        .expect("attach_tp_order");
    assert_eq!(store.summary(1340.0).unwrap().open_tp_orders, 1);

    let realized = store
        .mark_tp_filled(lot_id, 0.031, 1345.00, 0.0083)
        .expect("mark_tp_filled");
    let expected_realized = (1345.00 - 1327.86) * 0.031 - 0.0082 - 0.0083;
    assert!((realized - expected_realized).abs() < 1e-6);

    let sum3 = store.summary(1345.0).unwrap();
    assert_eq!(sum3.closed_trades, 1);
    assert_eq!(sum3.open_tp_orders, 0);
    assert!((sum3.bot_realized_cashflow - expected_realized).abs() < 1e-4);

    // 4. Trade ID idempotency
    let trade = SeenTradeInput {
        trade_id: "TR-1001".into(),
        order_id: "9002".into(),
        client_order_id: cid_tp.clone(),
        lot_id,
        side: "SELL".into(),
        qty: 0.031,
        price: 1345.0,
        quote_qty: 41.695,
        commission: 0.0083,
        realized_pnl: realized,
        is_maker: true,
        trade_time_ms: 1_796_200_100_000,
    };
    assert!(store.record_seen_trade(&trade).unwrap());
    assert!(!store.record_seen_trade(&trade).unwrap());

    // 5. Append-only audit events & crash recovery reopen
    store
        .append_audit_event(
            "SHADOW",
            "RISK_EVAL",
            &cid_buy,
            "ETHUSDC",
            "APPROVED",
            "all invariants passed",
            r#"{"qty":"0.031"}"#,
        )
        .unwrap();
    drop(store);

    let reopened = LedgerStore::open(&db_path, "Z1B218").expect("reopen WAL store");
    assert_eq!(
        reopened
            .list_lots(Some(&[LotStatus::Closed]))
            .unwrap()
            .len(),
        1
    );
    assert_eq!(reopened.recent_audit_events(10).unwrap().len(), 1);
    assert!((reopened.get_capital_base_usdc().unwrap() - 2600.0).abs() < 1e-9);

    // 6. Read-only online backup sync clones full history to a separate shadow/paper DB
    let shadow_path = dir.path().join("shadow_mirror.db");
    let shadow_store = LedgerStore::open(&shadow_path, "Z1B218").expect("open shadow store");
    assert_eq!(shadow_store.lot_count().unwrap(), 0);
    assert!(shadow_store.sync_from_readonly_source(&db_path).unwrap());
    assert_eq!(shadow_store.lot_count().unwrap(), 1);
    assert!((shadow_store.get_capital_base_usdc().unwrap() - 2600.0).abs() < 1e-9);
    // Self-sync guard must safely no-op
    assert!(!shadow_store
        .sync_from_readonly_source(&shadow_path)
        .unwrap());
}

#[test]
#[ignore = "reads temp copy of live data/live_z1/state.db supplied via Z1_PARITY_DB_COPY"]
fn live_db_copy_parity_summary_prints_json() {
    let db_path = std::env::var("Z1_PARITY_DB_COPY").expect("Z1_PARITY_DB_COPY env var required");
    let store = LedgerStore::open(&db_path, "Z1B218").expect("open backup copy");
    let summary = store.summary(1430.0).expect("summary");
    let cap = store.get_capital_base_usdc().expect("capital base");
    let out = serde_json::json!({
        "capital_base_usdc": cap,
        "summary": summary,
    });
    println!("RUST_LIVE_DB_PARITY={out}");
}
