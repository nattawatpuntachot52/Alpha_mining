//! In-Memory Read-Only Document RAG Store for Local Katherine Portfolio Chat.
//!
//! Safety & Isolation Invariants:
//! 1. Strictly in-memory (RAM only) — NEVER writes uploaded documents to live trading SQLite DB or disk.
//! 2. Bounded capacity (`MAX_RAG_DOCS`, `MAX_RAG_DOC_CHARS`, `MAX_RAG_TOTAL_CHARS`).
//! 3. Automatic secret redaction (`redact_secrets`) on ingest so API keys/tokens cannot enter prompts.
//! 4. Thai + English hybrid lexical retrieval (ASCII tokens + Thai character trigrams/bigrams) with
//!    smart opening-chunk fallback for general summarization queries.

use std::collections::{HashMap, HashSet};
use std::sync::Mutex;

use chrono::{SecondsFormat, Utc};
use serde::{Deserialize, Serialize};

use crate::katherine_chat::redact_secrets;

pub const MAX_RAG_DOCS: usize = 12;
pub const MAX_RAG_DOC_CHARS: usize = 120_000;
pub const MAX_RAG_TOTAL_CHARS: usize = 480_000;
const CHUNK_TARGET_CHARS: usize = 650;
const CHUNK_OVERLAP_LINES: usize = 2;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RagDocSummary {
    pub id: String,
    pub filename: String,
    pub chars: usize,
    pub chunks: usize,
    pub uploaded_utc: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RagChunkHit {
    pub doc_id: String,
    pub filename: String,
    pub chunk_index: usize,
    pub line_start: usize,
    pub line_end: usize,
    pub score: f64,
    pub excerpt: String,
}

#[derive(Debug, Clone)]
struct RagChunk {
    chunk_index: usize,
    line_start: usize,
    line_end: usize,
    text: String,
    term_counts: HashMap<String, usize>,
    total_terms: usize,
}

#[derive(Debug, Clone)]
struct StoredRagDoc {
    id: String,
    filename: String,
    chars: usize,
    uploaded_utc: String,
    chunks: Vec<RagChunk>,
}

pub struct DocumentRagStore {
    inner: Mutex<RagInner>,
}

struct RagInner {
    next_id: u64,
    docs: Vec<StoredRagDoc>,
}

impl Default for DocumentRagStore {
    fn default() -> Self {
        Self::new()
    }
}

impl DocumentRagStore {
    #[must_use]
    pub fn new() -> Self {
        Self {
            inner: Mutex::new(RagInner {
                next_id: 1,
                docs: Vec::new(),
            }),
        }
    }

    pub fn add_document(&self, filename: &str, raw_content: &str) -> Result<RagDocSummary, String> {
        let clean_name = sanitize_filename(filename);
        let redacted = redact_secrets(raw_content);
        let trimmed = redacted.trim();
        if trimmed.is_empty() {
            return Err("เนื้อหาเอกสารว่างเปล่า ไม่สามารถนำเข้า RAG ได้".to_owned());
        }

        let bounded: String = trimmed.chars().take(MAX_RAG_DOC_CHARS).collect();
        let doc_chars = bounded.chars().count();
        let chunks = chunk_document_text(&bounded);
        if chunks.is_empty() {
            return Err("ไม่สามารถแบ่งช่วงข้อความจากเอกสารได้".to_owned());
        }

        let mut guard = self
            .inner
            .lock()
            .map_err(|_| "rag store mutex poisoned".to_owned())?;

        // Replace existing doc with identical filename so re-uploading updates cleanly.
        guard
            .docs
            .retain(|d| !d.filename.eq_ignore_ascii_case(&clean_name));

        let existing_chars: usize = guard.docs.iter().map(|d| d.chars).sum();
        if guard.docs.len() >= MAX_RAG_DOCS {
            return Err(format!(
                "คลังเอกสารเต็มแล้ว (สูงสุด {MAX_RAG_DOCS} ไฟล์) กรุณาลบเอกสารเก่าก่อนอัปโหลดเพิ่มค่ะ"
            ));
        }
        if existing_chars.saturating_add(doc_chars) > MAX_RAG_TOTAL_CHARS {
            return Err(format!(
                "ขนาดรวมเอกสารเกินขีดจำกัด ({MAX_RAG_TOTAL_CHARS} ตัวอักษร) กรุณาลบเอกสารเก่าออกบางไฟล์ค่ะ"
            ));
        }

        let id = format!("doc-{}", guard.next_id);
        guard.next_id = guard.next_id.saturating_add(1);
        let uploaded_utc = Utc::now().to_rfc3339_opts(SecondsFormat::Secs, true);
        let summary = RagDocSummary {
            id: id.clone(),
            filename: clean_name.clone(),
            chars: doc_chars,
            chunks: chunks.len(),
            uploaded_utc: uploaded_utc.clone(),
        };

        guard.docs.push(StoredRagDoc {
            id,
            filename: clean_name,
            chars: doc_chars,
            uploaded_utc,
            chunks,
        });
        Ok(summary)
    }

    #[must_use]
    pub fn list_documents(&self) -> Vec<RagDocSummary> {
        let Ok(guard) = self.inner.lock() else {
            return Vec::new();
        };
        guard
            .docs
            .iter()
            .map(|d| RagDocSummary {
                id: d.id.clone(),
                filename: d.filename.clone(),
                chars: d.chars,
                chunks: d.chunks.len(),
                uploaded_utc: d.uploaded_utc.clone(),
            })
            .collect()
    }

    #[must_use]
    pub fn doc_count(&self) -> usize {
        self.inner.lock().map(|g| g.docs.len()).unwrap_or(0)
    }

    pub fn remove_document(&self, id: &str) -> bool {
        let Ok(mut guard) = self.inner.lock() else {
            return false;
        };
        let before = guard.docs.len();
        guard.docs.retain(|d| d.id != id);
        guard.docs.len() < before
    }

    pub fn clear(&self) {
        if let Ok(mut guard) = self.inner.lock() {
            guard.docs.clear();
        }
    }

    /// Retrieves top-k relevant document chunks within `max_total_chars` budget.
    #[must_use]
    pub fn retrieve(&self, query: &str, top_k: usize, max_total_chars: usize) -> Vec<RagChunkHit> {
        let Ok(guard) = self.inner.lock() else {
            return Vec::new();
        };
        if guard.docs.is_empty() || top_k == 0 || max_total_chars == 0 {
            return Vec::new();
        }

        let query_lower = query.to_ascii_lowercase();
        let query_terms = extract_hybrid_tokens(query);
        let total_chunks: usize = guard.docs.iter().map(|d| d.chunks.len()).sum();

        // Compute document frequency across all chunks for IDF weighting.
        let mut df: HashMap<String, usize> = HashMap::new();
        for term in &query_terms {
            let mut count = 0usize;
            for doc in &guard.docs {
                for ch in &doc.chunks {
                    if ch.term_counts.contains_key(term) {
                        count += 1;
                    }
                }
            }
            df.insert(term.clone(), count);
        }

        let mut scored: Vec<RagChunkHit> = Vec::new();
        for doc in &guard.docs {
            let filename_lower = doc.filename.to_ascii_lowercase();
            let filename_boost = if !filename_lower.is_empty()
                && query_lower
                    .split_whitespace()
                    .any(|w| w.len() >= 3 && filename_lower.contains(w))
            {
                2.5
            } else {
                0.0
            };

            for ch in &doc.chunks {
                let mut score = filename_boost;
                let denom = (ch.total_terms.max(1) as f64).sqrt();
                for term in &query_terms {
                    if let Some(&tf) = ch.term_counts.get(term) {
                        let doc_freq = *df.get(term).unwrap_or(&0) as f64;
                        let idf = ((total_chunks as f64 + 1.0) / (doc_freq + 1.0)).ln() + 1.0;
                        score += ((1.0 + (tf as f64).ln()) * idf) / denom;
                    }
                }
                if score > 0.0 {
                    scored.push(RagChunkHit {
                        doc_id: doc.id.clone(),
                        filename: doc.filename.clone(),
                        chunk_index: ch.chunk_index,
                        line_start: ch.line_start,
                        line_end: ch.line_end,
                        score,
                        excerpt: ch.text.clone(),
                    });
                }
            }
        }

        scored.sort_by(|a, b| {
            b.score
                .total_cmp(&a.score)
                .then_with(|| a.chunk_index.cmp(&b.chunk_index))
        });

        // If the owner uploaded docs and asked a broad summary question (e.g. "สรุปไฟล์นี้ให้หน่อย"),
        // fall back to opening chunks from the newest uploaded docs so summarization still works.
        if scored.is_empty() && looks_like_doc_summary_request(query) {
            for doc in guard.docs.iter().rev().take(2) {
                for ch in doc.chunks.iter().take(2) {
                    scored.push(RagChunkHit {
                        doc_id: doc.id.clone(),
                        filename: doc.filename.clone(),
                        chunk_index: ch.chunk_index,
                        line_start: ch.line_start,
                        line_end: ch.line_end,
                        score: 0.1,
                        excerpt: ch.text.clone(),
                    });
                }
            }
        }

        let mut selected = Vec::new();
        let mut used_chars = 0usize;
        for hit in scored {
            if selected.len() >= top_k {
                break;
            }
            let len = hit.excerpt.chars().count();
            if used_chars + len > max_total_chars && !selected.is_empty() {
                continue;
            }
            used_chars += len;
            selected.push(hit);
        }
        selected
    }
}

fn looks_like_doc_summary_request(query: &str) -> bool {
    let q = query.to_ascii_lowercase();
    let hints = [
        "สรุป",
        "เอกสาร",
        "ไฟล์",
        "บทความ",
        "อ่าน",
        "แนบ",
        "rag",
        "pdf",
        "doc",
        "file",
        "summary",
        "summarize",
        "explain",
    ];
    hints.iter().any(|h| q.contains(h))
}

fn sanitize_filename(raw: &str) -> String {
    let base = raw
        .trim()
        .rsplit(['/', '\\'])
        .next()
        .unwrap_or("document.txt")
        .trim();
    let clean: String = base.chars().filter(|c| !c.is_control()).take(96).collect();
    if clean.is_empty() {
        "document.txt".to_owned()
    } else {
        clean
    }
}

fn chunk_document_text(text: &str) -> Vec<RagChunk> {
    let lines: Vec<&str> = text.lines().collect();
    if lines.is_empty() {
        return Vec::new();
    }

    let mut chunks = Vec::new();
    let mut start = 0usize;
    let mut chunk_idx = 0usize;

    while start < lines.len() {
        let mut end = start;
        let mut char_count = 0usize;
        let mut buf = String::new();

        while end < lines.len() {
            let line = lines[end];
            let line_chars = line.chars().count() + 1;
            if char_count > 0 && char_count + line_chars > CHUNK_TARGET_CHARS {
                break;
            }
            if !buf.is_empty() {
                buf.push('\n');
            }
            if line_chars > CHUNK_TARGET_CHARS && char_count == 0 {
                // Single very long line (e.g. minified JSON/CSV row): bound cleanly.
                let slice: String = line.chars().take(CHUNK_TARGET_CHARS).collect();
                buf.push_str(&slice);
                end += 1;
                break;
            }
            buf.push_str(line);
            char_count += line_chars;
            end += 1;
        }

        let trimmed = buf.trim();
        if !trimmed.is_empty() {
            let (term_counts, total_terms) = count_hybrid_tokens(trimmed);
            chunks.push(RagChunk {
                chunk_index: chunk_idx,
                line_start: start + 1,
                line_end: end,
                text: trimmed.to_owned(),
                term_counts,
                total_terms,
            });
            chunk_idx += 1;
        }

        if end >= lines.len() {
            break;
        }
        let next_start = end.saturating_sub(CHUNK_OVERLAP_LINES);
        start = if next_start <= start { end } else { next_start };
    }

    chunks
}

fn count_hybrid_tokens(text: &str) -> (HashMap<String, usize>, usize) {
    let mut counts: HashMap<String, usize> = HashMap::new();
    let mut total = 0usize;

    let mut ascii_buf = String::new();
    let mut thai_buf: Vec<char> = Vec::new();

    let flush_ascii = |buf: &mut String, map: &mut HashMap<String, usize>, tot: &mut usize| {
        if buf.len() >= 2 {
            *map.entry(buf.to_ascii_lowercase()).or_insert(0) += 1;
            *tot += 1;
        }
        buf.clear();
    };

    let flush_thai = |buf: &mut Vec<char>, map: &mut HashMap<String, usize>, tot: &mut usize| {
        if buf.len() >= 3 {
            for win in buf.windows(3) {
                let gram: String = win.iter().collect();
                *map.entry(gram).or_insert(0) += 1;
                *tot += 1;
            }
        } else if buf.len() == 2 {
            let gram: String = buf.iter().collect();
            *map.entry(gram).or_insert(0) += 1;
            *tot += 1;
        }
        buf.clear();
    };

    for ch in text.chars() {
        if ch.is_ascii_alphanumeric() || ch == '_' || ch == '-' {
            if !thai_buf.is_empty() {
                flush_thai(&mut thai_buf, &mut counts, &mut total);
            }
            ascii_buf.push(ch);
        } else if is_thai_char(ch) {
            if !ascii_buf.is_empty() {
                flush_ascii(&mut ascii_buf, &mut counts, &mut total);
            }
            thai_buf.push(ch);
        } else {
            if !ascii_buf.is_empty() {
                flush_ascii(&mut ascii_buf, &mut counts, &mut total);
            }
            if !thai_buf.is_empty() {
                flush_thai(&mut thai_buf, &mut counts, &mut total);
            }
        }
    }
    if !ascii_buf.is_empty() {
        flush_ascii(&mut ascii_buf, &mut counts, &mut total);
    }
    if !thai_buf.is_empty() {
        flush_thai(&mut thai_buf, &mut counts, &mut total);
    }

    (counts, total)
}

fn extract_hybrid_tokens(query: &str) -> HashSet<String> {
    count_hybrid_tokens(query).0.into_keys().collect()
}

fn is_thai_char(ch: char) -> bool {
    ('\u{0E00}'..='\u{0E7F}').contains(&ch)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn retrieves_thai_and_english_strategy_chunks_and_redacts_secrets() {
        let store = DocumentRagStore::new();
        let doc = concat!(
            "# กลยุทธ์ O13-O14 Theta-Neutral Convex Stack\n",
            "กฎเหล็ก: ห้าม Naked Short และห้ามถือ Long Futures เกิน Long Option coverage\n",
            "API token sample: sk-secret1234567890abcdef\n\n",
            "# บันทึก Backtest ETHUSDC\n",
            "Max MTM DD ต้องไม่เกิน 40% และต้องไม่มี Liquidation\n"
        );
        let meta = store.add_document("o15_notes.md", doc).unwrap();
        assert_eq!(meta.filename, "o15_notes.md");
        assert_eq!(store.doc_count(), 1);

        let hits = store.retrieve("กฎ O13 ห้าม Naked Short คืออะไร", 3, 2000);
        assert!(!hits.is_empty());
        assert!(hits[0].excerpt.contains("Theta-Neutral"));
        assert!(!hits[0].excerpt.contains("sk-secret1234567890abcdef"));
        assert!(hits[0].excerpt.contains("[REDACTED_SECRET]"));
    }

    #[test]
    fn general_summary_query_falls_back_to_opening_chunks() {
        let store = DocumentRagStore::new();
        store
            .add_document(
                "research.txt",
                "Alpha factor report: Sharpe 2.1 on ETHUSDC 2024-2026 walk-forward.",
            )
            .unwrap();
        let hits = store.retrieve("ช่วยสรุปไฟล์ที่แนบให้หน่อย", 2, 1500);
        assert_eq!(hits.len(), 1);
        assert_eq!(hits[0].filename, "research.txt");
    }
}
