use std::str::FromStr;
use std::sync::{Arc, Mutex};

use axum::body::Bytes;
use axum::extract::{DefaultBodyLimit, Query, State};
use axum::http::{header, HeaderMap, HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use axum::routing::{get, post};
use axum::{Json, Router};
use chrono::{SecondsFormat, Utc};
use exchange_binance::{
    spawn_user_data_stream, AccountSummary, AccountType, BinanceClient, ExchangeOrder, UserWsEvent,
    ZeroizedCredentials,
};
use ledger_store::LotStatus;
use rand::RngCore;
use risk_gate::KillSwitchState;
use rust_decimal::prelude::ToPrimitive;
use rust_decimal::Decimal;
use serde::Deserialize;
use serde_json::{json, Value};
use subtle::ConstantTimeEq;
use tokio::sync::{mpsc, Semaphore};
use tracing::warn;
use trading_core::TpMode;

use crate::dispatcher::{
    cancel_all_owned_with_venue, handle_live_user_ws_event, reconcile_with_venue,
};
use crate::doc_rag::DocumentRagStore;
use crate::engine::Z1RuntimeEngine;
use crate::katherine_chat::{
    build_portfolio_pulse, check_ollama_status, run_katherine_chat_turn_with_context,
    KatherineChatError, KatherineChatRequest, KatherineOllamaConfig,
};
use crate::options_gate::{evaluate_gate_h_options_cycle, GateHOptionsInput};
use crate::ovca_brain::OvcaBrainBridge;

const WARROOM_HTML_TEMPLATE: &str = include_str!("../assets/warroom_ui.html");
const KATHERINE_CHAT_HTML_TEMPLATE: &str = include_str!("../assets/katherine_chat.html");
const CSRF_PLACEHOLDER: &str = "__Z1_CSRF_TOKEN__";
const MAX_BODY_BYTES: usize = 64 * 1024;
const MAX_KATHERINE_CHAT_BODY_BYTES: usize = 3 * 1024 * 1024;
const MAX_KATHERINE_DOC_BODY_BYTES: usize = 512 * 1024;

pub struct AppState {
    pub engine: Mutex<Z1RuntimeEngine>,
    pub csrf_token: String,
    pub account_type: Mutex<AccountType>,
    pub signed_client: Mutex<Option<Arc<BinanceClient>>>,
    pub session_started_utc: Mutex<String>,
    pub cached_account: Mutex<Option<AccountSummary>>,
    pub cached_open_orders: Mutex<Vec<ExchangeOrder>>,
    user_ws_handle: Mutex<Option<tokio::task::JoinHandle<()>>>,
    pub katherine_chat_gate: Arc<Semaphore>,
    pub ovca_brain: Arc<OvcaBrainBridge>,
    pub rag_store: Arc<DocumentRagStore>,
}

impl AppState {
    #[must_use]
    pub fn new(engine: Z1RuntimeEngine) -> Arc<Self> {
        Self::new_with_account_type(engine, AccountType::PortfolioMargin)
    }

    #[must_use]
    pub fn new_with_account_type(engine: Z1RuntimeEngine, account_type: AccountType) -> Arc<Self> {
        Self::new_with_account_type_and_brain(
            engine,
            account_type,
            Arc::new(OvcaBrainBridge::from_env()),
        )
    }

    #[must_use]
    pub fn new_with_account_type_and_brain(
        engine: Z1RuntimeEngine,
        account_type: AccountType,
        ovca_brain: Arc<OvcaBrainBridge>,
    ) -> Arc<Self> {
        let mut bytes = [0u8; 24];
        rand::rngs::OsRng.fill_bytes(&mut bytes);
        let csrf_token = hex::encode(bytes);
        Arc::new(Self {
            engine: Mutex::new(engine),
            csrf_token,
            account_type: Mutex::new(account_type),
            signed_client: Mutex::new(None),
            session_started_utc: Mutex::new(String::new()),
            cached_account: Mutex::new(None),
            cached_open_orders: Mutex::new(Vec::new()),
            user_ws_handle: Mutex::new(None),
            katherine_chat_gate: Arc::new(Semaphore::new(1)),
            ovca_brain,
            rag_store: Arc::new(DocumentRagStore::new()),
        })
    }

    pub fn update_exchange_cache(
        &self,
        account: Option<AccountSummary>,
        open_orders: Vec<ExchangeOrder>,
    ) {
        if let Some(acct) = account {
            *self.cached_account.lock().expect("acct cache mutex") = Some(acct);
        }
        *self.cached_open_orders.lock().expect("orders cache mutex") = open_orders;
    }

    fn verify_post_security(&self, headers: &HeaderMap) -> Result<(), (StatusCode, Json<Value>)> {
        let host = headers
            .get(header::HOST)
            .and_then(|v| v.to_str().ok())
            .unwrap_or("")
            .trim()
            .to_ascii_lowercase();
        if let Some(origin) = headers.get(header::ORIGIN).and_then(|v| v.to_str().ok()) {
            let origin_host = origin
                .trim()
                .strip_prefix("http://")
                .or_else(|| origin.trim().strip_prefix("https://"))
                .unwrap_or("")
                .split('/')
                .next()
                .unwrap_or("")
                .to_ascii_lowercase();
            if host.is_empty() || origin_host != host {
                return Err((
                    StatusCode::FORBIDDEN,
                    Json(json!({"error": "Cross-origin POST request rejected"})),
                ));
            }
        }
        let provided = headers
            .get("X-Z1-CSRF")
            .and_then(|v| v.to_str().ok())
            .unwrap_or("")
            .trim();
        let valid = provided.len() == self.csrf_token.len()
            && bool::from(provided.as_bytes().ct_eq(self.csrf_token.as_bytes()));
        if !valid {
            return Err((
                StatusCode::FORBIDDEN,
                Json(json!({"error": "Invalid or missing X-Z1-CSRF token"})),
            ));
        }
        Ok(())
    }

    fn snapshot_json(&self) -> Value {
        let eng = self.engine.lock().expect("engine mutex");
        let logged_in = self.signed_client.lock().expect("client mutex").is_some();
        let acct_type = *self.account_type.lock().expect("acct mutex");
        let session_started = self.session_started_utc.lock().expect("sess mutex").clone();
        let cached_acct = self
            .cached_account
            .lock()
            .expect("acct cache mutex")
            .clone();
        let cached_orders = self
            .cached_open_orders
            .lock()
            .expect("orders cache mutex")
            .clone();

        let ref_px = eng.telemetry.mark_price;
        let max_open_f = eng.config.effective_max_open_qty().to_f64().unwrap_or(0.20);
        let zone_low_f = eng.config.zone_low.to_f64().unwrap_or(1000.0);
        let zone_high_f = eng.config.zone_high.to_f64().unwrap_or(2000.0);

        let summary = eng.ledger.summary(ref_px).ok();
        let analytics = eng
            .ledger
            .analytics(ref_px, max_open_f, zone_low_f, zone_high_f, 20.0)
            .ok();
        let lots = eng.ledger.list_snapshot_lots(250).unwrap_or_default();
        let matched_trades = eng.ledger.list_matched_trades(120).unwrap_or_default();
        let events = eng.ledger.recent_events(60).unwrap_or_default();
        let audits = eng.ledger.recent_audit_events(40).unwrap_or_default();
        let shadow_readonly = !eng.config.mode.sends_live_orders();

        let mut merged_events: Vec<Value> = events
            .iter()
            .filter_map(|ev| serde_json::to_value(ev).ok())
            .collect();
        if shadow_readonly {
            for a in audits.iter().take(25) {
                merged_events.push(json!({
                    "ts_utc": a.ts_utc,
                    "level": if a.decision.contains("REJECT") || a.event_type.contains("KILL") { "WARN" } else { "INFO" },
                    "code": a.event_type,
                    "message": format!("{} · {} ({})", a.client_order_id, a.decision, a.payload_json),
                }));
            }
            merged_events.sort_by(|a, b| {
                let ta = a.get("ts_utc").and_then(Value::as_str).unwrap_or("");
                let tb = b.get("ts_utc").and_then(Value::as_str).unwrap_or("");
                tb.cmp(ta)
            });
            merged_events.truncate(60);
        }

        let account_json = match cached_acct {
            Some(a) => json!({
                "account_type": a.account_type,
                "status": "NORMAL",
                "equity": a.equity_usd.to_f64().unwrap_or(0.0),
                "wallet_balance": a.wallet_balance_usd.to_f64().unwrap_or(0.0),
                "available_balance": a.available_balance_usd.to_f64().unwrap_or(0.0),
                "uni_mmr": a.uni_mmr.to_f64().unwrap_or(0.0),
                "exchange_pos_qty": a.position_qty.to_f64().unwrap_or(0.0),
                "exchange_unrealized_pnl": a.unrealized_pnl_usd.to_f64().unwrap_or(0.0),
                "asset_unit": if acct_type == AccountType::PortfolioMargin { "USD / USDC" } else { "USDC" },
            }),
            None => json!({}),
        };

        let open_orders_json: Vec<Value> = cached_orders
            .iter()
            .map(|o| {
                json!({
                    "orderId": o.order_id,
                    "clientOrderId": o.client_order_id,
                    "symbol": o.symbol,
                    "side": o.side,
                    "status": o.status,
                    "price": o.price.to_f64().unwrap_or(0.0),
                    "origQty": o.orig_qty.to_f64().unwrap_or(0.0),
                    "executedQty": o.executed_qty.to_f64().unwrap_or(0.0),
                    "reduceOnly": o.reduce_only,
                })
            })
            .collect();

        json!({
            "logged_in": logged_in,
            "account_type": acct_type.as_str(),
            "session_started_utc": session_started,
            "runtime_engine": "rust-z1-runtime",
            "config": {
                "symbol": eng.config.symbol,
                "zone_high": eng.config.zone_high,
                "zone_low": eng.config.zone_low,
                "max_open_qty": eng.config.effective_max_open_qty(),
                "base_order_qty": eng.config.base_order_qty,
                "auto_min_notional": eng.config.auto_min_notional,
                "min_notional_usdc": eng.config.min_notional_usdc,
                "signal_spec": eng.config.signal_spec,
                "spacing_spec": eng.config.spacing_spec,
                "tp_mode": match eng.config.tp_mode { TpMode::NetDyn => "net_dyn", TpMode::Fixed => "fixed" },
                "tp_net_pct": eng.config.tp_net_pct,
                "tp_fee_buffer_pct": eng.config.tp_fee_buffer_pct,
                "time_in_force": eng.config.time_in_force,
                "client_prefix": eng.config.client_prefix,
                "poll_interval_sec": eng.config.poll_interval_sec,
                "account_refresh_sec": eng.config.account_refresh_sec,
            },
            "telemetry": {
                "running": eng.telemetry.running,
                "warmed_up": eng.telemetry.warmed_up,
                "position_mode": "ONE_WAY",
                "last_tick_utc": eng.telemetry.last_tick_utc,
                "last_bar_open_ms": eng.telemetry.last_bar_open_ms,
                "last_bar_open_utc": eng.telemetry.last_bar_open_utc,
                "last_price": eng.telemetry.last_price,
                "mark_price": eng.telemetry.mark_price,
                "best_bid": eng.telemetry.best_bid,
                "best_ask": eng.telemetry.best_ask,
                "signal_value": eng.telemetry.signal_value,
                "signal_label": eng.telemetry.signal_label,
                "spacing_pct": eng.telemetry.spacing_pct,
                "effective_tp_pct": eng.telemetry.effective_tp_pct,
                "next_order_qty": eng.telemetry.next_order_qty,
                "next_target_buy_price": eng.telemetry.next_target_buy_price,
                "entry_gate_reason": eng.telemetry.entry_gate_reason,
                "deferred_tp_count": 0,
                "fast_poll_ms": eng.telemetry.fast_poll_ms,
                "last_loop_ms": eng.telemetry.last_loop_ms,
                "last_order_send_ms": eng.telemetry.last_order_send_ms,
                "avg_order_send_ms": eng.telemetry.avg_order_send_ms,
                "last_order_cancel_ms": eng.telemetry.last_order_cancel_ms,
                "avg_order_cancel_ms": eng.telemetry.avg_order_cancel_ms,
                "last_error": eng.telemetry.last_error,
            },
            "rust_runtime": {
                "mode": eng.config.mode.as_str(),
                "shadow_readonly": shadow_readonly,
                "ws_connected": eng.telemetry.ws_connected,
                "ws_kline_connected": eng.telemetry.ws_kline_connected,
                "ws_depth_connected": eng.telemetry.ws_depth_connected,
                "user_ws_connected": eng.telemetry.user_ws_connected,
                "seed_source_db": eng.telemetry.seed_source_db,
                "last_db_sync_utc": eng.telemetry.last_db_sync_utc,
                "ws_events_total": eng.telemetry.ws_events_total,
                "closed_bars_ws": eng.telemetry.closed_bars_ws,
                "last_bar_open_utc": eng.telemetry.last_bar_open_utc,
                "kill_switch": eng.telemetry.kill_switch,
                "shadow_would_buy_count": eng.telemetry.shadow_would_buy_count,
                "shadow_would_tp_count": eng.telemetry.shadow_would_tp_count,
                "risk_rejections_count": eng.telemetry.risk_rejections_count,
                "audit_events": audits,
            },
            "account": account_json,
            "bot_ledger": summary,
            "analytics": analytics,
            "owned_open_orders": open_orders_json,
            "early_exit_lots": [],
            "lots": lots,
            "matched_trades": matched_trades,
            "events": merged_events,
        })
    }
}

fn with_security_headers(mut resp: Response, is_html: bool) -> Response {
    let h = resp.headers_mut();
    h.insert(header::CACHE_CONTROL, HeaderValue::from_static("no-store"));
    h.insert(
        header::X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    h.insert(header::X_FRAME_OPTIONS, HeaderValue::from_static("DENY"));
    h.insert(
        header::REFERRER_POLICY,
        HeaderValue::from_static("no-referrer"),
    );
    if is_html {
        h.insert(
            header::CONTENT_SECURITY_POLICY,
            HeaderValue::from_static(
                "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'",
            ),
        );
    }
    resp
}

async fn get_index(State(state): State<Arc<AppState>>) -> Response {
    let html = WARROOM_HTML_TEMPLATE.replace(CSRF_PLACEHOLDER, &state.csrf_token);
    let mut resp = (StatusCode::OK, html).into_response();
    resp.headers_mut().insert(
        header::CONTENT_TYPE,
        HeaderValue::from_static("text/html; charset=utf-8"),
    );
    with_security_headers(resp, true)
}

async fn get_health(State(state): State<Arc<AppState>>) -> Response {
    let eng = state.engine.lock().expect("engine mutex");
    let audit_count = eng
        .ledger
        .recent_audit_events(1000)
        .map(|v| v.len())
        .unwrap_or(0);
    let payload = json!({
        "ok": true,
        "engine": "rust-z1-runtime",
        "mode": eng.config.mode.as_str(),
        "symbol": eng.config.symbol,
        "running": eng.telemetry.running,
        "ws_connected": eng.telemetry.ws_connected,
        "ws_kline_connected": eng.telemetry.ws_kline_connected,
        "user_ws_connected": eng.telemetry.user_ws_connected,
        "ws_events_total": eng.telemetry.ws_events_total,
        "closed_bars_ws": eng.telemetry.closed_bars_ws,
        "best_bid": eng.telemetry.best_bid,
        "best_ask": eng.telemetry.best_ask,
        "signal_value": eng.telemetry.signal_value,
        "spacing_pct": eng.telemetry.spacing_pct,
        "kill_switch": eng.telemetry.kill_switch,
        "audit_count": audit_count,
    });
    with_security_headers((StatusCode::OK, Json(payload)).into_response(), false)
}

async fn get_state(State(state): State<Arc<AppState>>) -> Response {
    let snap = state.snapshot_json();
    with_security_headers((StatusCode::OK, Json(snap)).into_response(), false)
}

#[derive(Deserialize)]
struct CandlesQuery {
    tf: Option<String>,
    limit: Option<usize>,
}

async fn get_candles(
    State(state): State<Arc<AppState>>,
    Query(q): Query<CandlesQuery>,
) -> Response {
    let tf_str = q.tf.as_deref().unwrap_or("5m").trim().to_ascii_lowercase();
    let tf_min = match tf_str.as_str() {
        "1m" | "1" => 1,
        "15m" | "15" => 15,
        _ => 5,
    };
    let limit = q.limit.unwrap_or(180).clamp(20, 400);
    let payload = {
        let eng = state.engine.lock().expect("engine mutex");
        let bars = eng.aggregated_candles(tf_min, limit);
        let candles: Vec<Value> = bars
            .iter()
            .map(|b| {
                json!({
                    "t": b.open_time_ms,
                    "o": b.open,
                    "h": b.high,
                    "l": b.low,
                    "c": b.close,
                    "v": b.volume,
                })
            })
            .collect();
        let active_lots = eng
            .ledger
            .list_lots(Some(&[
                LotStatus::OpenBuy,
                LotStatus::Holding,
                LotStatus::OpenTp,
            ]))
            .unwrap_or_default();
        let pending_buys: Vec<Value> = active_lots
            .iter()
            .filter(|l| l.status == "OPEN_BUY")
            .map(|l| {
                json!({
                    "lot_id": l.lot_id,
                    "cid": l.client_buy_id,
                    "price": l.target_buy_price,
                    "qty": l.target_qty,
                })
            })
            .collect();
        let open_tps: Vec<Value> = active_lots
            .iter()
            .filter(|l| l.status == "OPEN_TP")
            .map(|l| {
                json!({
                    "lot_id": l.lot_id,
                    "cid": l.client_sell_id,
                    "entry_price": l.avg_entry_price,
                    "tp_price": l.tp_price,
                    "qty": (l.filled_buy_qty - l.filled_sell_qty).max(0.0),
                })
            })
            .collect();
        let holdings: Vec<Value> = active_lots
            .iter()
            .filter(|l| l.status == "HOLDING" || l.status == "OPEN_TP")
            .map(|l| {
                json!({
                    "lot_id": l.lot_id,
                    "entry_price": l.avg_entry_price,
                    "tp_price": l.tp_price,
                    "qty": (l.filled_buy_qty - l.filled_sell_qty).max(0.0),
                    "status": l.status,
                })
            })
            .collect();

        json!({
            "symbol": eng.config.symbol,
            "tf": format!("{tf_min}m"),
            "candles": candles,
            "live_price": eng.telemetry.mark_price,
            "best_bid": eng.telemetry.best_bid,
            "best_ask": eng.telemetry.best_ask,
            "next_target_buy_price": eng.telemetry.next_target_buy_price,
            "next_order_qty": eng.telemetry.next_order_qty,
            "zone_low": eng.config.zone_low,
            "zone_high": eng.config.zone_high,
            "signal_value": eng.telemetry.signal_value,
            "signal_label": eng.telemetry.signal_label,
            "spacing_pct": eng.telemetry.spacing_pct,
            "effective_tp_pct": eng.telemetry.effective_tp_pct,
            "pending_buys": pending_buys,
            "open_tps": open_tps,
            "holdings": holdings,
        })
    };
    with_security_headers((StatusCode::OK, Json(payload)).into_response(), false)
}

async fn get_orderbook(State(state): State<Arc<AppState>>) -> Response {
    let cached_orders = state
        .cached_open_orders
        .lock()
        .expect("orders cache mutex")
        .clone();
    let payload = {
        let eng = state.engine.lock().expect("engine mutex");
        let live_px = if eng.telemetry.mark_price > 0.0 {
            eng.telemetry.mark_price
        } else {
            eng.telemetry.last_price
        };
        let best_bid = if eng.telemetry.best_bid > 0.0 {
            eng.telemetry.best_bid
        } else {
            eng.order_book
                .bids
                .first()
                .map(|l| l.price)
                .unwrap_or(live_px)
        };
        let best_ask = if eng.telemetry.best_ask > 0.0 {
            eng.telemetry.best_ask
        } else {
            eng.order_book
                .asks
                .first()
                .map(|l| l.price)
                .unwrap_or(live_px)
        };
        let spread_usd = if best_bid > 0.0 && best_ask >= best_bid {
            best_ask - best_bid
        } else {
            0.0
        };
        let spread_bps = if best_bid > 0.0 {
            (spread_usd / best_bid) * 10_000.0
        } else {
            0.0
        };

        let active_lots = eng
            .ledger
            .list_lots(Some(&[
                LotStatus::OpenBuy,
                LotStatus::Holding,
                LotStatus::OpenTp,
            ]))
            .unwrap_or_default();

        let mut seen_sell_cids = std::collections::HashSet::<String>::new();
        let mut seen_buy_cids = std::collections::HashSet::<String>::new();

        let mut my_sell_orders: Vec<(f64, Value)> = Vec::new();
        let mut my_buy_orders: Vec<(f64, Value)> = Vec::new();
        let mut my_holdings: Vec<Value> = Vec::new();

        for l in &active_lots {
            let rem_qty = (l.filled_buy_qty - l.filled_sell_qty).max(0.0);
            if l.status == "OPEN_TP" && l.tp_price > 0.0 {
                if !l.client_sell_id.is_empty() {
                    seen_sell_cids.insert(l.client_sell_id.clone());
                }
                let q = if rem_qty > 0.0 { rem_qty } else { l.target_qty };
                let dist_pct = if live_px > 0.0 {
                    ((l.tp_price - live_px) / live_px) * 100.0
                } else {
                    0.0
                };
                my_sell_orders.push((
                    l.tp_price,
                    json!({
                        "lot_id": l.lot_id,
                        "cid": l.client_sell_id,
                        "price": l.tp_price,
                        "entry_price": l.avg_entry_price,
                        "qty": q,
                        "notional_usd": l.tp_price * q,
                        "dist_pct": dist_pct,
                        "status": l.status,
                        "source": "ledger",
                    }),
                ));
            } else if l.status == "OPEN_BUY" && l.target_buy_price > 0.0 {
                if !l.client_buy_id.is_empty() {
                    seen_buy_cids.insert(l.client_buy_id.clone());
                }
                let dist_pct = if live_px > 0.0 {
                    ((l.target_buy_price - live_px) / live_px) * 100.0
                } else {
                    0.0
                };
                my_buy_orders.push((
                    l.target_buy_price,
                    json!({
                        "lot_id": l.lot_id,
                        "cid": l.client_buy_id,
                        "price": l.target_buy_price,
                        "qty": l.target_qty,
                        "notional_usd": l.target_buy_price * l.target_qty,
                        "dist_pct": dist_pct,
                        "status": l.status,
                        "source": "ledger",
                    }),
                ));
            }
            if l.status == "HOLDING" || l.status == "OPEN_TP" {
                my_holdings.push(json!({
                    "lot_id": l.lot_id,
                    "entry_price": l.avg_entry_price,
                    "tp_price": l.tp_price,
                    "qty": rem_qty,
                    "status": l.status,
                }));
            }
        }

        for o in &cached_orders {
            let px = o.price.to_f64().unwrap_or(0.0);
            let qty = (o.orig_qty - o.executed_qty).to_f64().unwrap_or(0.0);
            if px <= 0.0 || qty <= 0.0 {
                continue;
            }
            let dist_pct = if live_px > 0.0 {
                ((px - live_px) / live_px) * 100.0
            } else {
                0.0
            };
            if o.side.eq_ignore_ascii_case("SELL") {
                if seen_sell_cids.insert(o.client_order_id.clone()) {
                    my_sell_orders.push((
                        px,
                        json!({
                            "lot_id": 0,
                            "cid": o.client_order_id,
                            "price": px,
                            "entry_price": 0.0,
                            "qty": qty,
                            "notional_usd": px * qty,
                            "dist_pct": dist_pct,
                            "status": o.status,
                            "source": "exchange",
                        }),
                    ));
                }
            } else if seen_buy_cids.insert(o.client_order_id.clone()) {
                my_buy_orders.push((
                    px,
                    json!({
                        "lot_id": 0,
                        "cid": o.client_order_id,
                        "price": px,
                        "qty": qty,
                        "notional_usd": px * qty,
                        "dist_pct": dist_pct,
                        "status": o.status,
                        "source": "exchange",
                    }),
                ));
            }
        }

        my_sell_orders.sort_by(|a, b| b.0.total_cmp(&a.0));
        my_buy_orders.sort_by(|a, b| b.0.total_cmp(&a.0));

        let proj_px = eng.telemetry.next_target_buy_price;
        let proj_qty = eng.telemetry.next_order_qty;
        let proj_dist = if live_px > 0.0 && proj_px > 0.0 {
            ((proj_px - live_px) / live_px) * 100.0
        } else {
            0.0
        };

        json!({
            "symbol": eng.config.symbol,
            "event_time_ms": eng.order_book.event_time_ms,
            "ws_depth_connected": eng.telemetry.ws_depth_connected,
            "live_price": live_px,
            "best_bid": best_bid,
            "best_ask": best_ask,
            "spread_usd": spread_usd,
            "spread_bps": spread_bps,
            "bids": eng.order_book.bids,
            "asks": eng.order_book.asks,
            "my_sell_orders": my_sell_orders.into_iter().map(|(_, v)| v).collect::<Vec<_>>(),
            "my_buy_orders": my_buy_orders.into_iter().map(|(_, v)| v).collect::<Vec<_>>(),
            "my_holdings": my_holdings,
            "projected_buy": {
                "price": proj_px,
                "qty": proj_qty,
                "notional_usd": proj_px * proj_qty,
                "dist_pct": proj_dist,
                "signal_value": eng.telemetry.signal_value,
                "signal_label": eng.telemetry.signal_label,
            },
            "seed_source_db": eng.telemetry.seed_source_db,
            "last_db_sync_utc": eng.telemetry.last_db_sync_utc,
        })
    };
    with_security_headers((StatusCode::OK, Json(payload)).into_response(), false)
}

fn parse_body<T: for<'de> Deserialize<'de>>(bytes: &Bytes) -> Result<T, (StatusCode, Json<Value>)> {
    parse_body_with_limit(bytes, MAX_BODY_BYTES, "Request body exceeds 64KB limit")
}

fn parse_body_with_limit<T: for<'de> Deserialize<'de>>(
    bytes: &Bytes,
    max_bytes: usize,
    limit_msg: &str,
) -> Result<T, (StatusCode, Json<Value>)> {
    if bytes.len() > max_bytes {
        return Err((
            StatusCode::PAYLOAD_TOO_LARGE,
            Json(json!({"error": limit_msg})),
        ));
    }
    serde_json::from_slice(bytes).map_err(|e| {
        (
            StatusCode::BAD_REQUEST,
            Json(json!({"error": e.to_string()})),
        )
    })
}

#[derive(Deserialize)]
struct LoginReq {
    api_key: String,
    api_secret: String,
    account_type: Option<String>,
    symbol: Option<String>,
    zone_low: Option<f64>,
    zone_high: Option<f64>,
    max_open_qty: Option<f64>,
    base_order_qty: Option<f64>,
    auto_min_notional: Option<bool>,
    min_notional_usdc: Option<f64>,
    tp_mode: Option<String>,
    tp_net_pct: Option<f64>,
    tp_fee_buffer_pct: Option<f64>,
    poll_interval_sec: Option<f64>,
    initial_capital_usdc: Option<f64>,
}

async fn post_login(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: LoginReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    let default_acct = *state.account_type.lock().expect("acct mutex");
    let acct_type = match req.account_type.as_deref() {
        Some(raw) if !raw.trim().is_empty() => match AccountType::parse(raw) {
            Ok(a) => a,
            Err(e) => {
                return with_security_headers(
                    (
                        StatusCode::BAD_REQUEST,
                        Json(json!({"error": e.to_string()})),
                    )
                        .into_response(),
                    false,
                )
            }
        },
        _ => default_acct,
    };
    let creds = match ZeroizedCredentials::new(req.api_key, req.api_secret) {
        Ok(c) => c,
        Err(e) => {
            return with_security_headers(
                (
                    StatusCode::BAD_REQUEST,
                    Json(json!({"error": e.to_string()})),
                )
                    .into_response(),
                false,
            )
        }
    };

    let (prefix, sends_live) = {
        let mut eng = state.engine.lock().expect("engine mutex");
        if let Some(sym) = req
            .symbol
            .as_deref()
            .map(str::trim)
            .filter(|s| !s.is_empty())
        {
            eng.config.symbol = sym.to_ascii_uppercase();
        }
        if let Some(v) = req.zone_low.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.2}")) {
                eng.config.zone_low = d;
            }
        }
        if let Some(v) = req.zone_high.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.2}")) {
                eng.config.zone_high = d;
            }
        }
        if let Some(v) = req.max_open_qty.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.6}")) {
                eng.config.max_open_qty = d;
            }
        }
        if let Some(v) = req.base_order_qty.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.6}")) {
                eng.config.base_order_qty = d;
            }
        }
        if let Some(v) = req.auto_min_notional {
            eng.config.auto_min_notional = v;
        }
        if let Some(v) = req.min_notional_usdc.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.2}")) {
                eng.config.min_notional_usdc = d;
            }
        }
        if let Some(ref m) = req.tp_mode {
            eng.config.tp_mode = if m.eq_ignore_ascii_case("fixed") {
                TpMode::Fixed
            } else {
                TpMode::NetDyn
            };
        }
        if let Some(v) = req.tp_net_pct.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.4}")) {
                eng.config.tp_net_pct = d;
            }
        }
        if let Some(v) = req.tp_fee_buffer_pct.filter(|v| *v >= 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{v:.4}")) {
                eng.config.tp_fee_buffer_pct = d;
            }
        }
        if let Some(v) = req.poll_interval_sec.filter(|v| *v >= 0.15) {
            eng.config.poll_interval_sec = v.min(10.0);
        }
        if let Some(cap) = req.initial_capital_usdc.filter(|v| *v >= 1.0) {
            let cur = eng.ledger.get_capital_base_usdc().unwrap_or(750.0);
            if (cap - cur).abs() >= 0.01 {
                let _ = eng.ledger.adjust_capital(cap, "set", "login_config", None);
            }
        }
        eng.refresh_dynamic_tp();
        (
            eng.config.client_prefix.clone(),
            eng.config.mode.sends_live_orders(),
        )
    };

    let client = match BinanceClient::new_signed(acct_type, prefix, creds) {
        Ok(c) => Arc::new(c),
        Err(e) => {
            return with_security_headers(
                (
                    StatusCode::BAD_REQUEST,
                    Json(json!({"error": e.to_string()})),
                )
                    .into_response(),
                false,
            )
        }
    };

    // Sync Binance server time & perform initial read-only reconcile before enabling User WS
    if sends_live {
        if let Err(err) = client.sync_server_time(0).await {
            warn!("sync_server_time warning on login: {err}");
        }
        let now_ms = Utc::now().timestamp_millis();
        match reconcile_with_venue(&state.engine, client.as_ref(), now_ms).await {
            Ok(rep) => state.update_exchange_cache(rep.account, rep.owned_open_orders),
            Err(err) => {
                warn!("Initial login reconcile failed: {err}");
                return with_security_headers(
                    (StatusCode::BAD_REQUEST, Json(json!({"error": err}))).into_response(),
                    false,
                );
            }
        }

        // Abort previous user WS if re-logging in, then spawn fresh User Data Stream
        if let Some(prev) = state.user_ws_handle.lock().expect("user_ws mutex").take() {
            prev.abort();
        }
        let (utx, mut urx) = mpsc::channel::<UserWsEvent>(128);
        let ws_client = Arc::clone(&client);
        let ws_task = spawn_user_data_stream(ws_client, utx);
        let state_u = Arc::clone(&state);
        let disp_client = Arc::clone(&client);
        let bridge = tokio::spawn(async move {
            let _ws = ws_task;
            while let Some(ev) = urx.recv().await {
                let now_ms = Utc::now().timestamp_millis();
                if let Err(err) =
                    handle_live_user_ws_event(&state_u.engine, disp_client.as_ref(), ev, now_ms)
                        .await
                {
                    warn!("User WS event handling error: {err}");
                }
            }
        });
        *state.user_ws_handle.lock().expect("user_ws mutex") = Some(bridge);
    }

    *state.account_type.lock().expect("acct mutex") = acct_type;
    *state.signed_client.lock().expect("client mutex") = Some(client);
    *state.session_started_utc.lock().expect("sess mutex") =
        Utc::now().to_rfc3339_opts(SecondsFormat::Secs, true);
    let _ = state.engine.lock().expect("engine mutex").ledger.log_event(
        "INFO",
        "LOGIN_OK",
        &format!("Rust RAM-only zeroized login ({})", acct_type.as_str()),
    );
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

