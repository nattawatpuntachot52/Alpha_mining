use serde::{Deserialize, Serialize};

/// Single OHLCV bar in ascending `open_time_ms` order (strictly closed when fed to providers).
#[derive(Debug, Clone, Copy, PartialEq, Serialize, Deserialize)]
pub struct Bar {
    pub open_time_ms: i64,
    pub open: f64,
    pub high: f64,
    pub low: f64,
    pub close: f64,
    #[serde(default)]
    pub volume: f64,
    #[serde(default)]
    pub close_time_ms: i64,
}

/// Strictly causal closed-bar gate output matching Python `SignalProvider` (`+1 / 0 / -1`).
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[repr(i8)]
pub enum SignalValue {
    /// `-1`: pause/cancel pending buy entries; permit conditional exits.
    Paused = -1,
    /// `0`: neutral / warmup; block new buy entries.
    Neutral = 0,
    /// `+1`: armed; allow grid buy placement under risk-gate constraints.
    Armed = 1,
}

impl SignalValue {
    #[must_use]
    pub const fn as_i8(self) -> i8 {
        self as i8
    }

    #[must_use]
    pub const fn is_armed(self) -> bool {
        matches!(self, Self::Armed)
    }
}
