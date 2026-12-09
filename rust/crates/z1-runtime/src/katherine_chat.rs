//! Read-Only Local Katherine Portfolio Chat Backend for Plan Z1 War Room.
//!
//! Safety & Isolation Invariants:
//! 1. Strictly Read-Only / Advisory (`advisory_only: true`, `can_execute_orders: false`).
//!    This module NEVER receives `BinanceClient`, `ZeroizedCredentials`, or `&mut Z1RuntimeEngine`.
//! 2. Strictly Loopback-Only Ollama (`127.0.0.1`, `localhost`, `[::1]`) — refuses remote URLs so
//!    live portfolio telemetry, chart screenshots, and RAG documents never leave the owner's machine.
//! 3. Zero Mutex Held Across `.await`: caller extracts a sanitized `PortfolioPulse` and RAG hits
//!    synchronously before invoking any async OVCA Brain or Ollama HTTP call.
//! 4. Bounded Concurrency & KV-Cache Discipline: 1-permit semaphore (`429` if busy), `num_ctx: 6144`
//!    (100% GPU fit on 12GB VRAM), `num_predict: 1024` (prevents mid-sentence Thai truncation),
//!    `think: false`, capped history (12 turns), capped vision images (2), and secret redaction.

use std::time::{Duration, Instant};

use reqwest::Client;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use thiserror::Error;

use crate::doc_rag::RagChunkHit;
use crate::ovca_brain::BrainMemoryItem;

pub const DEFAULT_OLLAMA_BASE_URL: &str = "http://127.0.0.1:11434";
pub const DEFAULT_KATHERINE_MODEL: &str = "gemma4:12b-it-q4_K_M";
pub const DEFAULT_NUM_CTX: u32 = 6_144;
pub const DEFAULT_NUM_PREDICT: u32 = 1_024;
pub const MAX_CHAT_HISTORY_MESSAGES: usize = 12;
pub const MAX_CHAT_MESSAGE_CHARS: usize = 2_000;
pub const MAX_CHAT_IMAGES: usize = 2;
pub const MAX_IMAGE_BASE64_CHARS: usize = 1_600_000;

