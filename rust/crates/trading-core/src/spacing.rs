use std::collections::VecDeque;

use crate::bar::Bar;
use crate::error::{CoreError, CoreResult};

fn clamp_f64(val: f64, lo: f64, hi: f64) -> f64 {
    val.max(lo).min(hi)
}

/// Dynamic or fixed grid spacing provider contract.
pub trait SpacingProvider: Send {
    fn name(&self) -> &str;
    fn min_spacing_pct(&self) -> f64;
    fn max_spacing_pct(&self) -> f64;
    fn reset(&mut self);
    fn on_closed_bar(&mut self, bar: &Bar);
    fn current_spacing_pct(&self, inventory_ratio: f64) -> f64;
}

/// Constant grid spacing provider (`fixed_<pct>`).
#[derive(Debug, Clone)]
pub struct FixedSpacing {
    pct: f64,
    name: String,
}

impl FixedSpacing {
    pub fn new(pct: f64, name: Option<String>) -> CoreResult<Self> {
        if !pct.is_finite() || !(0.02..=25.0).contains(&pct) {
            return Err(CoreError::InvalidParameter(format!(
                "invalid fixed spacing pct {pct}"
            )));
        }
        let label = name.unwrap_or_else(|| format!("fixed_{pct}"));
        Ok(Self { pct, name: label })
    }
}

impl SpacingProvider for FixedSpacing {
    fn name(&self) -> &str {
        &self.name
    }

    fn min_spacing_pct(&self) -> f64 {
        self.pct
    }

    fn max_spacing_pct(&self) -> f64 {
        self.pct
    }

    fn reset(&mut self) {}

    fn on_closed_bar(&mut self, _bar: &Bar) {}

