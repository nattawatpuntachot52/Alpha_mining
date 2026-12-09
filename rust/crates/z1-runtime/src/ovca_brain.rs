//! Optional Read-Only Recall & Explicit Opt-In Memory Admit Bridge to `ovca-brain-mcp`.
//!
//! Design & Safety Invariants:
//! 1. Zero new crate dependencies (`std::process::Command` + `serde_json` via `spawn_blocking`).
//! 2. Strictly bounded tenants (`alpha_mining` and `katherine_hq` only).
//! 3. Zero Gemini API quota: `brain_recall_memory` runs pure 8,192-bit VSA (`use_semantic_search: false`)
//!    and `brain_admit_memory` persists VSA + Cloud Postgres 17 with `use_semantic_embedding: false`,
//!    `use_agy_amg: false`, and `use_gemini_amg: false`.
//! 4. Silent graceful fallback: if `ovca-brain-mcp` is unconfigured, missing, or times out,
//!    chat continues uninterrupted without blocking the trading engine.

use std::collections::HashSet;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::process::{Child, ChildStdin, ChildStdout, Command, Stdio};
use std::sync::{Arc, Mutex};
use std::time::Duration;

use serde::{Deserialize, Serialize};
use serde_json::{json, Value};

use crate::katherine_chat::redact_secrets;

pub const ALLOWED_BRAIN_TENANTS: [&str; 2] = ["alpha_mining", "katherine_hq"];
const MAX_SUMMARY_CHARS: usize = 1_200;
const MAX_RECALLED_ITEM_CHARS: usize = 950;
const MAX_RECALLED_ITEMS_TOTAL: usize = 5;

