use std::fmt;

use hmac::{Hmac, Mac};
use sha2::Sha256;
use zeroize::{Zeroize, ZeroizeOnDrop};

use crate::error::{ExchangeError, ExchangeResult};

type HmacSha256 = Hmac<Sha256>;

/// RAM-only API credentials that wipe sensitive bytes on drop and redact in `Debug`.
#[derive(Clone, Zeroize, ZeroizeOnDrop)]
pub struct ZeroizedCredentials {
    api_key: String,
    api_secret: String,
}

impl ZeroizedCredentials {
    pub fn new(api_key: impl Into<String>, api_secret: impl Into<String>) -> ExchangeResult<Self> {
        let key = api_key.into().trim().to_string();
        let secret = api_secret.into().trim().to_string();
        if key.is_empty() || secret.is_empty() {
            return Err(ExchangeError::InvalidConfig(
                "api_key and api_secret must be non-empty".into(),
            ));
        }
        Ok(Self {
            api_key: key,
            api_secret: secret,
        })
    }

    #[must_use]
    pub fn api_key(&self) -> &str {
        &self.api_key
    }

    #[must_use]
    pub fn sign(&self, query: &str) -> String {
        sign_query(&self.api_secret, query)
    }
}

impl fmt::Debug for ZeroizedCredentials {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("ZeroizedCredentials")
            .field("api_key", &"[REDACTED]")
            .field("api_secret", &"[REDACTED]")
            .finish()
    }
}

/// Deterministic Binance HMAC-SHA256 hex signature over a query string.
#[must_use]
pub fn sign_query(secret: &str, query: &str) -> String {
    let mut mac =
        HmacSha256::new_from_slice(secret.as_bytes()).expect("HMAC accepts any key length");
    mac.update(query.as_bytes());
    hex::encode(mac.finalize().into_bytes())
}
