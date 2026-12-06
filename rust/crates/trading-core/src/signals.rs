use crate::bar::{Bar, SignalValue};
use crate::error::{CoreError, CoreResult};

/// Strictly causal closed-bar signal provider contract (zero lookahead).
pub trait SignalProvider: Send {
    fn name(&self) -> &str;
    fn reset(&mut self);
    fn on_closed_bar(&mut self, bar: &Bar) -> SignalValue;
}

/// Always-armed signal for simultaneous two-sided pure grid baselines.
#[derive(Debug, Clone)]
pub struct PureGridSignal {
    name: String,
}

impl PureGridSignal {
    #[must_use]
    pub fn new(name: impl Into<String>) -> Self {
        Self { name: name.into() }
    }
}

impl SignalProvider for PureGridSignal {
    fn name(&self) -> &str {
        &self.name
    }

    fn reset(&mut self) {}

    fn on_closed_bar(&mut self, _bar: &Bar) -> SignalValue {
        SignalValue::Armed
    }
}

/// Physics Hooke's Law grid gate (`spring_hooke_<period>_<z_buy>_<z_sell>`).
///
/// Pauses buys (`-1`) when displacement `(close - ema) / atr >= z_sell` and re-arms (`+1`)
/// when displacement `<= z_buy`. Exact streaming parity with Python `SpringHookeSignal`.
#[derive(Debug, Clone)]
pub struct SpringHookeSignal {
    period: usize,
    z_buy: f64,
    z_sell: f64,
    name: String,
    ema: Option<f64>,
    atr: Option<f64>,
    prev_close: Option<f64>,
    alpha: f64,
    state: SignalValue,
}

impl SpringHookeSignal {
    pub fn new(period: usize, z_buy: f64, z_sell: f64, name: Option<String>) -> CoreResult<Self> {
        if period < 5 {
            return Err(CoreError::InvalidParameter(
                "SpringHookeSignal period must be >= 5".into(),
            ));
        }
        if !z_buy.is_finite() || !z_sell.is_finite() {
            return Err(CoreError::InvalidParameter(
                "SpringHookeSignal thresholds must be finite".into(),
            ));
        }
        let label = name.unwrap_or_else(|| format!("spring_hooke_{period}_{z_buy}_{z_sell}"));
        Ok(Self {
            period,
            z_buy,
            z_sell,
            name: label,
            ema: None,
            atr: None,
            prev_close: None,
            alpha: 2.0 / (period as f64 + 1.0),
            state: SignalValue::Armed,
        })
    }

    #[must_use]
    pub const fn period(&self) -> usize {
        self.period
    }

    #[must_use]
    pub const fn ema(&self) -> Option<f64> {
        self.ema
    }

    #[must_use]
    pub const fn atr(&self) -> Option<f64> {
        self.atr
    }
}

impl SignalProvider for SpringHookeSignal {
    fn name(&self) -> &str {
        &self.name
    }

    fn reset(&mut self) {
        self.ema = None;
        self.atr = None;
        self.prev_close = None;
        self.state = SignalValue::Armed;
    }

    fn on_closed_bar(&mut self, bar: &Bar) -> SignalValue {
        let c = bar.close;
        let h = bar.high;
        let l = bar.low;
        let tr = match self.prev_close {
            None => h - l,
            Some(pc) => (h - l).max((h - pc).abs()).max((l - pc).abs()),
        };
        self.prev_close = Some(c);
        self.ema = Some(match self.ema {
            None => c,
            Some(prev) => self.alpha * c + (1.0 - self.alpha) * prev,
        });
        self.atr = Some(match self.atr {
            None => tr,
            Some(prev) => self.alpha * tr + (1.0 - self.alpha) * prev,
        });
        if let (Some(ema), Some(atr)) = (self.ema, self.atr) {
            if atr > 1e-12 {
                let disp = (c - ema) / atr;
                if disp <= self.z_buy {
                    self.state = SignalValue::Armed;
                } else if disp >= self.z_sell {
                    self.state = SignalValue::Paused;
                }
            }
        }
        self.state
    }
}

/// Supported higher timeframes for causal 1m -> HTF Beta signal aggregation.
fn timeframe_ms(label: &str) -> CoreResult<i64> {
    match label {
        "5m" => Ok(300_000),
        "15m" => Ok(900_000),
        "30m" => Ok(1_800_000),
        _ => Err(CoreError::InvalidParameter(format!(
            "unsupported beta signal timeframe {label:?}; expected 5m, 15m, or 30m"
        ))),
    }
}

/// Causal 1m -> higher-timeframe (`5m`/`15m`/`30m`) signal adapter.
///
/// Exact 1:1 parity with Python `TimeframeSignalAdapter`.
pub struct TimeframeSignalAdapter {
    tf_ms: i64,
    inner: Box<dyn SignalProvider>,
    name: String,
    cur_bucket: Option<i64>,
    o: f64,
    h: f64,
    l: f64,
    c: f64,
    v: f64,
    last_signal: SignalValue,
}

