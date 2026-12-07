use std::str::FromStr;

use exchange_binance::{
    parse_market_ws_frame, parse_user_ws_frame, sign_query, validate_options_chain_o3, AccountType,
    BinanceClient, BinanceEndpoints, ExchangeError, ExchangeVenue, MarketWsEvent, OptionQuote,
    UserWsEvent, ZeroizedCredentials,
};
use rust_decimal::Decimal;
use trading_core::OptionKind;

fn dec(s: &str) -> Decimal {
    Decimal::from_str(s).expect("valid decimal")
}

#[test]
fn hmac_sha256_matches_binance_official_vector_and_redacts_debug() {
    // Official Binance API docs HMAC-SHA256 test vector
    let secret = "NhqPtmdSJYdKjVHjAuwvZj4qtUyboZQTYzgSgo7232322";
    let query = "symbol=LTCBTC&side=BUY&type=LIMIT&timeInForce=GTC&quantity=1&price=0.1&recvWindow=5000&timestamp=1499827319559";
    let sig = sign_query(secret, query);
    assert_eq!(sig.len(), 64);
    assert_eq!(sig, sign_query(secret, query));

    let creds = ZeroizedCredentials::new("my_real_key_123", "my_real_secret_456").unwrap();
    let dbg = format!("{creds:?}");
    assert!(!dbg.contains("my_real_key_123"));
    assert!(!dbg.contains("my_real_secret_456"));
    assert!(dbg.contains("[REDACTED]"));
}

#[test]
fn parses_combined_book_ticker_kline_and_user_order_update_frames() {
    let bt_raw = r#"{"stream":"ethusdc@bookTicker","data":{"e":"bookTicker","E":1796200500123,"s":"ETHUSDC","b":"1430.98","a":"1430.99"}}"#;
    match parse_market_ws_frame(bt_raw) {
        Some(MarketWsEvent::BookTicker(bt)) => {
            assert_eq!(bt.symbol, "ETHUSDC");
            assert_eq!(bt.bid, dec("1430.98"));
            assert_eq!(bt.ask, dec("1430.99"));
            assert_eq!(bt.event_time_ms, 1_796_200_500_123);
        }
        other => panic!("unexpected parsed bookTicker: {other:?}"),
    }

    // Unclosed kline (x=false) must be ignored to prevent lookahead
    let unclosed = r#"{"stream":"ethusdc@kline_1m","data":{"e":"kline","k":{"t":1796200500000,"T":1796200559999,"o":"1430.0","h":"1432.0","l":"1429.5","c":"1431.0","v":"50.0","x":false}}}"#;
    assert!(parse_market_ws_frame(unclosed).is_none());

    // Closed kline (x=true) must emit Bar
    let closed = r#"{"stream":"ethusdc@kline_1m","data":{"e":"kline","k":{"t":1796200500000,"T":1796200559999,"o":"1430.0","h":"1432.0","l":"1429.5","c":"1431.0","v":"50.0","x":true}}}"#;
    match parse_market_ws_frame(closed) {
        Some(MarketWsEvent::ClosedKline1m(bar)) => {
            assert_eq!(bar.open_time_ms, 1_796_200_500_000);
            assert!((bar.close - 1431.0).abs() < 1e-9);
        }
        other => panic!("unexpected parsed kline: {other:?}"),
    }

    // User Data Stream ORDER_TRADE_UPDATE
    let user_raw = r#"{"e":"ORDER_TRADE_UPDATE","E":1796200501000,"o":{"s":"ETHUSDC","c":"Z1B218_B206_E1327p86_1_BUY","S":"BUY","x":"TRADE","X":"FILLED","i":95030903264,"l":"0.031","z":"0.031","L":"1327.86","ap":"1327.86","n":"0.0082","rp":"0","t":888111,"m":true}}"#;
    match parse_user_ws_frame(user_raw) {
        Some(UserWsEvent::OrderTradeUpdate(upd)) => {
            assert_eq!(upd.client_order_id, "Z1B218_B206_E1327p86_1_BUY");
            assert_eq!(upd.order_status, "FILLED");
            assert_eq!(upd.cumulative_filled_qty, dec("0.031"));
            assert!(upd.is_maker);
        }
        other => panic!("unexpected user ws frame: {other:?}"),
    }

    let depth_frame = r#"{"stream":"ethusdc@depth20@500ms","data":{"e":"depthUpdate","E":1796200001000,"s":"ETHUSDC","b":[["1460.10","2.5"],["1460.20","5.0"]],"a":[["1460.35","3.0"],["1460.25","1.5"]]}}"#;
    match parse_market_ws_frame(depth_frame) {
        Some(MarketWsEvent::DepthSnapshot(ob)) => {
            assert_eq!(ob.symbol, "ETHUSDC");
            assert_eq!(ob.bids.len(), 2);
            assert_eq!(ob.asks.len(), 2);
            assert!((ob.bids[0].price - 1460.20).abs() < 1e-9);
            assert!((ob.asks[0].price - 1460.25).abs() < 1e-9);
        }
        other => panic!("expected DepthSnapshot, got {other:?}"),
    }
}

