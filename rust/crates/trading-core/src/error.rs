use thiserror::Error;

/// Errors returned by pure math validation or parsing inside `trading-core`.
#[derive(Debug, Error, Clone, PartialEq)]
pub enum CoreError {
    #[error("invalid parameter: {0}")]
    InvalidParameter(String),

    #[error("unknown strategy specification: {0}")]
    UnknownSpec(String),

    #[error("numeric invariant violated: {0}")]
    NumericInvariant(String),
}

pub type CoreResult<T> = Result<T, CoreError>;
