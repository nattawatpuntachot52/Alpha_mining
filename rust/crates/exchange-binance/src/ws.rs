//! Real-time Binance Futures WebSocket Market & User Data Stream parsers and auto-reconnect task.

use std::str::FromStr;
use std::sync::Arc;
use std::time::Duration;

use futures_util::{SinkExt, StreamExt};
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use tokio::sync::mpsc;
use tokio_tungstenite::{connect_async, tungstenite::Message};
use tracing::{info, warn};
use trading_core::Bar;

use crate::client::{BinanceClient, BinanceEndpoints};
use crate::venue::{BookTicker, OrderBookLevel, OrderBookSnapshot};

#[derive(Debug, Clone, PartialEq)]
pub enum MarketWsEvent {
    BookTicker(BookTicker),
    ClosedKline1m(Bar),
    DepthSnapshot(OrderBookSnapshot),
    Connected { url: String },
    Disconnected { reason: String },
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct OrderTradeUpdate {
    pub symbol: String,
    pub client_order_id: String,
    pub order_id: String,
    pub side: String,
    pub execution_type: String,
    pub order_status: String,
    pub last_filled_qty: Decimal,
    pub cumulative_filled_qty: Decimal,
    pub last_filled_price: Decimal,
    pub avg_price: Decimal,
    pub commission: Decimal,
    pub realized_profit: Decimal,
    pub trade_id: String,
    pub is_maker: bool,
    pub event_time_ms: i64,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub enum UserWsEvent {
    OrderTradeUpdate(Box<OrderTradeUpdate>),
    ListenKeyExpired,
    Connected,
    Disconnected { reason: String },
}

fn dec(v: Option<&Value>) -> Decimal {
    match v {
        Some(Value::String(s)) => Decimal::from_str(s.trim()).unwrap_or(Decimal::ZERO),
        Some(Value::Number(n)) => Decimal::from_str(&n.to_string()).unwrap_or(Decimal::ZERO),
        _ => Decimal::ZERO,
    }
}

fn num_f64(v: Option<&Value>) -> f64 {
    match v {
        Some(Value::Number(n)) => n.as_f64().unwrap_or(0.0),
        Some(Value::String(s)) => s.parse::<f64>().unwrap_or(0.0),
        _ => 0.0,
    }
}

/// Parse a Binance combined stream (`<sym>@bookTicker` / `<sym>@kline_1m`) JSON text frame.
#[must_use]
pub fn parse_market_ws_frame(raw: &str) -> Option<MarketWsEvent> {
    let root: Value = serde_json::from_str(raw).ok()?;
    let data = root.get("data").unwrap_or(&root);
    let event_type = data.get("e").and_then(Value::as_str).unwrap_or("");

    if event_type == "bookTicker"
        || (event_type != "depthUpdate"
            && data.get("b").and_then(Value::as_str).is_some()
            && data.get("a").and_then(Value::as_str).is_some()
            && data.get("k").is_none())
    {
        let symbol = data.get("s").and_then(Value::as_str)?.to_string();
        let bid = dec(data.get("b"));
        let ask = dec(data.get("a"));
        let ts = data
            .get("E")
            .or_else(|| data.get("T"))
            .and_then(Value::as_i64)
            .unwrap_or(0);
        if bid > Decimal::ZERO && ask > Decimal::ZERO {
            return Some(MarketWsEvent::BookTicker(BookTicker {
                symbol,
                bid,
                ask,
                event_time_ms: ts,
            }));
        }
    }

    if event_type == "kline" {
        let k = data.get("k")?;
        let is_closed = k.get("x").and_then(Value::as_bool).unwrap_or(false);
        if is_closed {
            return Some(MarketWsEvent::ClosedKline1m(Bar {
                open_time_ms: k.get("t").and_then(Value::as_i64).unwrap_or(0),
                open: num_f64(k.get("o")),
                high: num_f64(k.get("h")),
                low: num_f64(k.get("l")),
                close: num_f64(k.get("c")),
                volume: num_f64(k.get("v")),
                close_time_ms: k.get("T").and_then(Value::as_i64).unwrap_or(0),
            }));
        }
    }

    if event_type == "depthUpdate"
        || (data.get("b").and_then(Value::as_array).is_some()
            && data.get("a").and_then(Value::as_array).is_some())
        || (data.get("bids").and_then(Value::as_array).is_some()
            && data.get("asks").and_then(Value::as_array).is_some())
    {
        let parse_side = |key_a: &str, key_b: &str| -> Vec<OrderBookLevel> {
            let arr = data
                .get(key_a)
                .or_else(|| data.get(key_b))
                .and_then(Value::as_array);
            let Some(rows) = arr else {
                return Vec::new();
            };
            rows.iter()
                .filter_map(|row| {
                    let pair = row.as_array()?;
                    if pair.len() < 2 {
                        return None;
                    }
                    let price = num_f64(pair.first());
                    let qty = num_f64(pair.get(1));
                    if price > 0.0 && qty > 0.0 {
                        Some(OrderBookLevel { price, qty })
                    } else {
                        None
                    }
                })
                .take(25)
                .collect()
        };
        let mut bids = parse_side("b", "bids");
        let mut asks = parse_side("a", "asks");
        if !bids.is_empty() || !asks.is_empty() {
            bids.sort_by(|x, y| y.price.total_cmp(&x.price));
            asks.sort_by(|x, y| x.price.total_cmp(&y.price));
            let symbol = data
                .get("s")
                .and_then(Value::as_str)
                .unwrap_or("")
                .to_string();
            let event_time_ms = data
                .get("E")
                .or_else(|| data.get("T"))
                .and_then(Value::as_i64)
                .unwrap_or(0);
            return Some(MarketWsEvent::DepthSnapshot(OrderBookSnapshot {
                symbol,
                event_time_ms,
                bids,
                asks,
            }));
        }
    }

    None
}

/// Parse a Binance Futures / Portfolio Margin User Data Stream frame (`ORDER_TRADE_UPDATE`).
#[must_use]
pub fn parse_user_ws_frame(raw: &str) -> Option<UserWsEvent> {
    let root: Value = serde_json::from_str(raw).ok()?;
    let event_type = root.get("e").and_then(Value::as_str)?;
    if event_type == "listenKeyExpired" {
        return Some(UserWsEvent::ListenKeyExpired);
    }
    if event_type == "ORDER_TRADE_UPDATE" {
        let o = root.get("o")?;
        let order_id = match o.get("i") {
            Some(Value::Number(n)) => n.to_string(),
            Some(Value::String(s)) => s.clone(),
            _ => String::new(),
        };
        let trade_id = match o.get("t") {
            Some(Value::Number(n)) => n.to_string(),
            Some(Value::String(s)) => s.clone(),
            _ => String::new(),
        };
        return Some(UserWsEvent::OrderTradeUpdate(Box::new(OrderTradeUpdate {
            symbol: o.get("s").and_then(Value::as_str).unwrap_or("").to_string(),
            client_order_id: o.get("c").and_then(Value::as_str).unwrap_or("").to_string(),
            order_id,
            side: o.get("S").and_then(Value::as_str).unwrap_or("").to_string(),
            execution_type: o.get("x").and_then(Value::as_str).unwrap_or("").to_string(),
            order_status: o.get("X").and_then(Value::as_str).unwrap_or("").to_string(),
            last_filled_qty: dec(o.get("l")),
            cumulative_filled_qty: dec(o.get("z")),
            last_filled_price: dec(o.get("L")),
            avg_price: dec(o.get("ap")),
            commission: dec(o.get("n")),
            realized_profit: dec(o.get("rp")),
            trade_id,
            is_maker: o.get("m").and_then(Value::as_bool).unwrap_or(false),
            event_time_ms: root.get("E").and_then(Value::as_i64).unwrap_or(0),
        })));
    }
    None
}

async fn run_market_ws_loop(ws_url: String, tx: mpsc::Sender<MarketWsEvent>) {
    let mut backoff_ms = 500u64;
    loop {
        match connect_async(&ws_url).await {
            Ok((mut ws_stream, _)) => {
                backoff_ms = 500;
                info!(url = %ws_url, "Binance market WebSocket connected");
                if tx
                    .send(MarketWsEvent::Connected {
                        url: ws_url.clone(),
                    })
                    .await
                    .is_err()
                {
                    break;
                }
                while let Some(msg_res) = ws_stream.next().await {
                    match msg_res {
                        Ok(Message::Text(txt)) => {
                            if let Some(ev) = parse_market_ws_frame(&txt) {
                                if tx.send(ev).await.is_err() {
                                    return;
                                }
                            }
                        }
                        Ok(Message::Ping(payload)) => {
                            if let Err(err) = ws_stream.send(Message::Pong(payload)).await {
                                let reason = format!("{ws_url}: pong error: {err}");
                                warn!("{reason}");
                                let _ = tx.send(MarketWsEvent::Disconnected { reason }).await;
                                break;
                            }
                        }
                        Ok(Message::Close(frame)) => {
                            let reason = format!("{ws_url}: server closed: {frame:?}");
                            warn!("{reason}");
                            let _ = tx.send(MarketWsEvent::Disconnected { reason }).await;
                            break;
                        }
                        Ok(_) => {}
                        Err(err) => {
                            let reason = format!("{ws_url}: ws read error: {err}");
                            warn!("{reason}");
                            let _ = tx.send(MarketWsEvent::Disconnected { reason }).await;
                            break;
                        }
                    }
                }
            }
            Err(err) => {
                let reason = format!("{ws_url}: ws connect error: {err}");
                warn!("{reason}");
                if tx
                    .send(MarketWsEvent::Disconnected { reason })
                    .await
                    .is_err()
                {
                    break;
                }
            }
        }
        tokio::time::sleep(Duration::from_millis(backoff_ms)).await;
        backoff_ms = (backoff_ms * 2).min(15_000);
    }
}

/// Spawn resilient auto-reconnecting Tokio WebSocket streams for `<sym>@bookTicker` (public)
/// and `<sym>@kline_1m` (market). Binance Futures splits orderbook streams (`/public`) and
/// kline/trade streams (`/market`), so running both sockets guarantees zero dropped kline bars.
pub fn spawn_public_market_stream(
    endpoints: &BinanceEndpoints,
    symbol: &str,
    tx: mpsc::Sender<MarketWsEvent>,
) -> tokio::task::JoinHandle<()> {
    let sym_lower = symbol.trim().to_ascii_lowercase();
    let book_url = format!(
        "{}/stream?streams={sym_lower}@bookTicker",
        endpoints.public_ws_base
    );
    let kline_url = format!(
        "{}/stream?streams={sym_lower}@kline_1m",
        endpoints.market_ws_base
    );
    let depth_url = format!(
        "{}/stream?streams={sym_lower}@depth20@500ms",
        endpoints.public_ws_base
    );

    tokio::spawn(async move {
        let book_task = tokio::spawn(run_market_ws_loop(book_url, tx.clone()));
        let kline_task = tokio::spawn(run_market_ws_loop(kline_url, tx.clone()));
        let depth_task = tokio::spawn(run_market_ws_loop(depth_url, tx));
        let _ = tokio::join!(book_task, kline_task, depth_task);
    })
}

/// Spawn a resilient auto-reconnecting Binance User Data Stream (`ORDER_TRADE_UPDATE`)
/// with automatic `listenKey` creation, 30-minute keepalive, and explicit Pong replies.
pub fn spawn_user_data_stream(
    client: Arc<BinanceClient>,
    tx: mpsc::Sender<UserWsEvent>,
) -> tokio::task::JoinHandle<()> {
    tokio::spawn(async move {
        let mut backoff_ms = 1_000u64;
        loop {
            let listen_key = match client.create_listen_key().await {
                Ok(k) => k,
                Err(err) => {
                    let reason = format!("listenKey creation failed: {err}");
                    warn!("{reason}");
                    if tx.send(UserWsEvent::Disconnected { reason }).await.is_err() {
                        break;
                    }
                    tokio::time::sleep(Duration::from_millis(backoff_ms)).await;
                    backoff_ms = (backoff_ms * 2).min(30_000);
                    continue;
                }
            };
            let ws_url = format!("{}/{listen_key}", client.endpoints().user_ws_base);
            match connect_async(&ws_url).await {
                Ok((mut ws_stream, _)) => {
                    backoff_ms = 1_000;
                    info!(
                        account_type = client.account_type().as_str(),
                        "Binance User Data Stream connected"
                    );
                    if tx.send(UserWsEvent::Connected).await.is_err() {
                        let _ = client.close_listen_key().await;
                        break;
                    }
                    let mut keepalive = tokio::time::interval(Duration::from_secs(30 * 60));
                    keepalive.tick().await; // consume immediate initial tick
                    loop {
                        tokio::select! {
                            _ = keepalive.tick() => {
                                if let Err(err) = client.keepalive_listen_key().await {
                                    warn!("listenKey keepalive failed: {err}; reconnecting user WS");
                                    break;
                                }
                            }
                            msg_opt = ws_stream.next() => {
                                match msg_opt {
                                    Some(Ok(Message::Text(txt))) => {
                                        if let Some(ev) = parse_user_ws_frame(&txt) {
                                            let expired = matches!(ev, UserWsEvent::ListenKeyExpired);
                                            if tx.send(ev).await.is_err() {
                                                let _ = client.close_listen_key().await;
                                                return;
                                            }
                                            if expired {
                                                warn!("listenKey expired; rotating user WS");
                                                break;
                                            }
                                        }
                                    }
                                    Some(Ok(Message::Ping(p))) => {
                                        if ws_stream.send(Message::Pong(p)).await.is_err() {
                                            break;
                                        }
                                    }
                                    Some(Ok(Message::Close(frame))) => {
                                        let reason = format!("user WS closed: {frame:?}");
                                        warn!("{reason}");
                                        let _ = tx.send(UserWsEvent::Disconnected { reason }).await;
                                        break;
                                    }
                                    Some(Ok(_)) => {}
                                    Some(Err(err)) => {
                                        let reason = format!("user WS read error: {err}");
                                        warn!("{reason}");
                                        let _ = tx.send(UserWsEvent::Disconnected { reason }).await;
                                        break;
                                    }
                                    None => {
                                        let _ = tx.send(UserWsEvent::Disconnected {
                                            reason: "user WS stream ended".into(),
                                        }).await;
                                        break;
                                    }
                                }
                            }
                        }
                    }
                }
                Err(err) => {
                    let reason = format!("user WS connect failed: {err}");
                    warn!("{reason}");
                    if tx.send(UserWsEvent::Disconnected { reason }).await.is_err() {
                        break;
                    }
                }
            }
            tokio::time::sleep(Duration::from_millis(backoff_ms)).await;
            backoff_ms = (backoff_ms * 2).min(30_000);
        }
    })
}