async fn post_logout(State(state): State<Arc<AppState>>, headers: HeaderMap) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    if let Some(h) = state.user_ws_handle.lock().expect("user_ws mutex").take() {
        h.abort();
    }
    let old_client = state.signed_client.lock().expect("client mutex").take();
    if let Some(cli) = old_client {
        let _ = cli.close_listen_key().await;
    }
    *state.cached_account.lock().expect("acct cache mutex") = None;
    state
        .cached_open_orders
        .lock()
        .expect("orders cache mutex")
        .clear();
    *state.session_started_utc.lock().expect("sess mutex") = String::new();
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        eng.telemetry.running = false;
        eng.telemetry.user_ws_connected = false;
        let _ = eng
            .ledger
            .log_event("INFO", "LOGOUT", "Zeroized RAM API credentials cleared");
    }
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

async fn post_start(State(state): State<Arc<AppState>>, headers: HeaderMap) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        if eng.config.mode.sends_live_orders()
            && state.signed_client.lock().expect("client mutex").is_none()
        {
            return with_security_headers(
                (
                    StatusCode::UNAUTHORIZED,
                    Json(json!({"error": "API login required before starting live/canary mode"})),
                )
                    .into_response(),
                false,
            );
        }
        eng.telemetry.running = true;
    }
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

