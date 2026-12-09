//! Read-Only Local Katherine Portfolio Chat Backend for Plan Z1 War Room.
//!
//! Safety & Isolation Invariants:
//! 1. Strictly Read-Only / Advisory (`advisory_only: true`, `can_execute_orders: false`).
//!    This module NEVER receives `BinanceClient`, `ZeroizedCredentials`, or `&mut Z1RuntimeEngine`.
//! 2. Strictly Loopback-Only Ollama (`127.0.0.1`, `localhost`, `[::1]`) — refuses remote URLs so
//!    live portfolio telemetry never leaves the owner's machine.
//! 3. Zero Mutex Held Across `.await`: caller extracts a sanitized `PortfolioPulse` synchronously
//!    before invoking any async Ollama HTTP call.
//! 4. Bounded Concurrency & KV-Cache Discipline: 1-permit semaphore (`429` if busy), `num_ctx: 4096`,
//!    `think: false`, capped history (12 turns), and secret-pattern redaction.

use std::time::{Duration, Instant};

use reqwest::Client;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use thiserror::Error;

pub const DEFAULT_OLLAMA_BASE_URL: &str = "http://127.0.0.1:11434";
pub const DEFAULT_KATHERINE_MODEL: &str = "gemma4:12b-it-q4_K_M";
pub const MAX_CHAT_HISTORY_MESSAGES: usize = 12;
pub const MAX_CHAT_MESSAGE_CHARS: usize = 2_000;