impl TimeframeSignalAdapter {
    pub fn new(
        timeframe: &str,
        inner: Box<dyn SignalProvider>,
        name: Option<String>,
    ) -> CoreResult<Self> {
        let tf_key = timeframe.trim().to_ascii_lowercase();
        let tf_ms = timeframe_ms(&tf_key)?;
        let label = name.unwrap_or_else(|| format!("tf{tf_key}:{}", inner.name()));
        let mut adapter = Self {
            tf_ms,
            inner,
            name: label,
            cur_bucket: None,
            o: 0.0,
            h: 0.0,
            l: 0.0,
            c: 0.0,
            v: 0.0,
            last_signal: SignalValue::Neutral,
        };
        adapter.reset();
        Ok(adapter)
    }
}

impl SignalProvider for TimeframeSignalAdapter {
    fn name(&self) -> &str {
        &self.name
    }

    fn reset(&mut self) {
        self.inner.reset();
        self.cur_bucket = None;
        self.o = 0.0;
        self.h = 0.0;
        self.l = 0.0;
        self.c = 0.0;
        self.v = 0.0;
        self.last_signal = SignalValue::Neutral;
    }

    fn on_closed_bar(&mut self, bar: &Bar) -> SignalValue {
        let bucket = bar.open_time_ms.div_euclid(self.tf_ms) * self.tf_ms;
        if let Some(prev_bucket) = self.cur_bucket {
            if bucket != prev_bucket {
                let closed = Bar {
                    open_time_ms: prev_bucket,
                    open: self.o,
                    high: self.h,
                    low: self.l,
                    close: self.c,
                    volume: self.v,
                    close_time_ms: prev_bucket + self.tf_ms - 1,
                };
                self.last_signal = self.inner.on_closed_bar(&closed);
                self.cur_bucket = None;
            }
        }

        if self.cur_bucket.is_none() {
            self.cur_bucket = Some(bucket);
            self.o = bar.open;
            self.h = bar.high;
            self.l = bar.low;
            self.c = bar.close;
            self.v = bar.volume;
        } else {
            if bar.high > self.h {
                self.h = bar.high;
            }
            if bar.low < self.l {
                self.l = bar.low;
            }
            self.c = bar.close;
            self.v += bar.volume;
        }

        if let Some(cur) = self.cur_bucket {
            if bar.open_time_ms + 60_000 >= cur + self.tf_ms {
                let closed = Bar {
                    open_time_ms: cur,
                    open: self.o,
                    high: self.h,
                    low: self.l,
                    close: self.c,
                    volume: self.v,
                    close_time_ms: cur + self.tf_ms - 1,
                };
                self.last_signal = self.inner.on_closed_bar(&closed);
                self.cur_bucket = None;
            }
        }

        self.last_signal
    }
}

/// Build a `SignalProvider` from a compact Plan Z1 spec (e.g., `tf5m:spring_hooke_45_-0.5_0.6`).
pub fn create_signal_provider(spec: &str) -> CoreResult<Box<dyn SignalProvider>> {
    let raw = spec.trim();
    if raw.is_empty() {
        return Err(CoreError::InvalidParameter(
            "signal spec must be non-empty".into(),
        ));
    }
    let sig_part = raw
        .split('@')
        .next()
        .unwrap_or("")
        .trim()
        .to_ascii_lowercase();
    if let Some((tf_prefix, inner_key)) = sig_part.split_once(':') {
        if !tf_prefix.starts_with("tf") || inner_key.is_empty() || inner_key.contains(':') {
            return Err(CoreError::UnknownSpec(spec.to_string()));
        }
        let tf_label = &tf_prefix[2..];
        let inner = create_signal_provider(inner_key)?;
        let label = format!("tf{tf_label}:{}", inner.name());
        return Ok(Box::new(TimeframeSignalAdapter::new(
            tf_label,
            inner,
            Some(label),
        )?));
    }

    if matches!(sig_part.as_str(), "pure_grid" | "always_on" | "grid_only") {
        return Ok(Box::new(PureGridSignal::new("pure_grid")));
    }

    if let Some(rest) = sig_part.strip_prefix("spring_hooke_") {
        let parts: Vec<&str> = rest.split('_').collect();
        if parts.len() == 3 {
            let period: usize = parts[0]
                .parse()
                .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
            let z_buy: f64 = parts[1]
                .parse()
                .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
            let z_sell: f64 = parts[2]
                .parse()
                .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
            return Ok(Box::new(SpringHookeSignal::new(
                period,
                z_buy,
                z_sell,
                Some(sig_part),
            )?));
        }
    }

    Err(CoreError::UnknownSpec(spec.to_string()))
}