async fn post_stop(State(state): State<Arc<AppState>>, headers: HeaderMap) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    state.engine.lock().expect("engine mutex").telemetry.running = false;
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

#[derive(Deserialize)]
struct SpeedReq {
    poll_interval_sec: Option<f64>,
}

async fn post_speed(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: SpeedReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    let sec = req.poll_interval_sec.unwrap_or(0.5).clamp(0.15, 10.0);
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        eng.config.poll_interval_sec = sec;
        let _ = eng.ledger.log_event(
            "INFO",
            "SPEED_UPDATED",
            &format!("Execution cadence updated to {sec:.2}s"),
        );
    }
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

#[derive(Deserialize)]
struct SizingReq {
    auto_min_notional: Option<bool>,
    base_order_qty: Option<f64>,
    min_notional_usdc: Option<f64>,
    tp_mode: Option<String>,
    tp_net_pct: Option<f64>,
    max_open_qty: Option<f64>,
}

async fn post_sizing(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: SizingReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        if let Some(b) = req.auto_min_notional {
            eng.config.auto_min_notional = b;
        }
        if let Some(q) = req.base_order_qty.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{q:.6}")) {
                eng.config.base_order_qty = d;
            }
        }
        if let Some(n) = req.min_notional_usdc.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{n:.2}")) {
                eng.config.min_notional_usdc = d;
            }
        }
        if let Some(ref m) = req.tp_mode {
            eng.config.tp_mode = if m.eq_ignore_ascii_case("fixed") {
                TpMode::Fixed
            } else {
                TpMode::NetDyn
            };
        }
        if let Some(t) = req.tp_net_pct.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{t:.4}")) {
                eng.config.tp_net_pct = d;
            }
        }
        if let Some(c) = req.max_open_qty.filter(|v| *v > 0.0) {
            if let Ok(d) = Decimal::from_str(&format!("{c:.6}")) {
                eng.config.max_open_qty = d;
            }
        }
        eng.refresh_dynamic_tp();
        let _ = eng.ledger.log_event(
            "INFO",
            "SIZING_UPDATED",
            &format!(
                "Sizing/TP updated: auto_min={} notional={} base={} cap={} tp={:?}",
                eng.config.auto_min_notional,
                eng.config.min_notional_usdc,
                eng.config.base_order_qty,
                eng.config.effective_max_open_qty(),
                eng.config.tp_mode
            ),
        );
    }
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

