use thiserror::Error;

#[derive(Debug, Error)]
pub enum ExchangeError {
    #[error("invalid configuration: {0}")]
    InvalidConfig(String),

    #[error("MANAGED_ONLY prefix violation: cannot cancel {cid:?} without prefix {prefix:?}")]
    PrefixOwnershipViolation { cid: String, prefix: String },

    #[error("binance API error (HTTP {status}, code={code:?}) on {path}: {msg}")]
    Api {
        status: u16,
        code: Option<i64>,
        msg: String,
        path: String,
    },

    #[error("http transport error: {0}")]
    Http(#[from] reqwest::Error),

    #[error("json parse error: {0}")]
    Json(#[from] serde_json::Error),

    #[error("websocket error: {0}")]
    WebSocket(String),

    #[error("decimal parse error: {0}")]
    Decimal(String),
}

pub type ExchangeResult<T> = Result<T, ExchangeError>;
