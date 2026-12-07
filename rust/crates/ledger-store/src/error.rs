use thiserror::Error;

#[derive(Debug, Error)]
pub enum LedgerError {
    #[error("sqlite error: {0}")]
    Sqlite(#[from] rusqlite::Error),

    #[error("invalid ledger argument: {0}")]
    InvalidArgument(String),

    #[error("lot #{0} not found")]
    LotNotFound(i64),

    #[error("io error: {0}")]
    Io(#[from] std::io::Error),
}

pub type LedgerResult<T> = Result<T, LedgerError>;
