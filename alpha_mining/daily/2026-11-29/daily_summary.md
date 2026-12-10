# Alpha_mining — Alpha Mining Daily Summary (2026-11-29)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `17` (`ETHUSDT`: 5, `NASDAQ`: 6, `XAUUSD`: 6) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-29 — 17 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | long_short | -14.8% | -6.3% | 24.3% | -1.11 | -2.29 | 2.07 | +7.9% | 433 | 39.7% | 0.80 | +57.8% |
| `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | long_short | +25.3% | +4.6% | 35.5% | 0.44 | -0.44 | 1.97 | +51.1% | 481 | 44.9% | 1.12 | +104.0% |
| `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | long_short | +80.1% | +12.5% | 25.4% | 0.76 | 0.46 | 1.25 | +47.9% | 610 | 32.8% | 1.28 | +104.0% |
| `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | long_only | +93.8% | +11.7% | 16.0% | 0.81 | 0.58 | 1.18 | +49.7% | 100 | 36.0% | 2.33 | +103.2% |
| `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | long_only | +76.3% | +12.0% | 22.5% | 0.85 | 0.76 | 1.04 | +30.7% | 472 | 34.8% | 1.42 | +104.1% |
| `alpha_029_ethusdt_1d_momentum_roc_14_lo` | ETHUSDT | 1d | long_only | +681.2% | +40.9% | 46.2% | 0.91 | 0.98 | 0.72 | +50.9% | 125 | 36.0% | 1.97 | +169.1% |
| `alpha_100_ethusdt_4h_vol_expansion_breakout_14_1_6_8_ls` | ETHUSDT | 4h | long_short | +34.5% | +6.1% | 41.1% | 0.34 | 0.34 | 0.35 | +9.9% | 321 | 46.7% | 1.13 | -62.5% |
| `alpha_006_ethusdt_1h_momentum_roc_14_lo` | ETHUSDT | 1h | long_only | -67.8% | -24.7% | 77.0% | -0.40 | 0.33 | -2.21 | -71.8% | 2,280 | 26.3% | 0.94 | +30.4% |
| `alpha_007_ethusdt_1h_momentum_roc_90_lo` | ETHUSDT | 1h | long_only | -41.4% | -12.5% | 69.2% | -0.08 | 0.42 | -1.41 | -54.2% | 864 | 27.2% | 0.98 | +30.4% |
| `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo` | ETHUSDT | 15m | long_only | -76.6% | -44.5% | 76.7% | -1.02 | -0.45 | -2.63 | -57.6% | 1,841 | 32.6% | 0.88 | -52.6% |
| `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | long_short | +6.0% | +2.4% | 15.8% | 0.25 | -0.34 | 1.23 | +14.6% | 772 | 43.9% | 1.04 | +57.8% |
| `alpha_338_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 15m | long_only | -88.9% | -97.8% | 89.2% | -31.67 | -31.39 | -33.81 | -44.9% | 2,101 | 13.2% | 0.18 | +18.2% |
| `alpha_339_nasdaq_15m_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 15m | long_only | -69.1% | -87.2% | 69.2% | -18.15 | -16.25 | -23.67 | -34.3% | 1,289 | 21.0% | 0.29 | +18.2% |
| `alpha_340_nasdaq_15m_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 15m | long_only | -14.1% | -23.3% | 14.2% | -4.59 | -3.70 | -7.07 | -6.0% | 233 | 36.0% | 0.51 | +18.2% |
| `alpha_341_nasdaq_15m_kalman_efficiency_trend_12_3_0_25_3_30_lo` | NASDAQ | 15m | long_only | -20.9% | -33.6% | 26.3% | -2.96 | -2.93 | -3.43 | -5.2% | 267 | 27.7% | 0.65 | +18.2% |
| `alpha_342_nasdaq_15m_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 15m | long_only | -38.4% | -57.1% | 38.9% | -7.66 | -6.68 | -9.89 | -17.9% | 492 | 33.3% | 0.42 | +18.2% |
| `alpha_343_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 15m | long_only | -8.3% | -14.0% | 8.6% | -3.70 | -3.59 | -4.08 | -2.4% | 83 | 34.9% | 0.43 | +18.2% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_1698_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 4h | 3.49 | +11.1% | 13.5% | 51 | 0.00 | `2026-12-10` |
| **#2** | `alpha_1699_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | 3.34 | +6.9% | 16.8% | 141 | 0.00 | `2026-12-10` |
| **#3** | `alpha_1771_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | 2.96 | +6.2% | 16.8% | 128 | 0.00 | `2026-12-10` |
| **#4** | `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | 2.46 | +10.8% | 25.0% | 93 | 0.00 | `2026-12-09` |
| **#5** | `alpha_1798_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 15m | 2.23 | +22.6% | 36.2% | 297 | 0.00 | `2026-12-08` |
| **#6** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#7** | `alpha_2009_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_ls` | NASDAQ | 4h | 1.97 | +8.1% | 19.6% | 83 | 0.00 | `2026-12-08` |
| **#8** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#9** | `alpha_438_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1d | 1.73 | +5.6% | 14.2% | 45 | 0.00 | `2026-12-02` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_007_ethusdt_1h_momentum_roc_90_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_006_ethusdt_1h_momentum_roc_14_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_341_nasdaq_15m_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_343_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_340_nasdaq_15m_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_342_nasdaq_15m_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_339_nasdaq_15m_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_338_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