async fn post_cancel_owned(State(state): State<Arc<AppState>>, headers: HeaderMap) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let client_opt = state.signed_client.lock().expect("client mutex").clone();
    let canceled = if let Some(cli) = client_opt {
        match cancel_all_owned_with_venue(&state.engine, cli.as_ref()).await {
            Ok(n) => {
                let now_ms = Utc::now().timestamp_millis();
                if let Ok(rep) = reconcile_with_venue(&state.engine, cli.as_ref(), now_ms).await {
                    state.update_exchange_cache(rep.account, rep.owned_open_orders);
                }
                n
            }
            Err(err) => {
                return with_security_headers(
                    (StatusCode::BAD_REQUEST, Json(json!({"error": err}))).into_response(),
                    false,
                )
            }
        }
    } else {
        // Paper / Shadow safe local cancel (zero exchange mutation)
        let eng = state.engine.lock().expect("engine mutex");
        let open_buys = eng
            .ledger
            .list_lots(Some(&[LotStatus::OpenBuy]))
            .unwrap_or_default();
        let mut cnt = 0usize;
        for lot in open_buys {
            if eng.ledger.mark_buy_canceled(lot.lot_id).is_ok() {
                cnt += 1;
            }
        }
        cnt
    };

    let payload = json!({
        "cancel_result": { "canceled_count": canceled },
        "state": state.snapshot_json(),
    });
    with_security_headers((StatusCode::OK, Json(payload)).into_response(), false)
}