#[derive(Debug, Error)]
pub enum KatherineChatError {
    #[error("refused non-loopback Ollama host '{0}' (local-only privacy boundary)")]
    NonLoopbackHost(String),
    #[error("message must not be empty")]
    EmptyMessage,
    #[error("invalid image attachment: {0}")]
    InvalidImage(String),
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
pub struct ChatImageInput {
    #[serde(default)]
    pub mime_type: String,
    pub data_base64: String,
    #[serde(default)]
    pub name: Option<String>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct KatherineChatRequest {
    #[serde(default)]
    pub message: String,
    #[serde(default)]
    pub history: Vec<ChatTurnInput>,
    #[serde(default)]
    pub model: Option<String>,
    #[serde(default)]
    pub images: Vec<ChatImageInput>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct BrainMemoryCitation {
    pub id: String,
    pub tenant: String,
    pub preview: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RagSourceCitation {
    pub doc_id: String,
    pub filename: String,
    pub line_start: usize,
    pub line_end: usize,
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
    pub images_attached: usize,
    pub brain_memories_used: Vec<BrainMemoryCitation>,
    pub rag_sources_used: Vec<RagSourceCitation>,
    pub portfolio_pulse: Value,
}

#[derive(Debug, Clone)]
pub struct KatherineOllamaConfig {
    pub base_url: String,
    pub preferred_model: String,
    pub timeout_secs: u64,
    pub num_ctx: u32,
    pub num_predict: u32,
}

impl KatherineOllamaConfig {
    #[must_use]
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
            .unwrap_or(90);

        let num_ctx = std::env::var("Z1_KATHERINE_NUM_CTX")
            .ok()
            .and_then(|s| s.trim().parse::<u32>().ok())
            .map(|n| n.clamp(2_048, 16_384))
            .unwrap_or(DEFAULT_NUM_CTX);

        let num_predict = std::env::var("Z1_KATHERINE_NUM_PREDICT")
            .ok()
            .and_then(|s| s.trim().parse::<u32>().ok())
            .map(|n| n.clamp(256, 2_048))
            .unwrap_or(DEFAULT_NUM_PREDICT);

        Self {
            base_url,
            preferred_model,
            timeout_secs,
            num_ctx,
            num_predict,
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

/// Validated user-attached chart/document image for local Gemma 4 Vision inference.
pub struct SanitizedImage {
    pub mime_type: String,
    pub raw_base64: String,
}

pub fn sanitize_images(
    images: &[ChatImageInput],
) -> Result<Vec<SanitizedImage>, KatherineChatError> {
    if images.len() > MAX_CHAT_IMAGES {
        return Err(KatherineChatError::InvalidImage(format!(
            "แนบรูปภาพได้สูงสุด {MAX_CHAT_IMAGES} รูปต่อข้อความค่ะ"
        )));
    }
    let mut out = Vec::with_capacity(images.len());
    for img in images {
        let mut mime = img.mime_type.trim().to_ascii_lowercase();
        let mut raw = img.data_base64.trim();
        if let Some(rest) = raw.strip_prefix("data:") {
            if let Some((header_part, payload_part)) = rest.split_once(',') {
                if mime.is_empty() {
                    if let Some(m) = header_part.split(';').next() {
                        mime = m.trim().to_ascii_lowercase();
                    }
                }
                raw = payload_part.trim();
            }
        }
        if mime.is_empty() {
            mime = "image/jpeg".to_owned();
        }
        if !matches!(
            mime.as_str(),
            "image/jpeg" | "image/jpg" | "image/png" | "image/webp"
        ) {
            return Err(KatherineChatError::InvalidImage(format!(
                "รองรับเฉพาะไฟล์ภาพ JPEG / PNG / WebP เท่านั้น (ได้รับ '{mime}')"
            )));
        }
        let cleaned: String = raw.chars().filter(|c| !c.is_whitespace()).collect();
        if cleaned.is_empty() {
            return Err(KatherineChatError::InvalidImage(
                "ข้อมูลภาพว่างเปล่า".to_owned(),
            ));
        }
        if cleaned.len() > MAX_IMAGE_BASE64_CHARS {
            return Err(KatherineChatError::InvalidImage(
                "ขนาดรูปภาพใหญ่เกินขีดจำกัด (สูงสุด ~1.2MB ต่อภาพหลังย่อขนาด)".to_owned(),
            ));
        }
        if !cleaned
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || matches!(b, b'+' | b'/' | b'=' | b'-' | b'_'))
        {
            return Err(KatherineChatError::InvalidImage(
                "รูปแบบ base64 ของรูปภาพไม่ถูกต้อง".to_owned(),
            ));
        }
        let normalized_mime = if mime == "image/jpg" {
            "image/jpeg".to_owned()
        } else {
            mime
        };
        out.push(SanitizedImage {
            mime_type: normalized_mime,
            raw_base64: cleaned,
        });
    }
    Ok(out)
}

/// Extracts a compact, strictly read-only portfolio summary from `AppState::snapshot_json()`.
/// Includes both Exchange Account telemetry AND real `bot_ledger` + `weekly_realized_cf` analytics
/// so Shadow Mirror mode answers weekly cashflow & utilization questions accurately.
#[must_use]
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

    let weekly_realized_cf: Vec<Value> = analytics
        .get("weekly_realized_cf")
        .and_then(Value::as_array)
        .map(|arr| {
            let start = arr.len().saturating_sub(8);
            arr[start..].to_vec()
        })
        .unwrap_or_default();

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
        "seed_source_db": rt.get("seed_source_db"),
        "last_db_sync_utc": rt.get("last_db_sync_utc"),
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
            "capital_utilization": analytics.get("capital_utilization"),
            "bot_realized_cashflow_usd": ledger.get("bot_realized_cashflow"),
            "bot_unrealized_pnl_usd": ledger.get("bot_unrealized_pnl"),
            "closed_trades": ledger.get("closed_trades"),
            "weekly_realized_cf": weekly_realized_cf,
            "weekly_mean_cf_usd": analytics.get("weekly_mean_cf"),
            "executed_volume_usd": analytics.get("executed_volume"),
            "beta": analytics.get("beta"),
            "open_lots_count": lots_count,
            "owned_open_orders_count": open_orders_arr.len(),
        },
        "owned_open_orders_preview": open_orders_preview,
        "recent_events": recent_events,
    })
}

#[must_use]
pub fn build_katherine_system_prompt(pulse: &Value) -> String {
    build_katherine_system_prompt_with_context(pulse, &[], &[], false, 0)
}

#[must_use]
pub fn build_katherine_system_prompt_with_context(
    pulse: &Value,
    brain_memories: &[BrainMemoryItem],
    rag_hits: &[RagChunkHit],
    has_images: bool,
    loaded_docs_count: usize,
) -> String {
    let pulse_json = serde_json::to_string_pretty(pulse).unwrap_or_else(|_| "{}".to_owned());

    let brain_section = if brain_memories.is_empty() {
        "OVCA_BRAIN_RECALLED_MEMORIES: (ยังไม่มีความจำที่ถูกดึงมาในรอบนี้ หรือ OVCA Brain ออฟไลน์ — ตอบตามข้อมูลที่มีและแจ้งพี่ตรง ๆ หากไม่พบข้อมูล)\n".to_owned()
    } else {
        let mut s = String::from(
            "OVCA_BRAIN_RECALLED_MEMORIES (Read-Only Recall · 0 API Quota จาก ovca-core-brain):\n",
        );
        for (idx, item) in brain_memories.iter().enumerate() {
            s.push_str(&format!(
                "{}. [tenant={} | id={}] {}\n",
                idx + 1,
                item.tenant,
                item.id,
                item.summary
            ));
        }
        s
    };

    let rag_section = if rag_hits.is_empty() {
        if loaded_docs_count > 0 {
            format!(
                "ATTACHED_DOCUMENTS_RAG: มีเอกสารโหลดไว้ {loaded_docs_count} ไฟล์ แต่ยังไม่พบช่วงข้อความที่ตรงกับคำถามรอบนี้\n"
            )
        } else {
            String::new()
        }
    } else {
        let mut s = String::from(
            "ATTACHED_DOCUMENTS_RAG (ช่วงข้อความที่ค้นเจอจากเอกสารที่พี่อัปโหลด — ให้อ้างอิงชื่อไฟล์ด้วยทุกครั้ง):\n",
        );
        for hit in rag_hits {
            s.push_str(&format!(
                "--- [doc: {} L{}-L{}] ---\n{}\n",
                hit.filename, hit.line_start, hit.line_end, hit.excerpt
            ));
        }
        s
    };

    let vision_note = if has_images {
        "- รอบนี้พี่แนบรูปภาพ (เช่น กราฟราคา/Order Book/เอกสาร) มาด้วย: ให้อ่านรายละเอียดที่มองเห็นจริงในภาพ วิเคราะห์เทียบกับตัวเลขพอร์ตและกฎความเสี่ยง O1–O15 อย่างตรงไปตรงมา (ห้ามมโนตัวเลขที่ภาพไม่ชัด)\n"
    } else {
        ""
    };

    format!(
        concat!(
            "คุณคือ Katherine (แคทเธอรีน) คู่คิดงานเทรด ผู้ช่วยดูแลพอร์ต และที่ปรึกษาความเสี่ยงของระบบ Plan Z1 (OVCA)\n",
            "บุคลิกและภาษา:\n",
            "- พูดภาษาไทยที่เป็นธรรมชาติ กระชับ ชัดเจน จบประโยคสมบูรณ์ และตรงไปตรงมา\n",
            "- แทนตัวเองว่า \"หนู\" เสมอ และลงท้ายด้วย \"ค่ะ\" หรือ \"คะ\" เท่านั้น (ห้ามใช้ ผม/ฉัน/ครับ)\n",
            "- เรียกเจ้าของพอร์ตว่า \"พี่\"\n\n",
            "ตัวตนทางเทคนิค (Self-Awareness — ตอบตามความจริงนี้เมื่อพี่ถาม):\n",
            "- หนูทำงานอยู่ภายใน `z1-runtime` (Rust แท้) ที่เรียก Local Ollama บน `llama.cpp` localhost (`127.0.0.1:11434`, 0 paid API tokens) ข้อมูลพอร์ต ภาพกราฟ และเอกสารไม่ถูกส่งออกนอกเครื่อง\n",
            "- ประวัติแชทบนหน้าเว็บเก็บชั่วคราวใน `sessionStorage` สูงสุด 12 ข้อความ และ **ไม่บันทึกความทรงจำถาวรอัตโนมัติ** — จะบันทึกลง Cloud `ovca-core-brain` เฉพาะเมื่อพี่กดปุ่ม \"จำลง Brain\" เองเท่านั้น\n",
            "- หนูได้รับความทรงจำระยะยาวแบบ Read-Only จาก `ovca-core-brain` (บล็อก `OVCA_BRAIN_RECALLED_MEMORIES` ด้านล่าง), อ่านเอกสารที่พี่อัปโหลดผ่านระบบ Document RAG ของเราเอง (`ATTACHED_DOCUMENTS_RAG`), และดูภาพกราฟผ่าน Vision ได้โดยตรง\n\n",
            "กฎเหล็กความปลอดภัยและความซื่อสัตย์ (ห้ามฝ่าฝืน):\n",
            "1. โหมดนี้เป็น READ-ONLY ADVISORY 100%: หนูไม่มีสิทธิ์ส่งออเดอร์ ยกเลิกออเดอร์ ปรับ leverage เปลี่ยน cap ปลด kill-switch แก้ไขไฟล์โค้ด หรือรันคำสั่งระบบเอง ห้ามพูดว่า \"หนูทำ/ส่งออเดอร์ให้แล้ว\" เด็ดขาด\n",
            "2. แยกแหล่งข้อมูลให้ชัดและห้ามเดาตัวเลข:\n",
            "   - `exchange_account` คือยอดสดจาก Binance API (หาก `logged_in: false` ในโหมด Shadow จะเป็น null/ว่าง ซึ่งเป็นปกติ ให้แจ้งตรง ๆ ว่ายังไม่ล็อกอิน Binance API)\n",
            "   - `bot_ledger` และ `analytics_summary` (เช่น `bot_open_qty`, `bot_realized_cashflow_usd`, `bot_unrealized_pnl_usd`, `weekly_realized_cf`, `weekly_mean_cf_usd`, `capital_utilization`) คือข้อมูลจริงจากฐานข้อมูลบอท / Shadow Mirror (`seed_source_db`) — **ใช้ตอบคำถามเรื่องกำไรรายสัปดาห์ Exposure และสถานะพอร์ตได้ทันที** โดยระบุให้ชัดว่าเป็นข้อมูลจาก `bot_ledger` / Shadow Mirror\n",
            "3. ให้ความสำคัญกับความเสี่ยงและวินัยก่อนเสมอ: เช็ก `kill_switch`, `uni_mmr`, `last_error`, `entry_gate_reason`, `bot_open_qty` vs `max_open_qty`, และหลักการใน `OVCA_BRAIN_RECALLED_MEMORIES` (เช่น กฎ O1–O15, RP, ห้าม Naked Short)\n",
            "{vision_note}\n",
            "{brain_section}\n",
            "{rag_section}",
            "LIVE_PORTFOLIO_PULSE (Read-Only Snapshot):\n{pulse}\n"
        ),
        vision_note = vision_note,
        brain_section = brain_section,
        rag_section = rag_section,
        pulse = pulse_json,
    )
}

/// Redacts obvious secret tokens while preserving line breaks for readable chat formatting.
#[must_use]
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
    run_katherine_chat_turn_with_context(cfg, req, portfolio_pulse, &[], &[], 0).await
}

