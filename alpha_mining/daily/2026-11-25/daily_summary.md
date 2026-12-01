# Alpha_mining — Alpha Mining Daily Summary (2026-11-25)

- **Generated (UTC):** `2026-12-01T16:12:30Z`
- **Models Tested Today:** `60` (`ETHUSDT`: 20, `NASDAQ`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4, 5]` | **Cumulative Trials (`N_trials`):** `290`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=290` trials = `0.194647`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses `NQ=F` futures via Yahoo Finance (2 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-25 — 60 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_021_xauusd_1h_momentum_roc_14_ls` | XAUUSD | 1h | long_short | -94.8% | -52.2% | 95.2% | -3.35 | -5.79 | -0.12 | -8.3% | 5,318 | 23.6% | 0.67 | +106.7% |
| `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | long_only | +82.5% | +12.8% | 22.5% | 0.90 | 0.80 | 1.11 | +33.3% | 468 | 34.8% | 1.45 | +101.3% |
| `alpha_023_xauusd_4h_momentum_roc_48_ls` | XAUUSD | 4h | long_short | +21.9% | +4.0% | 32.0% | 0.30 | 0.48 | 0.09 | -1.7% | 575 | 29.7% | 1.13 | +101.3% |
| `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | long_only | +97.0% | +12.0% | 16.0% | 0.83 | 0.59 | 1.22 | +52.2% | 100 | 37.0% | 2.40 | +98.6% |
| `alpha_025_xauusd_30m_momentum_roc_28_0_25_lo` | XAUUSD | 30m | long_only | -60.6% | -26.6% | 61.2% | -1.99 | -3.13 | 0.05 | -0.6% | 2,223 | 24.1% | 0.73 | +84.6% |
| `alpha_026_ethusdt_1h_momentum_roc_24_ls` | ETHUSDT | 1h | long_short | -99.7% | -76.0% | 99.7% | -1.99 | -2.45 | -0.90 | -58.7% | 3,490 | 23.2% | 0.76 | +41.8% |
| `alpha_027_ethusdt_4h_momentum_roc_18_lo` | ETHUSDT | 4h | long_only | -35.3% | -8.4% | 70.7% | 0.04 | 0.33 | -0.74 | -45.4% | 598 | 30.4% | 1.02 | -61.4% |
| `alpha_028_ethusdt_4h_momentum_roc_42_ls` | ETHUSDT | 4h | long_short | -15.4% | -3.3% | 68.3% | 0.26 | 0.41 | -0.13 | -30.9% | 790 | 30.9% | 1.09 | -61.4% |
| `alpha_029_ethusdt_1d_momentum_roc_14_lo` | ETHUSDT | 1d | long_only | +717.5% | +42.0% | 46.2% | 0.92 | 0.99 | 0.72 | +50.9% | 126 | 36.5% | 1.98 | +228.7% |
| `alpha_030_ethusdt_1d_momentum_roc_30_ls` | ETHUSDT | 1d | long_short | +1926.5% | +65.2% | 68.6% | 1.07 | 0.83 | 1.84 | +394.7% | 160 | 32.5% | 2.05 | +228.7% |
| `alpha_031_xauusd_30m_donchian_breakout_40_10_ls` | XAUUSD | 30m | long_short | -25.8% | -9.5% | 41.9% | -0.40 | -1.08 | 0.87 | +16.5% | 847 | 34.7% | 0.91 | +80.6% |
| `alpha_032_xauusd_1h_donchian_breakout_20_10_lo` | XAUUSD | 1h | long_only | +17.8% | +4.2% | 21.6% | 0.35 | 0.19 | 0.66 | +12.6% | 391 | 37.3% | 1.13 | +102.2% |
| `alpha_033_xauusd_1h_donchian_breakout_40_15_14_0_9_lo` | XAUUSD | 1h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +102.2% |
| `alpha_034_xauusd_4h_donchian_breakout_55_20_lo` | XAUUSD | 4h | long_only | +27.3% | +5.0% | 21.6% | 0.43 | 0.10 | 0.95 | +24.9% | 70 | 40.0% | 1.49 | +97.0% |
| `alpha_035_xauusd_15m_donchian_breakout_60_20_14_0_85_lo` | XAUUSD | 15m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +53.6% |
| `alpha_036_ethusdt_30m_donchian_breakout_40_10_ls` | ETHUSDT | 30m | long_short | -65.3% | -29.7% | 69.7% | -0.48 | -0.63 | -0.09 | -12.0% | 974 | 35.5% | 0.92 | -15.8% |
| `alpha_037_ethusdt_1h_donchian_breakout_24_12_ls` | ETHUSDT | 1h | long_short | -83.6% | -36.4% | 90.0% | -0.61 | -0.95 | 0.10 | -10.9% | 808 | 33.8% | 0.88 | +41.8% |
| `alpha_038_ethusdt_4h_donchian_breakout_20_10_lo` | ETHUSDT | 4h | long_only | -15.5% | -3.3% | 54.6% | 0.11 | 0.07 | 0.22 | +2.1% | 151 | 28.5% | 1.08 | -61.4% |
| `alpha_039_ethusdt_1d_donchian_breakout_20_10_ls` | ETHUSDT | 1d | long_short | +88.5% | +11.2% | 80.0% | 0.48 | 0.63 | 0.06 | -16.8% | 62 | 40.3% | 1.53 | +228.7% |
| `alpha_040_ethusdt_15m_donchian_breakout_80_20_14_0_85_ls` | ETHUSDT | 15m | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -53.6% |
| `alpha_041_xauusd_1d_ibs_reversion_0_2_0_85_0_7_5_lo` | XAUUSD | 1d | long_only | +17.6% | +2.7% | 18.8% | 0.31 | 0.56 | -0.00 | -1.9% | 223 | 63.2% | 1.17 | +94.3% |
| `alpha_042_xauusd_1d_ibs_reversion_0_25_0_8_0_75_100_5_lo` | XAUUSD | 1d | long_only | +24.2% | +3.7% | 11.0% | 0.46 | 0.40 | 0.57 | +11.2% | 160 | 62.5% | 1.30 | +94.3% |
| `alpha_043_xauusd_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls` | XAUUSD | 4h | long_short | -66.6% | -19.7% | 67.8% | -1.35 | -1.06 | -1.85 | -46.6% | 2,109 | 55.8% | 0.79 | +97.0% |
| `alpha_044_xauusd_1h_ibs_reversion_0_12_0_88_0_6_200_8_lo` | XAUUSD | 1h | long_only | -9.5% | -2.5% | 13.7% | -0.41 | -0.04 | -1.17 | -8.6% | 1,847 | 54.7% | 0.94 | +102.2% |
| `alpha_045_xauusd_15m_ibs_reversion_0_1_0_9_0_65_100_12_lo_sl0_6t` | XAUUSD | 15m | long_only | -84.2% | -52.7% | 84.2% | -10.11 | -9.36 | -11.91 | -48.0% | 5,704 | 35.8% | 0.48 | +53.6% |
| `alpha_046_ethusdt_1d_ibs_reversion_0_2_0_8_0_7_0_3_100_5_ls` | ETHUSDT | 1d | long_short | -73.9% | -20.1% | 82.3% | -0.29 | -0.49 | 0.29 | +6.5% | 214 | 58.9% | 0.86 | +222.8% |
| `alpha_047_ethusdt_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls` | ETHUSDT | 4h | long_short | -90.2% | -37.1% | 91.4% | -0.77 | -0.83 | -0.59 | -35.9% | 1,900 | 59.2% | 0.88 | -62.1% |
| `alpha_048_ethusdt_1h_ibs_reversion_0_12_0_88_0_65_200_8_lo` | ETHUSDT | 1h | long_only | -43.4% | -13.3% | 45.2% | -0.86 | -0.45 | -1.94 | -28.8% | 1,185 | 54.1% | 0.84 | +39.3% |
| `alpha_049_ethusdt_15m_ibs_reversion_0_1_0_9_0_65_96_12_lo_sl1_5t` | ETHUSDT | 15m | long_only | -94.9% | -70.2% | 95.0% | -7.75 | -6.61 | -10.91 | -67.9% | 3,336 | 43.9% | 0.51 | -54.4% |
| `alpha_050_ethusdt_1d_ibs_reversion_0_15_0_85_0_75_4_lo` | ETHUSDT | 1d | long_only | -76.8% | -21.7% | 81.9% | -0.48 | -0.42 | -0.77 | -31.8% | 148 | 51.4% | 0.73 | +222.8% |
| `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | long_short | +6.9% | +2.7% | 16.1% | 0.27 | -0.36 | 1.31 | +15.7% | 772 | 43.9% | 1.05 | +53.6% |
| `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | long_short | -15.0% | -6.4% | 24.3% | -1.13 | -2.43 | 2.27 | +8.9% | 435 | 39.8% | 0.80 | +53.6% |
| `alpha_053_xauusd_30m_asia_range_breakout_0_7_20_lo` | XAUUSD | 30m | long_only | -14.0% | -4.9% | 17.2% | -0.55 | -0.35 | -0.92 | -8.4% | 532 | 44.5% | 0.89 | +80.6% |
| `alpha_054_xauusd_1h_session_time_7_15_long_inside_lo` | XAUUSD | 1h | long_only | -27.3% | -7.7% | 30.7% | -0.59 | -0.33 | -1.00 | -19.8% | 1,460 | 46.9% | 0.91 | +102.2% |
| `alpha_055_xauusd_1h_session_time_13_20_short_inside_so` | XAUUSD | 1h | short_only | -25.1% | -7.0% | 43.8% | -0.56 | -1.73 | 0.97 | +18.6% | 1,460 | 45.3% | 0.92 | +102.2% |
| `alpha_056_ethusdt_1h_session_time_0_8_long_inside_lo` | ETHUSDT | 1h | long_only | -70.4% | -26.3% | 74.8% | -0.88 | -0.25 | -2.57 | -58.1% | 1,460 | 48.4% | 0.87 | +39.3% |
| `alpha_057_ethusdt_1h_session_time_8_16_long_inside_lo` | ETHUSDT | 1h | long_only | -89.2% | -42.6% | 90.2% | -1.38 | -1.21 | -1.71 | -60.6% | 1,460 | 45.0% | 0.82 | +39.3% |
| `alpha_058_ethusdt_1h_session_time_20_4_long_inside_lo` | ETHUSDT | 1h | long_only | -36.7% | -10.8% | 53.4% | -0.17 | 0.30 | -1.34 | -44.1% | 1,461 | 48.2% | 0.97 | +39.3% |
| `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls` | ETHUSDT | 15m | long_short | +98.5% | +32.1% | 41.7% | 0.83 | 1.04 | 0.21 | +0.6% | 825 | 45.0% | 1.15 | -54.4% |
| `alpha_060_ethusdt_30m_asia_range_breakout_0_7_21_2_5_ls_sl2tp4` | ETHUSDT | 30m | long_short | -55.0% | -23.3% | 60.1% | -0.89 | -0.74 | -1.23 | -27.7% | 681 | 41.0% | 0.86 | -17.3% |
| `alpha_271_nasdaq_4h_kalman_efficiency_trend_16_4_0_25_lo` | NASDAQ | 4h | long_only | +25.1% | +12.0% | 12.3% | 1.05 | 0.82 | 1.65 | +10.5% | 36 | 36.1% | 1.88 | +26.9% |
| `alpha_272_nasdaq_4h_liquidity_sweep_reversal_20_0_28_8_lo` | NASDAQ | 4h | long_only | +10.3% | +5.1% | 16.8% | 0.44 | 0.94 | -0.56 | -5.2% | 59 | 62.7% | 1.32 | +26.9% |
| `alpha_273_nasdaq_1h_session_time_13_20_long_inside_lo` | NASDAQ | 1h | long_only | -4.9% | -2.5% | 23.6% | -0.04 | 0.36 | -1.06 | -11.4% | 497 | 52.5% | 0.99 | +26.9% |
| `alpha_274_nasdaq_1h_asia_range_breakout_0_7_20_ls` | NASDAQ | 1h | long_short | -20.3% | -10.9% | 28.4% | -0.55 | -0.63 | -0.37 | -4.4% | 483 | 48.6% | 0.90 | +26.9% |
| `alpha_275_nasdaq_1h_impulse_efficiency_3_20_1_6_0_68_8_continuat` | NASDAQ | 1h | long_only | +13.9% | +6.8% | 10.8% | 0.69 | 1.19 | -0.30 | -2.4% | 293 | 50.5% | 1.19 | +26.9% |
| `alpha_276_nasdaq_30m_bollinger_reversion_20_2_0_0_0_lo` | NASDAQ | 30m | long_only | -5.8% | -5.8% | 9.8% | -1.57 | -1.80 | -1.33 | -2.2% | 38 | 57.9% | 0.68 | -12.7% |
| `alpha_277_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 30m | long_only | -6.5% | -6.5% | 10.8% | -2.85 | -7.50 | 2.71 | +2.6% | 166 | 29.5% | 0.73 | -12.7% |
| `alpha_278_nasdaq_15m_asia_range_breakout_0_7_20_lo` | NASDAQ | 15m | long_only | +0.2% | +0.2% | 4.9% | 0.16 | 0.48 | -0.13 | -0.3% | 21 | 52.4% | 1.05 | -12.7% |
| `alpha_279_nasdaq_15m_heiken_ma_cross_ema_12_34_lo` | NASDAQ | 15m | long_only | +1.8% | +1.8% | 8.5% | 0.79 | 0.29 | 1.38 | +1.5% | 47 | 27.7% | 1.15 | -12.7% |
| `alpha_280_nasdaq_5m_heiken_ma_cross_ema_18_54_lo` | NASDAQ | 5m | long_only | +0.4% | +0.4% | 5.9% | 0.25 | -0.85 | 1.65 | +1.7% | 91 | 35.2% | 1.04 | -12.7% |
| `alpha_281_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 4h | long_only | -10.8% | -5.6% | 18.0% | -0.52 | -0.78 | 0.01 | -0.3% | 329 | 35.9% | 0.88 | +26.9% |
| `alpha_282_nasdaq_4h_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 4h | long_only | -17.4% | -9.3% | 21.7% | -0.77 | -0.52 | -1.30 | -9.6% | 195 | 45.6% | 0.78 | +26.9% |
| `alpha_283_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 4h | long_only | -3.7% | -1.9% | 12.4% | -0.19 | -0.19 | -0.21 | -0.8% | 40 | 47.5% | 0.86 | +26.9% |
| `alpha_284_nasdaq_4h_kalman_efficiency_trend_12_3_0_25_3_30_lo` | NASDAQ | 4h | long_only | +13.6% | +6.7% | 12.8% | 0.61 | 0.40 | 1.17 | +7.5% | 46 | 32.6% | 1.40 | +26.9% |
| `alpha_285_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 4h | long_only | +2.7% | +1.3% | 15.8% | 0.17 | 0.78 | -0.99 | -8.2% | 73 | 57.5% | 1.09 | +26.9% |
| `alpha_286_nasdaq_4h_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 4h | long_only | -1.0% | -0.5% | 4.4% | -0.14 | -0.17 | 0.00 | +0.0% | 6 | 50.0% | 0.84 | +26.9% |
| `alpha_287_nasdaq_4h_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 4h | long_only | -3.9% | -2.0% | 11.9% | -0.22 | -0.64 | 0.56 | +2.8% | 221 | 38.0% | 0.94 | +26.9% |
| `alpha_288_nasdaq_4h_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 4h | long_short | -33.2% | -18.5% | 36.2% | -1.33 | -1.01 | -2.00 | -17.4% | 399 | 42.4% | 0.76 | +26.9% |
| `alpha_289_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 4h | long_short | -7.7% | -4.0% | 15.5% | -0.34 | -0.06 | -1.12 | -6.1% | 87 | 47.1% | 0.85 | +26.9% |
| `alpha_290_nasdaq_4h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | NASDAQ | 4h | long_short | -24.4% | -13.2% | 32.7% | -0.64 | -0.62 | -0.67 | -9.1% | 94 | 27.7% | 0.76 | +26.9% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_277_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 30m | 2.71 | +2.6% | 10.8% | 166 | 0.00 | `2026-11-25` |
| **#2** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#3** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#4** | `alpha_280_nasdaq_5m_heiken_ma_cross_ema_18_54_lo` | NASDAQ | 5m | 1.65 | +1.7% | 5.9% | 91 | 0.09 | `2026-11-25` |
| **#5** | `alpha_271_nasdaq_4h_kalman_efficiency_trend_16_4_0_25_lo` | NASDAQ | 4h | 1.65 | +10.5% | 12.3% | 36 | 0.00 | `2026-11-25` |
| **#6** | `alpha_279_nasdaq_15m_heiken_ma_cross_ema_12_34_lo` | NASDAQ | 15m | 1.38 | +1.5% | 8.5% | 47 | 0.12 | `2026-11-25` |
| **#7** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |
| **#8** | `alpha_241_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_lo` | XAUUSD | 1d | 1.27 | +27.5% | 8.7% | 45 | 0.00 | `2026-12-01` |
| **#9** | `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | 1.25 | +47.9% | 25.4% | 610 | 0.00 | `2026-11-29` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_030_ethusdt_1d_momentum_roc_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_046_ethusdt_1d_ibs_reversion_0_2_0_8_0_7_0_3_100_5_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_038_ethusdt_4h_donchian_breakout_20_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_037_ethusdt_1h_donchian_breakout_24_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_023_xauusd_4h_momentum_roc_48_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_039_ethusdt_1d_donchian_breakout_20_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_025_xauusd_30m_momentum_roc_28_0_25_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_281_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_033_xauusd_1h_donchian_breakout_40_15_14_0_9_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_035_xauusd_15m_donchian_breakout_60_20_14_0_85_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_040_ethusdt_15m_donchian_breakout_80_20_14_0_85_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_286_nasdaq_4h_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_041_xauusd_1d_ibs_reversion_0_2_0_85_0_7_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_036_ethusdt_30m_donchian_breakout_40_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_021_xauusd_1h_momentum_roc_14_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_028_ethusdt_4h_momentum_roc_42_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_278_nasdaq_15m_asia_range_breakout_0_7_20_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_283_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_275_nasdaq_1h_impulse_efficiency_3_20_1_6_0_68_8_continuat`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_274_nasdaq_1h_asia_range_breakout_0_7_20_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_272_nasdaq_4h_liquidity_sweep_reversal_20_0_28_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_047_ethusdt_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_290_nasdaq_4h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_027_ethusdt_4h_momentum_roc_18_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_050_ethusdt_1d_ibs_reversion_0_15_0_85_0_75_4_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_026_ethusdt_1h_momentum_roc_24_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_053_xauusd_30m_asia_range_breakout_0_7_20_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_285_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_054_xauusd_1h_session_time_7_15_long_inside_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_273_nasdaq_1h_session_time_13_20_long_inside_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_289_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_044_xauusd_1h_ibs_reversion_0_12_0_88_0_6_200_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_060_ethusdt_30m_asia_range_breakout_0_7_21_2_5_ls_sl2tp4`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_282_nasdaq_4h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_276_nasdaq_30m_bollinger_reversion_20_2_0_0_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_058_ethusdt_1h_session_time_20_4_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_057_ethusdt_1h_session_time_8_16_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_043_xauusd_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_048_ethusdt_1h_ibs_reversion_0_12_0_88_0_65_200_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_288_nasdaq_4h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_056_ethusdt_1h_session_time_0_8_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_049_ethusdt_15m_ibs_reversion_0_1_0_9_0_65_96_12_lo_sl1_5t`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_045_xauusd_15m_ibs_reversion_0_1_0_9_0_65_100_12_lo_sl0_6t`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