async fn post_refresh(State(state): State<Arc<AppState>>, headers: HeaderMap) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let client_opt = state.signed_client.lock().expect("client mutex").clone();
    if let Some(cli) = client_opt {
        let now_ms = Utc::now().timestamp_millis();
        if let Ok(rep) = reconcile_with_venue(&state.engine, cli.as_ref(), now_ms).await {
            state.update_exchange_cache(rep.account, rep.owned_open_orders);
        }
    }
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

#[derive(Deserialize)]
struct CapitalReq {
    amount_usdc: Option<f64>,
    mode: Option<String>,
    note: Option<String>,
    max_open_qty: Option<f64>,
}

async fn post_capital(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: CapitalReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    let mut cap_res = json!({});
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        if let Some(amt) = req.amount_usdc {
            match eng.ledger.adjust_capital(
                amt,
                req.mode.as_deref().unwrap_or("add"),
                req.note.as_deref().unwrap_or(""),
                None,
            ) {
                Ok(adj) => cap_res = serde_json::to_value(adj).unwrap_or(json!({})),
                Err(e) => {
                    return with_security_headers(
                        (
                            StatusCode::BAD_REQUEST,
                            Json(json!({"error": e.to_string()})),
                        )
                            .into_response(),
                        false,
                    )
                }
            }
        }
        if let Some(cap) = req.max_open_qty {
            if let Ok(d) = Decimal::from_str(&format!("{cap:.6}")) {
                if d > Decimal::ZERO {
                    eng.config.max_open_qty = d;
                    eng.refresh_dynamic_tp();
                }
            }
        }
    }
    let payload = json!({ "capital_result": cap_res, "state": state.snapshot_json() });
    with_security_headers((StatusCode::OK, Json(payload)).into_response(), false)
}