    fn current_spacing_pct(&self, _inventory_ratio: f64) -> f64 {
        self.pct
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SpacingEstimator {
    Atr,
    Parkinson,
}

/// Wilder True-Range ATR% or Parkinson High-Low Range Volatility spacing provider.
///
/// Exact 1:1 streaming parity with Python `AtrRangeSpacing`.
#[derive(Debug, Clone)]
pub struct AtrRangeSpacing {
    period: usize,
    multiplier: f64,
    estimator: SpacingEstimator,
    min_pct: f64,
    max_pct: f64,
    default_pct: f64,
    name: String,
    prev_close: Option<f64>,
    atr: Option<f64>,
    tr_sum: f64,
    count: usize,
    hl_sq_buf: VecDeque<f64>,
    hl_sq_sum: f64,
    last_vol_pct: Option<f64>,
}

impl AtrRangeSpacing {
    pub fn new(
        period: usize,
        multiplier: f64,
        estimator: SpacingEstimator,
        min_pct: f64,
        max_pct: f64,
        name: Option<String>,
    ) -> CoreResult<Self> {
        if period < 2 || !multiplier.is_finite() || multiplier <= 0.0 {
            return Err(CoreError::InvalidParameter(
                "AtrRangeSpacing requires period >= 2 and multiplier > 0".into(),
            ));
        }
        if !min_pct.is_finite()
            || !max_pct.is_finite()
            || !(0.02..=25.0).contains(&min_pct)
            || !(min_pct..=25.0).contains(&max_pct)
        {
            return Err(CoreError::InvalidParameter(format!(
                "invalid spacing bounds [{min_pct}, {max_pct}]"
            )));
        }
        let est_label = match estimator {
            SpacingEstimator::Atr => "atr",
            SpacingEstimator::Parkinson => "parkinson",
        };
        let label = name.unwrap_or_else(|| format!("{est_label}_{period}_{multiplier}"));
        Ok(Self {
            period,
            multiplier,
            estimator,
            min_pct,
            max_pct,
            default_pct: clamp_f64(0.25, min_pct, max_pct),
            name: label,
            prev_close: None,
            atr: None,
            tr_sum: 0.0,
            count: 0,
            hl_sq_buf: VecDeque::with_capacity(period + 1),
            hl_sq_sum: 0.0,
            last_vol_pct: None,
        })
    }
}

impl SpacingProvider for AtrRangeSpacing {
    fn name(&self) -> &str {
        &self.name
    }

    fn min_spacing_pct(&self) -> f64 {
        self.min_pct
    }

    fn max_spacing_pct(&self) -> f64 {
        self.max_pct
    }

    fn reset(&mut self) {
        self.prev_close = None;
        self.atr = None;
        self.tr_sum = 0.0;
        self.count = 0;
        self.hl_sq_buf.clear();
        self.hl_sq_sum = 0.0;
        self.last_vol_pct = None;
    }

    fn on_closed_bar(&mut self, bar: &Bar) {
        let c = bar.close.max(1e-9);
        let h = bar.high.max(c);
        let l = bar.low.min(c).max(1e-9);
        self.count += 1;

        match self.estimator {
            SpacingEstimator::Atr => {
                let tr = match self.prev_close {
                    None => h - l,
                    Some(pc) => (h - l).max((h - pc).abs()).max((l - pc).abs()),
                };
                self.prev_close = Some(c);
                if self.count < self.period {
                    self.tr_sum += tr;
                    return;
                }
                if self.count == self.period {
                    self.tr_sum += tr;
                    self.atr = Some(self.tr_sum / self.period as f64);
                } else if let Some(prev_atr) = self.atr {
                    self.atr =
                        Some((prev_atr * (self.period - 1) as f64 + tr) / self.period as f64);
                }
                if let Some(atr) = self.atr {
                    self.last_vol_pct = Some((atr / c) * 100.0);
                }
            }
            SpacingEstimator::Parkinson => {
                let lr = (h / l).ln();
                let sq = lr * lr;
                self.hl_sq_buf.push_back(sq);
                self.hl_sq_sum += sq;
                if self.hl_sq_buf.len() > self.period {
                    if let Some(old) = self.hl_sq_buf.pop_front() {
                        self.hl_sq_sum -= old;
                    }
                }
                if (self.count & 8191) == 0 {
                    self.hl_sq_sum = self.hl_sq_buf.iter().sum();
                }
                let n = self.hl_sq_buf.len();
                if n >= self.period.min(10) {
                    let denom = 4.0 * n as f64 * std::f64::consts::LN_2;
                    self.last_vol_pct = Some(100.0 * (self.hl_sq_sum / denom).max(0.0).sqrt());
                }
            }
        }
    }

    fn current_spacing_pct(&self, _inventory_ratio: f64) -> f64 {
        match self.last_vol_pct {
            None => self.default_pct,
            Some(vol) => clamp_f64(self.multiplier * vol, self.min_pct, self.max_pct),
        }
    }
}

/// Build a `SpacingProvider` from a compact spec (`fixed_<pct>`, `atr_<p>_<m>[_<min>_<max>]`, `parkinson_...`).
pub fn create_spacing_provider(spec: &str) -> CoreResult<Box<dyn SpacingProvider>> {
    let key = spec.trim().to_ascii_lowercase();
    let parts: Vec<&str> = key.split('_').collect();
    if parts.len() == 2 && parts[0] == "fixed" {
        let pct: f64 = parts[1]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        return Ok(Box::new(FixedSpacing::new(pct, Some(key))?));
    }
    if (parts.len() == 3 || parts.len() == 5) && (parts[0] == "atr" || parts[0] == "parkinson") {
        let period: usize = parts[1]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        let mult: f64 = parts[2]
            .parse()
            .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?;
        let (min_pct, max_pct) = if parts.len() == 5 {
            (
                parts[3]
                    .parse::<f64>()
                    .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?,
                parts[4]
                    .parse::<f64>()
                    .map_err(|_| CoreError::UnknownSpec(spec.to_string()))?,
            )
        } else {
            (0.16, 1.40)
        };
        let estimator = if parts[0] == "atr" {
            SpacingEstimator::Atr
        } else {
            SpacingEstimator::Parkinson
        };
        return Ok(Box::new(AtrRangeSpacing::new(
            period,
            mult,
            estimator,
            min_pct,
            max_pct,
            Some(key),
        )?));
    }
    Err(CoreError::UnknownSpec(spec.to_string()))
}