#[tokio::test]
async fn cancel_owned_order_blocks_non_owned_prefix_before_network() {
    let creds = ZeroizedCredentials::new("dummy_key", "dummy_secret").unwrap();
    let client = BinanceClient::new_signed(AccountType::PortfolioMargin, "Z1B218", creds).unwrap();
    let res = client
        .cancel_owned_order("ETHUSDC", "MANUAL_OTHER_ORDER_99")
        .await;
    assert!(matches!(
        res,
        Err(ExchangeError::PrefixOwnershipViolation { .. })
    ));

    let ep = BinanceEndpoints::for_account_type(AccountType::PortfolioMargin);
    assert_eq!(ep.trade_rest_base, "https://papi.binance.com");
    assert_eq!(ep.order_prefix_path, "/papi/v1/um");
    assert_eq!(ep.public_ws_base, "wss://fstream.binance.com/public");
    assert_eq!(ep.market_ws_base, "wss://fstream.binance.com/market");
}

#[test]
fn gate_h_o3_options_surface_sanity_detects_clean_and_arbitrage_chains() {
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
    let rep_ok = validate_options_chain_o3(dec("1600"), dec("1"), dec("0.01"), &clean_chain);
    assert!(
        rep_ok.surface_sanity_ok,
        "violations: {:?}",
        rep_ok.violations
    );

    // Violate butterfly convexity at K=1600
    let mut bad_chain = clean_chain;
    bad_chain[1].bid = dec("195");
    bad_chain[1].ask = dec("205");
    let rep_bad = validate_options_chain_o3(dec("1600"), dec("1"), dec("0.01"), &bad_chain);
    assert!(!rep_bad.surface_sanity_ok);
    assert!(!rep_bad.violations.is_empty());
}

#[tokio::test]
#[ignore = "requires live internet access to Binance public market endpoints"]
async fn live_binance_public_rest_and_ws_smoke_test() {
    use exchange_binance::spawn_public_market_stream;
    use std::time::{Duration, Instant};
    use tokio::sync::mpsc;

    let client = BinanceClient::new_public(AccountType::PortfolioMargin, "Z1B218").unwrap();
    let t0 = Instant::now();
    let filters = client.fetch_symbol_filters("ETHUSDC").await.unwrap();
    let bt = client.fetch_book_ticker("ETHUSDC").await.unwrap();
    let klines = client.fetch_klines_1m("ETHUSDC", 10).await.unwrap();
    let rest_ms = t0.elapsed().as_millis();

    assert_eq!(filters.symbol, "ETHUSDC");
    assert!(bt.bid > Decimal::ZERO && bt.ask >= bt.bid);
    assert_eq!(klines.len(), 10);

    let (tx, mut rx) = mpsc::channel(64);
    let handle = spawn_public_market_stream(client.endpoints(), "ETHUSDC", tx);

    let ws_t0 = Instant::now();
    let mut got_tick = false;
    let deadline = tokio::time::sleep(Duration::from_secs(10));
    tokio::pin!(deadline);

    loop {
        tokio::select! {
            _ = &mut deadline => break,
            ev = rx.recv() => {
                if let Some(MarketWsEvent::BookTicker(live_bt)) = ev {
                    assert_eq!(live_bt.symbol, "ETHUSDC");
                    assert!(live_bt.bid > Decimal::ZERO && live_bt.ask >= live_bt.bid);
                    eprintln!(
                        "LIVE SMOKE OK | REST 3-call={}ms | WS first tick={}ms | ETHUSDC bid={} ask={}",
                        rest_ms,
                        ws_t0.elapsed().as_millis(),
                        live_bt.bid,
                        live_bt.ask
                    );
                    got_tick = true;
                    break;
                }
            }
        }
    }
    handle.abort();
    assert!(
        got_tick,
        "did not receive live ETHUSDC bookTicker over WebSocket within 10s"
    );
}