#[derive(Deserialize)]
struct KillSwitchReq {
    state: KillSwitchState,
    reason: Option<String>,
}

async fn post_kill_switch(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: KillSwitchReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    state
        .engine
        .lock()
        .expect("engine mutex")
        .set_kill_switch(req.state, req.reason.as_deref().unwrap_or("manual_api"));
    with_security_headers(
        (StatusCode::OK, Json(state.snapshot_json())).into_response(),
        false,
    )
}

async fn post_options_evaluate(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: GateHOptionsInput = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    let decision = evaluate_gate_h_options_cycle(&req);
    if !decision.approved {
        state.engine.lock().expect("engine mutex").set_kill_switch(
            decision.recommended_kill_switch,
            "gate_h_options_invariant_breach",
        );
    }
    with_security_headers((StatusCode::OK, Json(decision)).into_response(), false)
}

async fn get_katherine_page(State(state): State<Arc<AppState>>) -> Response {
    let html = KATHERINE_CHAT_HTML_TEMPLATE.replace(CSRF_PLACEHOLDER, &state.csrf_token);
    let mut resp = (StatusCode::OK, html).into_response();
    resp.headers_mut().insert(
        header::CONTENT_TYPE,
        HeaderValue::from_static("text/html; charset=utf-8"),
    );
    with_security_headers(resp, true)
}

