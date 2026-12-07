use std::str::FromStr;
use std::sync::{Arc, Mutex};

use axum::body::Bytes;
use axum::extract::State;
use axum::http::{header, HeaderMap, HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use axum::routing::{get, post};
use axum::{Json, Router};
use chrono::{SecondsFormat, Utc};
use exchange_binance::{AccountType, BinanceClient, ZeroizedCredentials};
use rand::RngCore;
use risk_gate::KillSwitchState;
use rust_decimal::Decimal;
use serde::Deserialize;
use serde_json::{json, Value};
use subtle::ConstantTimeEq;
use trading_core::TpMode;

use crate::engine::Z1RuntimeEngine;
use crate::options_gate::{evaluate_gate_h_options_cycle, GateHOptionsInput};

const WARROOM_HTML_TEMPLATE: &str = include_str!("../assets/warroom_ui.html");
const CSRF_PLACEHOLDER: &str = "__Z1_CSRF_TOKEN__";
const MAX_BODY_BYTES: usize = 64 * 1024;

pub struct AppState {
    pub engine: Mutex<Z1RuntimeEngine>,
    pub csrf_token: String,
    pub account_type: Mutex<AccountType>,
    pub signed_client: Mutex<Option<BinanceClient>>,
    pub session_started_utc: Mutex<String>,
}

impl AppState {
    #[must_use]
    pub fn new(engine: Z1RuntimeEngine) -> Arc<Self> {
        let mut bytes = [0u8; 24];
        rand::rngs::OsRng.fill_bytes(&mut bytes);
        let csrf_token = hex::encode(bytes);
        Arc::new(Self {
            engine: Mutex::new(engine),
            csrf_token,
            account_type: Mutex::new(AccountType::PortfolioMargin),
            signed_client: Mutex::new(None),
            session_started_utc: Mutex::new(String::new()),
        })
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

        let ref_px = eng.telemetry.mark_price;
        let summary = eng.ledger.summary(ref_px).ok();
        let cap_base = eng.ledger.get_capital_base_usdc().unwrap_or(750.0);
        let lots = eng.ledger.list_snapshot_lots(250).unwrap_or_default();
        let events = eng.ledger.recent_events(60).unwrap_or_default();
        let audits = eng.ledger.recent_audit_events(40).unwrap_or_default();
        let cap_events = eng.ledger.list_capital_events(30).unwrap_or_default();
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
                "entry_gate_reason": eng.telemetry.entry_gate_reason,
                "deferred_tp_count": 0,
                "fast_poll_ms": eng.telemetry.fast_poll_ms,
                "last_loop_ms": eng.telemetry.last_loop_ms,
                "last_order_send_ms": 0.0,
                "avg_order_send_ms": 0.0,
                "last_order_cancel_ms": 0.0,
                "avg_order_cancel_ms": 0.0,
                "last_error": eng.telemetry.last_error,
            },
            "rust_runtime": {
                "mode": eng.config.mode.as_str(),
                "shadow_readonly": shadow_readonly,
                "ws_connected": eng.telemetry.ws_connected,
                "ws_kline_connected": eng.telemetry.ws_kline_connected,
                "ws_events_total": eng.telemetry.ws_events_total,
                "closed_bars_ws": eng.telemetry.closed_bars_ws,
                "last_bar_open_utc": eng.telemetry.last_bar_open_utc,
                "kill_switch": eng.telemetry.kill_switch,
                "shadow_would_buy_count": eng.telemetry.shadow_would_buy_count,
                "shadow_would_tp_count": eng.telemetry.shadow_would_tp_count,
                "risk_rejections_count": eng.telemetry.risk_rejections_count,
                "audit_events": audits,
            },
            "account": {},
            "bot_ledger": summary,
            "analytics": {
                "capital_base_usd": cap_base,
                "capital_events": cap_events,
            },
            "owned_open_orders": [],
            "early_exit_lots": [],
            "lots": lots,
            "matched_trades": [],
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
        "ws_events_total": eng.telemetry.ws_events_total,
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

fn parse_body<T: for<'de> Deserialize<'de>>(bytes: &Bytes) -> Result<T, (StatusCode, Json<Value>)> {
    if bytes.len() > MAX_BODY_BYTES {
        return Err((
            StatusCode::PAYLOAD_TOO_LARGE,
            Json(json!({"error": "Request body exceeds 64KB limit"})),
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
    let acct_type =
        match AccountType::parse(req.account_type.as_deref().unwrap_or("PORTFOLIO_MARGIN")) {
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
    let prefix = state
        .engine
        .lock()
        .expect("engine mutex")
        .config
        .client_prefix
        .clone();
    let client = match BinanceClient::new_signed(acct_type, prefix, creds) {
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
    *state.signed_client.lock().expect("client mutex") = None;
    *state.session_started_utc.lock().expect("sess mutex") = String::new();
    {
        let mut eng = state.engine.lock().expect("engine mutex");
        eng.telemetry.running = false;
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

/// Build the complete Axum router with embedded War Room UI and CSRF-protected control routes.
pub fn build_router(state: Arc<AppState>) -> Router {
    Router::new()
        .route("/", get(get_index))
        .route("/index.html", get(get_index))
        .route("/api/health", get(get_health))
        .route("/api/state", get(get_state))
        .route("/api/login", post(post_login))
        .route("/api/logout", post(post_logout))
        .route("/api/start", post(post_start))
        .route("/api/stop", post(post_stop))
        .route("/api/capital", post(post_capital))
        .route("/api/kill-switch", post(post_kill_switch))
        .route("/api/options/evaluate", post(post_options_evaluate))
        .with_state(state)
}