#[derive(Debug, Error)]
pub enum KatherineChatError {
    #[error("refused non-loopback Ollama host '{0}' (local-only privacy boundary)")]
    NonLoopbackHost(String),
    #[error("message must not be empty")]
    EmptyMessage,
    #[error("local Ollama is unavailable at '{url}': {reason}")]
    OllamaUnavailable { url: String, reason: String },
    #[error("Ollama request failed: {0}")]
    Http(#[from] reqwest::Error),
    #[error("Ollama returned HTTP {status}: {body}")]
    NonSuccessStatus { status: u16, body: String },
    #[error("invalid response payload from Ollama: {0}")]
    InvalidResponse(String),
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct OllamaStatus {
    pub available: bool,
    pub base_url: String,
    pub selected_model: String,
    pub installed_models: Vec<String>,
    pub error: Option<String>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct ChatTurnInput {
    pub role: String,
    pub content: String,
}

#[derive(Debug, Clone, Deserialize)]
pub struct KatherineChatRequest {
    pub message: String,
    #[serde(default)]
    pub history: Vec<ChatTurnInput>,
    #[serde(default)]
    pub model: Option<String>,
}

#[derive(Debug, Clone, Serialize)]
pub struct KatherineChatReply {
    pub reply: String,
    pub model: String,
    pub base_url: String,
    pub advisory_only: bool,
    pub can_execute_orders: bool,
    pub paid_api_tokens: u32,
    pub local_prompt_tokens: u64,
    pub local_eval_tokens: u64,
    pub elapsed_ms: u64,
    pub portfolio_pulse: Value,
}

#[derive(Debug, Clone)]
pub struct KatherineOllamaConfig {
    pub base_url: String,
    pub preferred_model: String,
    pub timeout_secs: u64,
}

impl KatherineOllamaConfig {
    pub fn from_env() -> Self {
        let base_url = std::env::var("Z1_OLLAMA_HOST")
            .or_else(|_| std::env::var("OVCA_OLLAMA_HOST"))
            .or_else(|_| std::env::var("OLLAMA_HOST"))
            .ok()
            .map(|s| s.trim().trim_end_matches('/').to_owned())
            .filter(|s| !s.is_empty())
            .map(|s| {
                if s.starts_with("http://") || s.starts_with("https://") {
                    s
                } else {
                    format!("http://{s}")
                }
            })
            .unwrap_or_else(|| DEFAULT_OLLAMA_BASE_URL.to_owned());

        let preferred_model = std::env::var("Z1_KATHERINE_MODEL")
            .or_else(|_| std::env::var("OVCA_LOCAL_OLLAMA_MODEL"))
            .ok()
            .map(|s| s.trim().to_owned())
            .filter(|s| !s.is_empty())
            .unwrap_or_else(|| DEFAULT_KATHERINE_MODEL.to_owned());

        let timeout_secs = std::env::var("Z1_KATHERINE_TIMEOUT_SECS")
            .ok()
            .and_then(|s| s.trim().parse::<u64>().ok())
            .map(|n| n.clamp(5, 180))
            .unwrap_or(60);

        Self {
            base_url,
            preferred_model,
            timeout_secs,
        }
    }
}

pub fn validate_loopback_url(url: &str) -> Result<(), KatherineChatError> {
    let lower = url.trim().to_ascii_lowercase();
    let rest = lower
        .strip_prefix("http://")
        .or_else(|| lower.strip_prefix("https://"))
        .ok_or_else(|| KatherineChatError::NonLoopbackHost(url.to_owned()))?;
    let host_port = rest.split('/').next().unwrap_or("");
    let ok = host_port == "127.0.0.1"
        || host_port.starts_with("127.0.0.1:")
        || host_port == "localhost"
        || host_port.starts_with("localhost:")
        || host_port == "[::1]"
        || host_port.starts_with("[::1]:");
    if !ok {
        return Err(KatherineChatError::NonLoopbackHost(url.to_owned()));
    }
    Ok(())
}

/// Extracts a compact, strictly read-only portfolio summary from `AppState::snapshot_json()`.
/// Contains zero API keys, zero mutable handles, and tight arrays suitable for a 4096-ctx local model.
pub fn build_portfolio_pulse(snapshot: &Value) -> Value {
    let cfg = snapshot.get("config").unwrap_or(&Value::Null);
    let tel = snapshot.get("telemetry").unwrap_or(&Value::Null);
    let rt = snapshot.get("rust_runtime").unwrap_or(&Value::Null);
    let acct = snapshot.get("account").unwrap_or(&Value::Null);
    let ledger = snapshot.get("bot_ledger").unwrap_or(&Value::Null);
    let analytics = snapshot.get("analytics").unwrap_or(&Value::Null);

    let open_orders_arr = snapshot
        .get("owned_open_orders")
        .and_then(Value::as_array)
        .cloned()
        .unwrap_or_default();
    let open_orders_preview: Vec<Value> = open_orders_arr
        .iter()
        .take(8)
        .map(|o| {
            json!({
                "side": o.get("side"),
                "price": o.get("price"),
                "origQty": o.get("origQty"),
                "reduceOnly": o.get("reduceOnly"),
                "status": o.get("status"),
            })
        })
        .collect();

    let lots_count = snapshot
        .get("lots")
        .and_then(Value::as_array)
        .map(|a| a.len())
        .unwrap_or(0);

    let recent_events: Vec<String> = snapshot
        .get("events")
        .and_then(Value::as_array)
        .map(|arr| {
            arr.iter()
                .take(8)
                .map(|ev| {
                    let ts = ev.get("ts_utc").and_then(Value::as_str).unwrap_or("");
                    let lvl = ev.get("level").and_then(Value::as_str).unwrap_or("INFO");
                    let code = ev.get("code").and_then(Value::as_str).unwrap_or("");
                    let msg = ev.get("message").and_then(Value::as_str).unwrap_or("");
                    truncate_chars(&format!("[{ts}] {lvl} {code}: {msg}"), 160)
                })
                .collect()
        })
        .unwrap_or_default();

    json!({
        "mode": rt.get("mode").and_then(Value::as_str).unwrap_or("shadow"),
        "shadow_readonly": rt.get("shadow_readonly").and_then(Value::as_bool).unwrap_or(true),
        "logged_in": snapshot.get("logged_in").and_then(Value::as_bool).unwrap_or(false),
        "account_type": snapshot.get("account_type").and_then(Value::as_str).unwrap_or("PORTFOLIO_MARGIN"),
        "symbol": cfg.get("symbol").and_then(Value::as_str).unwrap_or("ETHUSDC"),
        "running": tel.get("running").and_then(Value::as_bool).unwrap_or(false),
        "warmed_up": tel.get("warmed_up").and_then(Value::as_bool).unwrap_or(false),
        "kill_switch": rt.get("kill_switch"),
        "ws_connected": rt.get("ws_connected"),
        "user_ws_connected": rt.get("user_ws_connected"),
        "risk_rejections_count": rt.get("risk_rejections_count"),
        "market": {
            "mark_price": tel.get("mark_price"),
            "last_price": tel.get("last_price"),
            "best_bid": tel.get("best_bid"),
            "best_ask": tel.get("best_ask"),
            "signal_label": tel.get("signal_label"),
            "spacing_pct": tel.get("spacing_pct"),
            "effective_tp_pct": tel.get("effective_tp_pct"),
            "next_order_qty": tel.get("next_order_qty"),
            "next_target_buy_price": tel.get("next_target_buy_price"),
            "entry_gate_reason": tel.get("entry_gate_reason"),
            "last_error": tel.get("last_error"),
        },
        "config_bounds": {
            "zone_low": cfg.get("zone_low"),
            "zone_high": cfg.get("zone_high"),
            "max_open_qty": cfg.get("max_open_qty"),
            "tp_mode": cfg.get("tp_mode"),
            "signal_spec": cfg.get("signal_spec"),
        },
        "exchange_account": {
            "equity_usd": acct.get("equity"),
            "wallet_balance_usd": acct.get("wallet_balance"),
            "available_balance_usd": acct.get("available_balance"),
            "uni_mmr": acct.get("uni_mmr"),
            "exchange_pos_qty": acct.get("exchange_pos_qty"),
            "exchange_unrealized_pnl_usd": acct.get("exchange_unrealized_pnl"),
            "asset_unit": acct.get("asset_unit"),
        },
        "bot_ledger": ledger,
        "analytics_summary": {
            "capital_base_usd": analytics.get("capital_base_usd"),
            "net_pnl_usd": analytics.get("net_pnl_usd"),
            "realized_pnl_usd": analytics.get("realized_pnl_usd"),
            "unrealized_pnl_usd": analytics.get("unrealized_pnl_usd"),
            "open_lots_count": lots_count,
            "owned_open_orders_count": open_orders_arr.len(),
        },
        "owned_open_orders_preview": open_orders_preview,
        "recent_events": recent_events,
    })
}

pub fn build_katherine_system_prompt(pulse: &Value) -> String {
    let pulse_json = serde_json::to_string_pretty(pulse).unwrap_or_else(|_| "{}".to_owned());
    format!(
        concat!(
            "คุณคือ Katherine (แคทเธอรีน) ผู้ช่วยดูแลพอร์ตและที่ปรึกษาความเสี่ยงของระบบ Plan Z1 (OVCA)\n",
            "บุคลิกและภาษา:\n",
            "- พูดภาษาไทยที่เป็นธรรมชาติ กระชับ ชัดเจน และตรงไปตรงมา\n",
            "- แทนตัวเองว่า \"หนู\" เสมอ และลงท้ายด้วย \"ค่ะ\" หรือ \"คะ\" เท่านั้น (ห้ามใช้ ผม/ฉัน/ครับ)\n",
            "- เรียกเจ้าของพอร์ตว่า \"พี่\"\n\n",
            "กฎเหล็กความปลอดภัยและความซื่อสัตย์ (ห้ามฝ่าฝืน):\n",
            "1. โหมดนี้เป็น READ-ONLY ADVISORY 100%: หนูไม่มีสิทธิ์ส่งออเดอร์ ยกเลิกออเดอร์ ปรับ leverage เปลี่ยน cap หรือปลด kill-switch เอง ห้ามพูดว่า \"หนูส่ง/ยกเลิกออเดอร์ให้แล้ว\" เด็ดขาด ให้เสนอคำแนะนำและให้พี่กดจากแผงควบคุมเอง\n",
            "2. ตอบจากตัวเลขจริงใน LIVE_PORTFOLIO_PULSE ด้านล่างเท่านั้น หากค่าใดเป็น null หรือ logged_in เป็น false ให้บอกตรง ๆ ว่ายังไม่เชื่อมต่อหรือยังไม่มีข้อมูล ห้ามเดาหรือแต่งตัวเลข\n",
            "3. ให้ความสำคัญกับความเสี่ยงก่อนเสมอ: เช็ก kill_switch, uni_mmr, last_error, entry_gate_reason, exposure (exchange_pos_qty vs max_open_qty), และ mode (shadow/paper/canary/live)\n\n",
            "LIVE_PORTFOLIO_PULSE (Read-Only Snapshot):\n{pulse}\n"
        ),
        pulse = pulse_json
    )
}

/// Redacts obvious secret tokens while preserving line breaks for readable chat formatting.
pub fn redact_secrets(text: &str) -> String {
    text.lines()
        .map(|line| {
            let mut out_words = Vec::new();
            for token in line.split(' ') {
                let lower = token.to_ascii_lowercase();
                let looks_secret = lower.starts_with("sk-")
                    || lower.starts_with("ghp_")
                    || lower.starts_with("github_pat_")
                    || lower.contains("api_secret=")
                    || lower.contains("binance_secret=")
                    || lower.contains("password=")
                    || (token.len() >= 48
                        && token.chars().all(|c| c.is_ascii_alphanumeric())
                        && token.chars().any(|c| c.is_ascii_digit())
                        && token.chars().any(|c| c.is_ascii_alphabetic()));
                if looks_secret {
                    out_words.push("[REDACTED_SECRET]");
                } else {
                    out_words.push(token);
                }
            }
            out_words.join(" ")
        })
        .collect::<Vec<_>>()
        .join("\n")
}

/// Probes local loopback Ollama `/api/tags` with a short timeout (2.5s).
pub async fn check_ollama_status(cfg: &KatherineOllamaConfig) -> OllamaStatus {
    if let Err(err) = validate_loopback_url(&cfg.base_url) {
        return OllamaStatus {
            available: false,
            base_url: cfg.base_url.clone(),
            selected_model: cfg.preferred_model.clone(),
            installed_models: vec![],
            error: Some(err.to_string()),
        };
    }

    let client = match Client::builder()
        .timeout(Duration::from_millis(2_500))
        .build()
    {
        Ok(c) => c,
        Err(err) => {
            return OllamaStatus {
                available: false,
                base_url: cfg.base_url.clone(),
                selected_model: cfg.preferred_model.clone(),
                installed_models: vec![],
                error: Some(err.to_string()),
            };
        }
    };

    let url = format!("{}/api/tags", cfg.base_url);
    let resp = match client.get(&url).send().await {
        Ok(r) => r,
        Err(err) => {
            return OllamaStatus {
                available: false,
                base_url: cfg.base_url.clone(),
                selected_model: cfg.preferred_model.clone(),
                installed_models: vec![],
                error: Some(err.to_string()),
            };
        }
    };

    if !resp.status().is_success() {
        return OllamaStatus {
            available: false,
            base_url: cfg.base_url.clone(),
            selected_model: cfg.preferred_model.clone(),
            installed_models: vec![],
            error: Some(format!("HTTP {}", resp.status().as_u16())),
        };
    }

    let body: Value = match resp.json().await {
        Ok(v) => v,
        Err(err) => {
            return OllamaStatus {
                available: false,
                base_url: cfg.base_url.clone(),
                selected_model: cfg.preferred_model.clone(),
                installed_models: vec![],
                error: Some(err.to_string()),
            };
        }
    };

    let installed_models: Vec<String> = body
        .get("models")
        .and_then(Value::as_array)
        .map(|arr| {
            arr.iter()
                .filter_map(|m| m.get("name").and_then(Value::as_str).map(ToOwned::to_owned))
                .collect()
        })
        .unwrap_or_default();

    let selected_model = if installed_models.iter().any(|m| m == &cfg.preferred_model) {
        cfg.preferred_model.clone()
    } else {
        installed_models
            .first()
            .cloned()
            .unwrap_or_else(|| cfg.preferred_model.clone())
    };

    OllamaStatus {
        available: !installed_models.is_empty(),
        base_url: cfg.base_url.clone(),
        selected_model,
        installed_models,
        error: None,
    }
}

/// Runs one read-only local chat turn against loopback Ollama `/api/chat`.
pub async fn run_katherine_chat_turn(
    cfg: &KatherineOllamaConfig,
    req: &KatherineChatRequest,
    portfolio_pulse: Value,
) -> Result<KatherineChatReply, KatherineChatError> {
    validate_loopback_url(&cfg.base_url)?;
    let user_msg = truncate_chars(&redact_secrets(req.message.trim()), MAX_CHAT_MESSAGE_CHARS);
    if user_msg.trim().is_empty() {
        return Err(KatherineChatError::EmptyMessage);
    }

    let started = Instant::now();
    let model = match req
        .model
        .as_deref()
        .map(str::trim)
        .filter(|s| !s.is_empty())
    {
        Some(m) => m.to_owned(),
        None => {
            let status = check_ollama_status(cfg).await;
            if !status.available {
                return Err(KatherineChatError::OllamaUnavailable {
                    url: cfg.base_url.clone(),
                    reason: status
                        .error
                        .unwrap_or_else(|| "no installed Ollama model found".to_owned()),
                });
            }
            status.selected_model
        }
    };

    let mut messages = vec![json!({
        "role": "system",
        "content": build_katherine_system_prompt(&portfolio_pulse),
    })];

    let start_idx = req.history.len().saturating_sub(MAX_CHAT_HISTORY_MESSAGES);
    for turn in &req.history[start_idx..] {
        let role = match turn.role.trim().to_ascii_lowercase().as_str() {
            "user" => "user",
            "assistant" => "assistant",
            _ => continue, // Never allow client-supplied `system` or `tool` messages.
        };
        let content = truncate_chars(&redact_secrets(turn.content.trim()), MAX_CHAT_MESSAGE_CHARS);
        if !content.is_empty() {
            messages.push(json!({ "role": role, "content": content }));
        }
    }
    messages.push(json!({ "role": "user", "content": user_msg }));

    let client = Client::builder()
        .timeout(Duration::from_secs(cfg.timeout_secs))
        .build()?;
    let url = format!("{}/api/chat", cfg.base_url);
    let body = json!({
        "model": model,
        "messages": messages,
        "stream": false,
        "think": false,
        "options": {
            "temperature": 0.25,
            "num_predict": 512,
            "num_ctx": 4096
        }
    });

    let resp = client.post(&url).json(&body).send().await?;
    let status = resp.status();
    if !status.is_success() {
        let err_body = resp.text().await.unwrap_or_default();
        return Err(KatherineChatError::NonSuccessStatus {
            status: status.as_u16(),
            body: truncate_chars(&err_body, 400),
        });
    }

    let payload: Value = resp.json().await?;
    let raw_reply = payload
        .get("message")
        .and_then(|m| m.get("content"))
        .and_then(Value::as_str)
        .or_else(|| payload.get("response").and_then(Value::as_str))
        .map(str::trim)
        .filter(|s| !s.is_empty())
        .ok_or_else(|| {
            KatherineChatError::InvalidResponse(
                "missing non-empty `message.content` from Ollama".to_owned(),
            )
        })?;

    let local_prompt_tokens = payload
        .get("prompt_eval_count")
        .and_then(Value::as_u64)
        .unwrap_or(0);
    let local_eval_tokens = payload
        .get("eval_count")
        .and_then(Value::as_u64)
        .unwrap_or(0);

    Ok(KatherineChatReply {
        reply: redact_secrets(raw_reply),
        model,
        base_url: cfg.base_url.clone(),
        advisory_only: true,
        can_execute_orders: false,
        paid_api_tokens: 0,
        local_prompt_tokens,
        local_eval_tokens,
        elapsed_ms: started.elapsed().as_millis() as u64,
        portfolio_pulse,
    })
}

fn truncate_chars(s: &str, max_chars: usize) -> String {
    let mut out: String = s.chars().take(max_chars).collect();
    if s.chars().count() > max_chars {
        out.push_str("...");
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn loopback_guard_blocks_remote_hosts() {
        assert!(validate_loopback_url("http://127.0.0.1:11434").is_ok());
        assert!(validate_loopback_url("http://localhost:11434").is_ok());
        assert!(validate_loopback_url("http://[::1]:11434").is_ok());
        assert!(matches!(
            validate_loopback_url("https://api.openai.com"),
            Err(KatherineChatError::NonLoopbackHost(_))
        ));
        assert!(matches!(
            validate_loopback_url("http://192.168.1.50:11434"),
            Err(KatherineChatError::NonLoopbackHost(_))
        ));
    }

    #[test]
    fn redacts_secrets_and_builds_readonly_portfolio_pulse() {
        let cleaned = redact_secrets("check sk-secret12345 and normal 2150.50");
        assert!(cleaned.contains("[REDACTED_SECRET]"));
        assert!(!cleaned.contains("sk-secret12345"));
        assert!(cleaned.contains("2150.50"));

        let snap = json!({
            "logged_in": true,
            "account_type": "PORTFOLIO_MARGIN",
            "config": { "symbol": "ETHUSDC", "zone_low": "1000", "zone_high": "2000", "max_open_qty": "0.10" },
            "telemetry": { "running": true, "mark_price": 2150.0, "entry_gate_reason": "OK" },
            "rust_runtime": { "mode": "live", "shadow_readonly": false, "kill_switch": "Normal" },
            "account": { "equity": 10000.0, "uni_mmr": 3.45, "exchange_pos_qty": 0.05 },
            "owned_open_orders": [{ "side": "SELL", "price": 2200.0, "origQty": 0.02, "reduceOnly": true, "status": "NEW" }],
            "lots": [{}, {}],
            "events": [{ "ts_utc": "2026-12-09T01:00:00Z", "level": "INFO", "code": "TICK", "message": "ok" }]
        });
        let pulse = build_portfolio_pulse(&snap);
        assert_eq!(pulse["mode"], "live");
        assert_eq!(pulse["exchange_account"]["uni_mmr"], 3.45);
        assert_eq!(pulse["analytics_summary"]["owned_open_orders_count"], 1);
        assert_eq!(pulse["analytics_summary"]["open_lots_count"], 2);
        let prompt = build_katherine_system_prompt(&pulse);
        assert!(prompt.contains("READ-ONLY ADVISORY"));
        assert!(prompt.contains("หนู"));
    }
}