async fn get_katherine_status(State(state): State<Arc<AppState>>) -> Response {
    // Capture read-only portfolio pulse and release all locks BEFORE awaiting Ollama.
    let pulse = build_portfolio_pulse(&state.snapshot_json());
    let busy = state.katherine_chat_gate.available_permits() == 0;
    let brain = state.ovca_brain.status();
    let rag_docs_count = state.rag_store.doc_count();
    let cfg = KatherineOllamaConfig::from_env();
    let ollama = check_ollama_status(&cfg).await;
    with_security_headers(
        (
            StatusCode::OK,
            Json(json!({
                "ok": true,
                "advisory_only": true,
                "can_execute_orders": false,
                "paid_api_tokens": 0,
                "vision_supported": true,
                "busy": busy,
                "ollama": ollama,
                "brain": brain,
                "rag_docs_count": rag_docs_count,
                "portfolio_pulse": pulse,
            })),
        )
            .into_response(),
        false,
    )
}

async fn post_katherine_chat(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: KatherineChatRequest = match parse_body_with_limit(
        &body,
        MAX_KATHERINE_CHAT_BODY_BYTES,
        "Katherine chat payload exceeds 3MB limit",
    ) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    let Ok(_permit) = Arc::clone(&state.katherine_chat_gate).try_acquire_owned() else {
        return with_security_headers(
            (
                StatusCode::TOO_MANY_REQUESTS,
                Json(json!({
                    "error": "Katherine กำลังประมวลผลข้อความก่อนหน้าอยู่ กรุณารอสักครู่ค่ะ",
                    "advisory_only": true,
                    "can_execute_orders": false,
                })),
            )
                .into_response(),
            false,
        );
    };

    // Snapshot portfolio + retrieve in-memory RAG chunks strictly read-only and drop every lock BEFORE awaiting.
    let pulse = build_portfolio_pulse(&state.snapshot_json());
    let loaded_docs_count = state.rag_store.doc_count();
    let rag_hits = state.rag_store.retrieve(&req.message, 4, 2_400);
    let cfg = KatherineOllamaConfig::from_env();

    // Read-only 0-API-quota OVCA Brain recall with short timeout and silent fallback.
    let recall_query = if req.message.trim().is_empty() {
        "O1-O15 trading risk rules Plan Z1"
    } else {
        req.message.trim()
    };
    let brain_recall = state
        .ovca_brain
        .recall_read_only(recall_query, std::time::Duration::from_secs(8))
        .await;

    match run_katherine_chat_turn_with_context(
        &cfg,
        &req,
        pulse,
        &brain_recall.items,
        &rag_hits,
        loaded_docs_count,
    )
    .await
    {
        Ok(reply) => with_security_headers((StatusCode::OK, Json(reply)).into_response(), false),
        Err(KatherineChatError::EmptyMessage) => with_security_headers(
            (
                StatusCode::BAD_REQUEST,
                Json(json!({ "error": "กรุณาพิมพ์ข้อความหรือแนบรูปภาพก่อนส่งค่ะ" })),
            )
                .into_response(),
            false,
        ),
        Err(KatherineChatError::InvalidImage(msg)) => with_security_headers(
            (StatusCode::BAD_REQUEST, Json(json!({ "error": msg }))).into_response(),
            false,
        ),
        Err(KatherineChatError::NonLoopbackHost(host)) => with_security_headers(
            (
                StatusCode::FORBIDDEN,
                Json(json!({
                    "error": format!("Refused non-loopback Ollama host: {host}"),
                    "advisory_only": true,
                    "can_execute_orders": false,
                })),
            )
                .into_response(),
            false,
        ),
        Err(err) => with_security_headers(
            (
                StatusCode::SERVICE_UNAVAILABLE,
                Json(json!({
                    "error": format!("เชื่อมต่อ Local Ollama ไม่สำเร็จ: {err}"),
                    "advisory_only": true,
                    "can_execute_orders": false,
                })),
            )
                .into_response(),
            false,
        ),
    }
}