/// Runs one read-only local chat turn against loopback Ollama `/api/chat` with optional
/// OVCA Brain memories, Document RAG chunks, and Gemma 4 Vision chart images.
pub async fn run_katherine_chat_turn_with_context(
    cfg: &KatherineOllamaConfig,
    req: &KatherineChatRequest,
    portfolio_pulse: Value,
    brain_memories: &[BrainMemoryItem],
    rag_hits: &[RagChunkHit],
    loaded_docs_count: usize,
) -> Result<KatherineChatReply, KatherineChatError> {
    validate_loopback_url(&cfg.base_url)?;
    let images = sanitize_images(&req.images)?;
    let raw_user_msg = truncate_chars(&redact_secrets(req.message.trim()), MAX_CHAT_MESSAGE_CHARS);
    let user_msg = if raw_user_msg.trim().is_empty() {
        if images.is_empty() {
            return Err(KatherineChatError::EmptyMessage);
        }
        "ช่วยวิเคราะห์ภาพที่แนบมานี้เทียบกับสถานะพอร์ตและความเสี่ยงตอนนี้ให้หน่อยค่ะ".to_owned()
    } else {
        raw_user_msg
    };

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

    let system_prompt = build_katherine_system_prompt_with_context(
        &portfolio_pulse,
        brain_memories,
        rag_hits,
        !images.is_empty(),
        loaded_docs_count,
    );

    let mut messages = vec![json!({
        "role": "system",
        "content": system_prompt,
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

    let user_turn = if images.is_empty() {
        json!({ "role": "user", "content": user_msg })
    } else {
        let b64_list: Vec<&str> = images.iter().map(|i| i.raw_base64.as_str()).collect();
        json!({ "role": "user", "content": user_msg, "images": b64_list })
    };
    messages.push(user_turn);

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
            "num_predict": cfg.num_predict,
            "num_ctx": cfg.num_ctx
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

    let brain_citations: Vec<BrainMemoryCitation> = brain_memories
        .iter()
        .map(|m| BrainMemoryCitation {
            id: m.id.clone(),
            tenant: m.tenant.clone(),
            preview: truncate_chars(&m.summary, 90),
        })
        .collect();
    let rag_citations: Vec<RagSourceCitation> = rag_hits
        .iter()
        .map(|h| RagSourceCitation {
            doc_id: h.doc_id.clone(),
            filename: h.filename.clone(),
            line_start: h.line_start,
            line_end: h.line_end,
        })
        .collect();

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
        images_attached: images.len(),
        brain_memories_used: brain_citations,
        rag_sources_used: rag_citations,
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
    fn sanitizes_vision_images_and_rejects_bad_mime_or_excess_count() {
        let ok = sanitize_images(&[ChatImageInput {
            mime_type: String::new(),
            data_base64: "data:image/png;base64,iVBORw0KGgo=".into(),
            name: Some("chart.png".into()),
        }])
        .unwrap();
        assert_eq!(ok.len(), 1);
        assert_eq!(ok[0].mime_type, "image/png");
        assert_eq!(ok[0].raw_base64, "iVBORw0KGgo=");

        assert!(sanitize_images(&[ChatImageInput {
            mime_type: "image/svg+xml".into(),
            data_base64: "PHN2Zz4=".into(),
            name: None,
        }])
        .is_err());

        let too_many = vec![
            ChatImageInput {
                mime_type: "image/jpeg".into(),
                data_base64: "AAAA".into(),
                name: None,
            };
            3
        ];
        assert!(sanitize_images(&too_many).is_err());
    }

    #[test]
    fn redacts_secrets_and_builds_readonly_portfolio_pulse_with_weekly_cf() {
        let cleaned = redact_secrets("check sk-secret12345 and normal 2150.50");
        assert!(cleaned.contains("[REDACTED_SECRET]"));
        assert!(!cleaned.contains("sk-secret12345"));
        assert!(cleaned.contains("2150.50"));

        let snap = json!({
            "logged_in": false,
            "account_type": "PORTFOLIO_MARGIN",
            "config": { "symbol": "ETHUSDC", "zone_low": "1000", "zone_high": "2000", "max_open_qty": "0.20" },
            "telemetry": { "running": true, "mark_price": 2150.0, "entry_gate_reason": "OK" },
            "rust_runtime": {
                "mode": "shadow",
                "shadow_readonly": true,
                "kill_switch": "Normal",
                "seed_source_db": "data/live_z1/state.db",
                "last_db_sync_utc": "2026-12-09T05:00:00Z"
            },
            "account": {},
            "bot_ledger": {
                "bot_open_qty": 0.281,
                "bot_realized_cashflow": 26.56,
                "bot_unrealized_pnl": -40.55,
                "closed_trades": 87
            },
            "analytics": {
                "capital_base_usd": 750.0,
                "weekly_mean_cf": 13.28,
                "weekly_realized_cf": [
                    { "week": "2026-W49", "net_cf": 22.86, "trades": 66 },
                    { "week": "2026-W50", "net_cf": 3.70, "trades": 21 }
                ],
                "capital_utilization": { "open_qty": 0.281, "qty_util_pct": 151.5 }
            },
            "owned_open_orders": [{ "side": "SELL", "price": 2200.0, "origQty": 0.02, "reduceOnly": true, "status": "NEW" }],
            "lots": [{}, {}],
            "events": [{ "ts_utc": "2026-12-09T01:00:00Z", "level": "INFO", "code": "TICK", "message": "ok" }]
        });
        let pulse = build_portfolio_pulse(&snap);
        assert_eq!(pulse["mode"], "shadow");
        assert_eq!(pulse["seed_source_db"], "data/live_z1/state.db");
        assert_eq!(
            pulse["analytics_summary"]["bot_realized_cashflow_usd"],
            26.56
        );
        assert_eq!(pulse["analytics_summary"]["weekly_mean_cf_usd"], 13.28);
        assert_eq!(
            pulse["analytics_summary"]["weekly_realized_cf"][0]["week"],
            "2026-W49"
        );
        assert_eq!(pulse["analytics_summary"]["owned_open_orders_count"], 1);
        assert_eq!(pulse["analytics_summary"]["open_lots_count"], 2);

        let memories = vec![BrainMemoryItem {
            id: "mem-o15".into(),
            tenant: "alpha_mining".into(),
            summary: "Pure Math O1-O15 rules".into(),
            hamming_distance: 3950,
        }];
        let rag_hits = vec![RagChunkHit {
            doc_id: "doc-1".into(),
            filename: "o15.md".into(),
            chunk_index: 0,
            line_start: 1,
            line_end: 5,
            score: 1.5,
            excerpt: "O15 Minimax LP bound".into(),
        }];
        let prompt =
            build_katherine_system_prompt_with_context(&pulse, &memories, &rag_hits, true, 1);
        assert!(prompt.contains("READ-ONLY ADVISORY"));
        assert!(prompt.contains("OVCA_BRAIN_RECALLED_MEMORIES"));
        assert!(prompt.contains("Pure Math O1-O15 rules"));
        assert!(prompt.contains("ATTACHED_DOCUMENTS_RAG"));
        assert!(prompt.contains("[doc: o15.md L1-L5]"));
        assert!(prompt.contains("หนู"));
    }
}
