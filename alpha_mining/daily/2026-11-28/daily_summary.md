# Alpha_mining — Alpha Mining Daily Summary (2026-11-28)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `20` (`ETHUSDT`: 6, `NASDAQ`: 7, `XAUUSD`: 7) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-28 — 20 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | long_short | -15.1% | -6.4% | 24.3% | -1.14 | -2.32 | 2.07 | +7.9% | 434 | 39.6% | 0.80 | +57.8% |
| `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | long_short | +25.3% | +4.6% | 35.5% | 0.44 | -0.41 | 1.89 | +48.8% | 481 | 44.9% | 1.12 | +103.6% |
| `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | long_short | +5.9% | +2.3% | 15.8% | 0.24 | -0.27 | 1.09 | +12.8% | 772 | 43.9% | 1.04 | +53.8% |
| `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | long_only | +94.9% | +11.8% | 16.0% | 0.82 | 0.58 | 1.20 | +50.9% | 100 | 36.0% | 2.35 | +103.0% |
| `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | long_short | +81.0% | +12.6% | 25.4% | 0.77 | 0.51 | 1.20 | +45.5% | 610 | 33.0% | 1.28 | +103.6% |
| `alpha_029_ethusdt_1d_momentum_roc_14_lo` | ETHUSDT | 1d | long_only | +674.3% | +40.7% | 46.2% | 0.90 | 0.97 | 0.72 | +50.9% | 126 | 35.7% | 1.96 | +193.0% |
| `alpha_100_ethusdt_4h_vol_expansion_breakout_14_1_6_8_ls` | ETHUSDT | 4h | long_short | +34.5% | +6.1% | 41.1% | 0.34 | 0.34 | 0.35 | +9.9% | 321 | 46.7% | 1.13 | -60.8% |
| `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls` | ETHUSDT | 15m | long_short | +91.1% | +30.1% | 41.7% | 0.80 | 1.11 | -0.14 | -8.7% | 824 | 44.9% | 1.14 | -54.0% |
| `alpha_006_ethusdt_1h_momentum_roc_14_lo` | ETHUSDT | 1h | long_only | -66.8% | -24.1% | 76.8% | -0.38 | 0.33 | -2.18 | -71.2% | 2,281 | 26.3% | 0.94 | +44.8% |
| `alpha_007_ethusdt_1h_momentum_roc_90_lo` | ETHUSDT | 1h | long_only | -42.2% | -12.8% | 69.2% | -0.09 | 0.43 | -1.47 | -55.4% | 864 | 27.1% | 0.98 | +44.8% |
| `alpha_124_xauusd_4h_ma_cross_ema_8_26_ls` | XAUUSD | 4h | long_short | +71.0% | +11.3% | 26.4% | 0.67 | 0.43 | 1.05 | +41.2% | 411 | 30.4% | 1.29 | +103.6% |
| `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo` | ETHUSDT | 15m | long_only | -76.3% | -44.3% | 76.8% | -1.01 | -0.39 | -2.76 | -59.5% | 1,842 | 32.6% | 0.88 | -54.0% |
| `alpha_011_xauusd_4h_ma_cross_ema_5_20_ls` | XAUUSD | 4h | long_short | +42.4% | +7.3% | 34.8% | 0.48 | 0.10 | 1.08 | +40.5% | 621 | 28.3% | 1.16 | +103.6% |
| `alpha_331_nasdaq_30m_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 30m | long_only | -48.8% | -69.0% | 49.1% | -11.80 | -10.24 | -15.83 | -23.1% | 673 | 27.2% | 0.36 | +18.0% |
| `alpha_332_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 30m | long_only | -11.6% | -19.4% | 14.2% | -2.90 | -2.28 | -5.39 | -4.7% | 118 | 45.8% | 0.50 | +18.0% |
| `alpha_333_nasdaq_30m_kalman_efficiency_trend_12_3_0_25_3_30_lo` | NASDAQ | 30m | long_only | -5.1% | -8.7% | 11.5% | -0.64 | 0.16 | -3.40 | -5.6% | 135 | 31.9% | 0.88 | +18.0% |
| `alpha_334_nasdaq_30m_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 30m | long_only | -12.0% | -20.0% | 18.0% | -2.05 | -0.58 | -5.64 | -9.6% | 246 | 44.3% | 0.74 | +18.0% |
| `alpha_335_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 30m | long_only | +7.0% | +12.5% | 5.2% | 1.64 | 2.16 | -0.31 | -0.3% | 47 | 53.2% | 1.73 | +18.0% |
| `alpha_336_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 30m | long_only | -54.6% | -74.8% | 55.8% | -13.75 | -13.83 | -13.98 | -18.1% | 702 | 14.7% | 0.26 | +18.0% |
| `alpha_337_nasdaq_30m_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 30m | long_short | -74.3% | -90.7% | 74.3% | -17.32 | -15.89 | -21.32 | -37.0% | 1,333 | 25.7% | 0.34 | +18.0% |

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

- `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_335_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_007_ethusdt_1h_momentum_roc_90_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_006_ethusdt_1h_momentum_roc_14_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_333_nasdaq_30m_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_332_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_334_nasdaq_30m_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_336_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_331_nasdaq_30m_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_337_nasdaq_30m_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