#[derive(Deserialize)]
struct RememberReq {
    #[serde(default = "default_remember_tenant")]
    tenant: String,
    summary: String,
    #[serde(default)]
    evidence_refs: Vec<String>,
}

fn default_remember_tenant() -> String {
    "alpha_mining".to_owned()
}

async fn post_katherine_remember(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: RememberReq = match parse_body(&body) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    match state
        .ovca_brain
        .admit_opt_in_memory(
            &req.tenant,
            &req.summary,
            req.evidence_refs,
            std::time::Duration::from_secs(8),
        )
        .await
    {
        Ok(res) => with_security_headers(
            (
                StatusCode::OK,
                Json(json!({
                    "ok": res.admitted,
                    "admitted": res.admitted,
                    "memory_id": res.memory_id,
                    "tenant": res.tenant,
                    "persisted_cloud": res.persisted_cloud,
                    "paid_api_tokens": res.paid_api_tokens,
                    "message": res.message,
                })),
            )
                .into_response(),
            false,
        ),
        Err(err) => with_security_headers(
            (
                StatusCode::BAD_REQUEST,
                Json(json!({
                    "ok": false,
                    "admitted": false,
                    "paid_api_tokens": 0,
                    "error": err,
                })),
            )
                .into_response(),
            false,
        ),
    }
}

async fn get_katherine_docs(State(state): State<Arc<AppState>>) -> Response {
    let docs = state.rag_store.list_documents();
    with_security_headers(
        (
            StatusCode::OK,
            Json(json!({
                "ok": true,
                "docs": docs,
            })),
        )
            .into_response(),
        false,
    )
}

#[derive(Deserialize)]
struct UploadDocReq {
    filename: String,
    content: String,
}

async fn post_katherine_docs(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: UploadDocReq = match parse_body_with_limit(
        &body,
        MAX_KATHERINE_DOC_BODY_BYTES,
        "Document payload exceeds 512KB limit",
    ) {
        Ok(r) => r,
        Err(err) => return with_security_headers(err.into_response(), false),
    };
    match state.rag_store.add_document(&req.filename, &req.content) {
        Ok(doc) => with_security_headers(
            (
                StatusCode::OK,
                Json(json!({
                    "ok": true,
                    "doc": doc,
                    "docs": state.rag_store.list_documents(),
                })),
            )
                .into_response(),
            false,
        ),
        Err(err) => with_security_headers(
            (
                StatusCode::BAD_REQUEST,
                Json(json!({ "ok": false, "error": err })),
            )
                .into_response(),
            false,
        ),
    }
}

#[derive(Deserialize)]
struct ClearDocReq {
    #[serde(default)]
    id: Option<String>,
}

async fn post_katherine_docs_clear(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    body: Bytes,
) -> Response {
    if let Err(err) = state.verify_post_security(&headers) {
        return with_security_headers(err.into_response(), false);
    }
    let req: ClearDocReq = if body.is_empty() {
        ClearDocReq { id: None }
    } else {
        match parse_body(&body) {
            Ok(r) => r,
            Err(err) => return with_security_headers(err.into_response(), false),
        }
    };
    if let Some(id) = req.id.as_deref().map(str::trim).filter(|s| !s.is_empty()) {
        let _ = state.rag_store.remove_document(id);
    } else {
        state.rag_store.clear();
    }
    with_security_headers(
        (
            StatusCode::OK,
            Json(json!({
                "ok": true,
                "docs": state.rag_store.list_documents(),
            })),
        )
            .into_response(),
        false,
    )
}

/// Build the complete Axum router with embedded War Room UI and CSRF-protected control routes.
pub fn build_router(state: Arc<AppState>) -> Router {
    Router::new()
        .route("/", get(get_index))
        .route("/index.html", get(get_index))
        .route("/katherine", get(get_katherine_page))
        .route("/api/health", get(get_health))
        .route("/api/state", get(get_state))
        .route("/api/candles", get(get_candles))
        .route("/api/orderbook", get(get_orderbook))
        .route("/api/katherine/status", get(get_katherine_status))
        .route(
            "/api/katherine/chat",
            post(post_katherine_chat).layer(DefaultBodyLimit::max(MAX_KATHERINE_CHAT_BODY_BYTES)),
        )
        .route("/api/katherine/remember", post(post_katherine_remember))
        .route(
            "/api/katherine/docs",
            get(get_katherine_docs)
                .post(post_katherine_docs)
                .layer(DefaultBodyLimit::max(MAX_KATHERINE_DOC_BODY_BYTES)),
        )
        .route("/api/katherine/docs/clear", post(post_katherine_docs_clear))
        .route("/api/login", post(post_login))
        .route("/api/logout", post(post_logout))
        .route("/api/start", post(post_start))
        .route("/api/stop", post(post_stop))
        .route("/api/speed", post(post_speed))
        .route("/api/sizing", post(post_sizing))
        .route("/api/cancel-owned", post(post_cancel_owned))
        .route("/api/refresh", post(post_refresh))
        .route("/api/capital", post(post_capital))
        .route("/api/kill-switch", post(post_kill_switch))
        .route("/api/options/evaluate", post(post_options_evaluate))
        .with_state(state)
}