#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
pub struct BrainMemoryItem {
    pub id: String,
    pub tenant: String,
    pub summary: String,
    pub hamming_distance: u64,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct BrainRecallOutcome {
    pub configured: bool,
    pub available: bool,
    pub items: Vec<BrainMemoryItem>,
    pub paid_api_tokens: u32,
    pub error: Option<String>,
}

impl BrainRecallOutcome {
    pub fn unavailable(configured: bool, error: Option<String>) -> Self {
        Self {
            configured,
            available: false,
            items: Vec::new(),
            paid_api_tokens: 0,
            error,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct BrainAdmitResult {
    pub admitted: bool,
    pub memory_id: Option<String>,
    pub tenant: String,
    pub persisted_cloud: bool,
    pub paid_api_tokens: u32,
    pub message: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct BrainBridgeStatus {
    pub configured: bool,
    pub available: bool,
    pub connected: bool,
    pub binary_path: Option<String>,
    pub tenants: Vec<String>,
    pub last_error: Option<String>,
}

struct McpChildSession {
    child: Child,
    stdin: ChildStdin,
    stdout: BufReader<ChildStdout>,
    next_id: u64,
}

impl McpChildSession {
    fn spawn(bin: &Path) -> Result<Self, String> {
        let mut cmd = Command::new(bin);
        cmd.stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::null());
        if let Some(root) = bin.parent().and_then(Path::parent).and_then(Path::parent) {
            if root.exists() {
                cmd.current_dir(root);
            }
        }
        let mut child = cmd
            .spawn()
            .map_err(|e| format!("failed to spawn ovca-brain-mcp '{}': {e}", bin.display()))?;
        let stdin = child
            .stdin
            .take()
            .ok_or_else(|| "ovca-brain-mcp stdin unavailable".to_owned())?;
        let stdout = child
            .stdout
            .take()
            .ok_or_else(|| "ovca-brain-mcp stdout unavailable".to_owned())?;

        let mut sess = Self {
            child,
            stdin,
            stdout: BufReader::new(stdout),
            next_id: 1,
        };
        let _ = sess.call_rpc(
            "initialize",
            json!({
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": { "name": "z1-katherine-bridge", "version": "0.1.0" }
            }),
        )?;
        Ok(sess)
    }

    fn call_rpc(&mut self, method: &str, params: Value) -> Result<Value, String> {
        let req_id = self.next_id;
        self.next_id = self.next_id.saturating_add(1);
        let frame = json!({
            "jsonrpc": "2.0",
            "id": req_id,
            "method": method,
            "params": params,
        });
        let encoded = serde_json::to_string(&frame)
            .map_err(|e| format!("failed to encode MCP request: {e}"))?;
        self.stdin
            .write_all(encoded.as_bytes())
            .and_then(|_| self.stdin.write_all(b"\n"))
            .and_then(|_| self.stdin.flush())
            .map_err(|e| format!("failed writing to ovca-brain-mcp: {e}"))?;

        let mut line = String::new();
        loop {
            line.clear();
            let read = self
                .stdout
                .read_line(&mut line)
                .map_err(|e| format!("failed reading from ovca-brain-mcp: {e}"))?;
            if read == 0 {
                return Err("ovca-brain-mcp closed stdout unexpectedly".to_owned());
            }
            let trimmed = line.trim();
            if trimmed.is_empty() {
                continue;
            }
            let parsed: Value = serde_json::from_str(trimmed)
                .map_err(|e| format!("invalid JSON-RPC response from ovca-brain-mcp: {e}"))?;
            if parsed.get("id").and_then(Value::as_u64) == Some(req_id) {
                if let Some(err) = parsed.get("error") {
                    return Err(format!("MCP error: {err}"));
                }
                return Ok(parsed.get("result").cloned().unwrap_or(Value::Null));
            }
        }
    }

    fn call_tool(&mut self, name: &str, arguments: Value) -> Result<Value, String> {
        let res = self.call_rpc(
            "tools/call",
            json!({
                "name": name,
                "arguments": arguments,
            }),
        )?;
        extract_mcp_tool_payload(&res)
    }
}

impl Drop for McpChildSession {
    fn drop(&mut self) {
        let _ = self.child.kill();
        let _ = self.child.wait();
    }
}

pub struct OvcaBrainBridge {
    binary_path: Option<PathBuf>,
    session: Arc<Mutex<Option<McpChildSession>>>,
    last_error: Arc<Mutex<Option<String>>>,
}

impl OvcaBrainBridge {
    /// Reads `Z1_OVCA_BRAIN_MCP_BIN` or `OVCA_BRAIN_MCP_BIN` only (safe for hermetic tests/CI).
    #[must_use]
    pub fn from_env() -> Self {
        let bin = std::env::var("Z1_OVCA_BRAIN_MCP_BIN")
            .or_else(|_| std::env::var("OVCA_BRAIN_MCP_BIN"))
            .ok()
            .map(|s| s.trim().to_owned())
            .filter(|s| !s.is_empty() && !s.eq_ignore_ascii_case("disabled"))
            .map(PathBuf::from);
        Self::with_optional_binary(bin)
    }

    /// Resolves explicit path -> env var -> standard local release binary paths (for `z1-engine` CLI).
    #[must_use]
    pub fn resolve_for_cli(explicit: Option<PathBuf>) -> Self {
        if let Some(p) = explicit {
            return Self::with_optional_binary(Some(p));
        }
        if let Ok(raw) =
            std::env::var("Z1_OVCA_BRAIN_MCP_BIN").or_else(|_| std::env::var("OVCA_BRAIN_MCP_BIN"))
        {
            let trimmed = raw.trim();
            if trimmed.eq_ignore_ascii_case("disabled") || trimmed.is_empty() {
                return Self::disabled();
            }
            return Self::with_optional_binary(Some(PathBuf::from(trimmed)));
        }
        let candidates = [
            PathBuf::from("../ovca-core-brain/target/release/ovca-brain-mcp.exe"),
            PathBuf::from("../ovca-core-brain/target/release/ovca-brain-mcp"),
            PathBuf::from("../../ovca-core-brain/target/release/ovca-brain-mcp.exe"),
            PathBuf::from(
                r"E:\Katherine_Local_PC\ovca-core-brain\target\release\ovca-brain-mcp.exe",
            ),
        ];
        for cand in candidates {
            if cand.is_file() {
                return Self::with_optional_binary(Some(cand));
            }
        }
        Self::disabled()
    }

    #[must_use]
    pub fn disabled() -> Self {
        Self::with_optional_binary(None)
    }

    #[must_use]
    pub fn with_optional_binary(binary_path: Option<PathBuf>) -> Self {
        Self {
            binary_path,
            session: Arc::new(Mutex::new(None)),
            last_error: Arc::new(Mutex::new(None)),
        }
    }

    #[must_use]
    pub fn status(&self) -> BrainBridgeStatus {
        let configured = self.binary_path.is_some();
        let available = self
            .binary_path
            .as_ref()
            .map(|p| p.is_file())
            .unwrap_or(false);
        let connected = self
            .session
            .lock()
            .map(|guard| guard.is_some())
            .unwrap_or(false);
        let last_error = self.last_error.lock().ok().and_then(|g| g.clone());
        BrainBridgeStatus {
            configured,
            available,
            connected,
            binary_path: self.binary_path.as_ref().map(|p| p.display().to_string()),
            tenants: ALLOWED_BRAIN_TENANTS
                .iter()
                .map(|s| (*s).to_owned())
                .collect(),
            last_error,
        }
    }

    /// Pre-warms the persistent `ovca-brain-mcp` child process in the background so Turn 1 recall
    /// returns in milliseconds without waiting for initial Cloud Postgres hydration.
    pub async fn warm_up(&self) {
        let Some(bin) = self.binary_path.clone() else {
            return;
        };
        if !bin.is_file() {
            return;
        }
        let session_arc = Arc::clone(&self.session);
        let err_arc = Arc::clone(&self.last_error);
        let task = tokio::task::spawn_blocking(move || {
            let mut guard = session_arc
                .lock()
                .map_err(|_| "ovca-brain session lock poisoned".to_owned())?;
            if guard.is_none() {
                *guard = Some(McpChildSession::spawn(&bin)?);
            }
            Ok::<(), String>(())
        });
        match tokio::time::timeout(Duration::from_secs(15), task).await {
            Ok(Ok(Ok(()))) => {
                if let Ok(mut g) = err_arc.lock() {
                    *g = None;
                }
            }
            Ok(Ok(Err(err))) => self.set_last_error(Some(err)),
            Ok(Err(e)) => self.set_last_error(Some(format!("brain warmup join error: {e}"))),
            Err(_) => self.set_last_error(Some("brain warmup timed out".to_owned())),
        }
    }

    /// Read-only 0-API-quota VSA recall across `alpha_mining` and `katherine_hq`.
    /// Silently falls back to empty recall on timeout or error so chat never breaks.
    pub async fn recall_read_only(&self, query: &str, timeout: Duration) -> BrainRecallOutcome {
        let Some(bin) = self.binary_path.clone() else {
            return BrainRecallOutcome::unavailable(false, None);
        };
        if !bin.is_file() {
            let msg = format!("ovca-brain-mcp binary not found at '{}'", bin.display());
            self.set_last_error(Some(msg.clone()));
            return BrainRecallOutcome::unavailable(true, Some(msg));
        }

        let cleaned_query = truncate_chars(query.trim(), 400);
        if cleaned_query.is_empty() {
            return BrainRecallOutcome {
                configured: true,
                available: true,
                items: Vec::new(),
                paid_api_tokens: 0,
                error: None,
            };
        }

        let session_arc = Arc::clone(&self.session);
        let err_arc = Arc::clone(&self.last_error);

        let task = tokio::task::spawn_blocking(move || {
            let mut guard = session_arc
                .lock()
                .map_err(|_| "ovca-brain session lock poisoned".to_owned())?;
            if guard.is_none() {
                *guard = Some(McpChildSession::spawn(&bin)?);
            }
            let sess = guard
                .as_mut()
                .ok_or_else(|| "ovca-brain session missing".to_owned())?;

            let mut collected: Vec<BrainMemoryItem> = Vec::new();
            for (tenant, top_k) in [("alpha_mining", 4u64), ("katherine_hq", 3u64)] {
                match sess.call_tool(
                    "brain_recall_memory",
                    json!({
                        "tenant": tenant,
                        "query": cleaned_query,
                        "top_k": top_k,
                        "use_semantic_search": false,
                    }),
                ) {
                    Ok(payload) => {
                        collected.extend(parse_recalled_memories(tenant, &payload));
                    }
                    Err(err) => {
                        // Reset broken pipe so next turn can reconnect cleanly.
                        *guard = None;
                        return Err(err);
                    }
                }
            }
            Ok(dedupe_and_rank_memories(collected))
        });

        match tokio::time::timeout(timeout, task).await {
            Ok(Ok(Ok(items))) => {
                if let Ok(mut g) = err_arc.lock() {
                    *g = None;
                }
                BrainRecallOutcome {
                    configured: true,
                    available: true,
                    items,
                    paid_api_tokens: 0,
                    error: None,
                }
            }
            Ok(Ok(Err(err))) => {
                self.set_last_error(Some(err.clone()));
                BrainRecallOutcome::unavailable(true, Some(err))
            }
            Ok(Err(join_err)) => {
                let msg = format!("brain recall task failed: {join_err}");
                self.set_last_error(Some(msg.clone()));
                BrainRecallOutcome::unavailable(true, Some(msg))
            }
            Err(_) => {
                let msg = format!(
                    "brain recall timed out after {}ms (chat continued with fallback)",
                    timeout.as_millis()
                );
                self.set_last_error(Some(msg.clone()));
                BrainRecallOutcome::unavailable(true, Some(msg))
            }
        }
    }

    /// Explicit owner opt-in memory admission (`brain_admit_memory`, 0 Gemini API quota).
    pub async fn admit_opt_in_memory(
        &self,
        tenant: &str,
        summary: &str,
        evidence_refs: Vec<String>,
        timeout: Duration,
    ) -> Result<BrainAdmitResult, String> {
        let normalized_tenant = validate_brain_tenant(tenant)?;
        let clean_summary = truncate_chars(&redact_secrets(summary.trim()), MAX_SUMMARY_CHARS);
        if clean_summary.chars().count() < 12 {
            return Err("ข้อความที่จะบันทึกลง Brain สั้นเกินไป (ต้องยาวอย่างน้อย 12 ตัวอักษร)".to_owned());
        }

        let Some(bin) = self.binary_path.clone() else {
            return Err(
                "ยังไม่ได้เชื่อมต่อ ovca-brain-mcp (ตั้งค่า Z1_OVCA_BRAIN_MCP_BIN หรือเปิดบนเครื่องที่มี ovca-core-brain)".to_owned(),
            );
        };
        if !bin.is_file() {
            return Err(format!("ไม่พบไฟล์ ovca-brain-mcp ที่ '{}'", bin.display()));
        }

        let mut refs: Vec<String> = vec!["z1-katherine-chat:owner-opt-in".to_owned()];
        for r in evidence_refs.into_iter().take(4) {
            let clean = truncate_chars(r.trim(), 120);
            if !clean.is_empty() && !refs.contains(&clean) {
                refs.push(clean);
            }
        }

        let session_arc = Arc::clone(&self.session);
        let err_arc = Arc::clone(&self.last_error);
        let tenant_owned = normalized_tenant.to_owned();

        let task = tokio::task::spawn_blocking(move || {
            let mut guard = session_arc
                .lock()
                .map_err(|_| "ovca-brain session lock poisoned".to_owned())?;
            if guard.is_none() {
                *guard = Some(McpChildSession::spawn(&bin)?);
            }
            let sess = guard
                .as_mut()
                .ok_or_else(|| "ovca-brain session missing".to_owned())?;

            let payload = match sess.call_tool(
                "brain_admit_memory",
                json!({
                    "tenant": tenant_owned,
                    "summary": clean_summary,
                    "generalizable": true,
                    "causal": true,
                    "falsifiable": true,
                    "consistent": true,
                    "use_agy_amg": false,
                    "use_gemini_amg": false,
                    "use_semantic_embedding": false,
                    "evidence_refs": refs,
                }),
            ) {
                Ok(v) => v,
                Err(err) => {
                    *guard = None;
                    return Err(err);
                }
            };
            parse_admit_result(&tenant_owned, &payload)
        });

        match tokio::time::timeout(timeout, task).await {
            Ok(Ok(Ok(res))) => {
                if let Ok(mut g) = err_arc.lock() {
                    *g = None;
                }
                Ok(res)
            }
            Ok(Ok(Err(err))) => {
                self.set_last_error(Some(err.clone()));
                Err(err)
            }
            Ok(Err(join_err)) => {
                let msg = format!("brain admit task failed: {join_err}");
                self.set_last_error(Some(msg.clone()));
                Err(msg)
            }
            Err(_) => {
                let msg = format!("brain admit timed out after {}ms", timeout.as_millis());
                self.set_last_error(Some(msg.clone()));
                Err(msg)
            }
        }
    }

    fn set_last_error(&self, msg: Option<String>) {
        if let Ok(mut g) = self.last_error.lock() {
            *g = msg;
        }
    }
}

pub fn validate_brain_tenant(tenant: &str) -> Result<&'static str, String> {
    let lower = tenant.trim().to_ascii_lowercase();
    match lower.as_str() {
        "alpha_mining" => Ok("alpha_mining"),
        "katherine_hq" => Ok("katherine_hq"),
        _ => Err(format!(
            "tenant '{}' ไม่ได้รับอนุญาตจาก Plan Z1 (ใช้ได้เฉพาะ alpha_mining หรือ katherine_hq)",
            tenant.trim()
        )),
    }
}

pub fn extract_mcp_tool_payload(result: &Value) -> Result<Value, String> {
    if result
        .get("isError")
        .and_then(Value::as_bool)
        .unwrap_or(false)
    {
        let text = result
            .get("content")
            .and_then(Value::as_array)
            .and_then(|arr| arr.first())
            .and_then(|item| item.get("text"))
            .and_then(Value::as_str)
            .unwrap_or("MCP tool returned isError=true");
        return Err(text.to_owned());
    }

    if let Some(text) = result
        .get("content")
        .and_then(Value::as_array)
        .and_then(|arr| arr.first())
        .and_then(|item| item.get("text"))
        .and_then(Value::as_str)
    {
        return serde_json::from_str(text).or_else(|_| Ok(json!({ "text": text })));
    }
    Ok(result.clone())
}

pub fn parse_recalled_memories(tenant: &str, payload: &Value) -> Vec<BrainMemoryItem> {
    let mut out = Vec::new();
    if let Some(arr) = payload.get("cloud_vsa_hits").and_then(Value::as_array) {
        for item in arr {
            let id = item
                .get("id")
                .and_then(Value::as_str)
                .unwrap_or("")
                .trim()
                .to_owned();
            let summary = item
                .get("summary")
                .and_then(Value::as_str)
                .unwrap_or("")
                .trim();
            let dist = item
                .get("hamming_distance")
                .and_then(Value::as_u64)
                .unwrap_or(8_192);
            if !id.is_empty() && !summary.is_empty() {
                out.push(BrainMemoryItem {
                    id,
                    tenant: tenant.to_owned(),
                    summary: truncate_chars(summary, MAX_RECALLED_ITEM_CHARS),
                    hamming_distance: dist,
                });
            }
        }
    }
    if out.is_empty() {
        if let Some(arr) = payload.get("hot_vsa_hits").and_then(Value::as_array) {
            for item in arr {
                let id = item
                    .get("key")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .trim()
                    .to_owned();
                let summary = item
                    .get("label")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .trim();
                let dist = item
                    .get("hamming_distance")
                    .and_then(Value::as_u64)
                    .unwrap_or(8_192);
                if !id.is_empty() && !summary.is_empty() {
                    out.push(BrainMemoryItem {
                        id,
                        tenant: tenant.to_owned(),
                        summary: truncate_chars(summary, MAX_RECALLED_ITEM_CHARS),
                        hamming_distance: dist,
                    });
                }
            }
        }
    }
    out
}

pub fn dedupe_and_rank_memories(mut items: Vec<BrainMemoryItem>) -> Vec<BrainMemoryItem> {
    items.sort_by(|a, b| {
        // Slightly prioritize `alpha_mining` trading rules on ties so O1-O15 stays front-and-center.
        a.hamming_distance
            .cmp(&b.hamming_distance)
            .then_with(|| a.tenant.cmp(&b.tenant))
    });
    let mut seen = HashSet::new();
    let mut out = Vec::new();
    for item in items {
        if seen.insert(item.id.clone()) {
            out.push(item);
            if out.len() >= MAX_RECALLED_ITEMS_TOTAL {
                break;
            }
        }
    }
    out
}

pub fn parse_admit_result(tenant: &str, payload: &Value) -> Result<BrainAdmitResult, String> {
    let admitted = payload
        .get("admitted")
        .and_then(Value::as_bool)
        .unwrap_or(false);
    let memory_id = payload
        .get("memory_id")
        .and_then(Value::as_str)
        .map(ToOwned::to_owned);
    let persisted_cloud = payload
        .get("persisted_cloud")
        .and_then(Value::as_bool)
        .unwrap_or(false);
    let msg = if admitted {
        if persisted_cloud {
            format!("บันทึกความทรงจำลง OVCA Brain ({tenant} · Cloud Postgres) เรียบร้อยแล้วค่ะ")
        } else {
            format!("บันทึกความทรงจำลง OVCA Brain ({tenant} · RAM session) เรียบร้อยแล้วค่ะ")
        }
    } else {
        payload
            .get("reason")
            .and_then(Value::as_str)
            .unwrap_or("ความทรงจำไม่ผ่านเกณฑ์ Adversarial Memory Gate (AMG)")
            .to_owned()
    };
    Ok(BrainAdmitResult {
        admitted,
        memory_id,
        tenant: tenant.to_owned(),
        persisted_cloud,
        paid_api_tokens: 0,
        message: msg,
    })
}

fn truncate_chars(s: &str, max_chars: usize) -> String {
    if s.chars().count() <= max_chars {
        return s.to_owned();
    }
    let mut out: String = s.chars().take(max_chars.saturating_sub(1)).collect();
    out.push('…');
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn tenant_allowlist_blocks_unrelated_tenants() {
        assert_eq!(
            validate_brain_tenant("alpha_mining").unwrap(),
            "alpha_mining"
        );
        assert_eq!(
            validate_brain_tenant("KATHERINE_HQ").unwrap(),
            "katherine_hq"
        );
        assert!(validate_brain_tenant("transisquant").is_err());
        assert!(validate_brain_tenant("").is_err());
    }

    #[test]
    fn parses_cloud_and_hot_vsa_hits_and_dedupes() {
        let mcp_result = json!({
            "content": [{
                "type": "text",
                "text": serde_json::to_string(&json!({
                    "cloud_vsa_hits": [
                        { "id": "m1", "summary": "O1-O15 pure math trading rules", "hamming_distance": 3950 },
                        { "id": "m2", "summary": "Gate H DRL rules", "hamming_distance": 4010 }
                    ]
                })).unwrap()
            }]
        });
        let payload = extract_mcp_tool_payload(&mcp_result).unwrap();
        let mut items = parse_recalled_memories("alpha_mining", &payload);
        items.push(BrainMemoryItem {
            id: "m1".into(),
            tenant: "katherine_hq".into(),
            summary: "duplicate".into(),
            hamming_distance: 4000,
        });
        let ranked = dedupe_and_rank_memories(items);
        assert_eq!(ranked.len(), 2);
        assert_eq!(ranked[0].id, "m1");
        assert_eq!(ranked[0].tenant, "alpha_mining");
    }

    #[tokio::test]
    async fn disabled_bridge_falls_back_gracefully_without_error() {
        let bridge = OvcaBrainBridge::disabled();
        let status = bridge.status();
        assert!(!status.configured);
        assert!(!status.available);
        let outcome = bridge
            .recall_read_only("O01-O15", Duration::from_secs(2))
            .await;
        assert!(!outcome.available);
        assert!(outcome.items.is_empty());
        assert_eq!(outcome.paid_api_tokens, 0);
    }
}
