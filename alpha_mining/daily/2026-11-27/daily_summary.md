# Alpha_mining — Alpha Mining Daily Summary (2026-11-27)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `60` (`ETHUSDT`: 20, `NASDAQ`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4, 5]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-27 — 60 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_101_xauusd_1d_calendar_turn_x_long_lo` | XAUUSD | 1d | long_only | +13.6% | +2.1% | 18.0% | 0.28 | 0.70 | -0.09 | -4.1% | 72 | 52.8% | 1.28 | +98.9% |
| `alpha_102_xauusd_1d_calendar_turn_x_long_lo` | XAUUSD | 1d | long_only | +42.0% | +6.0% | 17.8% | 0.76 | 0.92 | 0.58 | +11.0% | 72 | 55.6% | 1.80 | +98.9% |
| `alpha_103_xauusd_1d_calendar_turn_x_long_lo` | XAUUSD | 1d | long_only | -7.1% | -1.2% | 15.3% | -0.09 | 0.20 | -0.47 | -11.4% | 312 | 52.2% | 0.96 | +98.9% |
| `alpha_104_xauusd_1d_calendar_turn_x_long_lo` | XAUUSD | 1d | long_only | -9.6% | -1.7% | 32.3% | -0.10 | -0.76 | 0.78 | +20.7% | 313 | 48.6% | 0.96 | +98.9% |
| `alpha_105_xauusd_1h_session_time_21_5_long_inside_x_lo` | XAUUSD | 1h | long_only | +33.8% | +7.6% | 14.3% | 0.87 | 0.93 | 0.92 | +14.2% | 1,044 | 52.1% | 1.19 | +104.6% |
| `alpha_106_ethusdt_1d_calendar_turn_x_long_lo` | ETHUSDT | 1d | long_only | +334.0% | +27.8% | 64.5% | 0.90 | 1.47 | -0.69 | -35.1% | 72 | 55.6% | 2.04 | +214.8% |
| `alpha_107_ethusdt_1d_calendar_turn_x_long_lo` | ETHUSDT | 1d | long_only | -35.2% | -7.0% | 59.8% | -0.19 | -0.19 | -0.23 | -8.7% | 72 | 48.6% | 0.84 | +214.8% |
| `alpha_108_ethusdt_1d_calendar_turn_x_long_lo` | ETHUSDT | 1d | long_only | -21.7% | -4.0% | 74.9% | 0.12 | 0.16 | 0.03 | -10.0% | 313 | 49.2% | 1.05 | +214.8% |
| `alpha_109_ethusdt_1d_calendar_turn_x_short_so` | ETHUSDT | 1d | short_only | -88.5% | -30.3% | 89.1% | -0.93 | -1.00 | -0.75 | -38.0% | 313 | 46.0% | 0.67 | +214.8% |
| `alpha_110_ethusdt_1h_session_time_13_21_long_inside_short_outsid` | ETHUSDT | 1h | long_short | -99.9% | -81.8% | 99.9% | -2.46 | -2.96 | -1.27 | -68.4% | 2,919 | 44.1% | 0.76 | +41.7% |
| `alpha_111_xauusd_5m_heiken_ma_cross_sma_15_45_lo` | XAUUSD | 5m | long_only | -56.1% | -42.7% | 56.6% | -2.76 | -2.27 | -4.12 | -27.6% | 2,080 | 26.7% | 0.75 | +5.1% |
| `alpha_112_xauusd_5m_donchian_breakout_60_20_lo` | XAUUSD | 5m | long_only | -32.5% | -23.3% | 34.1% | -1.83 | -1.46 | -2.88 | -14.8% | 1,115 | 30.8% | 0.80 | +5.1% |
| `alpha_113_xauusd_5m_rsi_reversion_14_25_75_50_50_ls_sl0_4tp0` | XAUUSD | 5m | long_short | -40.9% | -29.9% | 41.3% | -4.36 | -4.41 | -4.24 | -14.5% | 1,423 | 47.8% | 0.68 | +5.1% |
| `alpha_114_xauusd_5m_vol_expansion_breakout_20_2_2_12_ls` | XAUUSD | 5m | long_short | -81.8% | -68.5% | 82.0% | -7.76 | -7.44 | -8.51 | -42.4% | 4,376 | 26.4% | 0.57 | +5.1% |
| `alpha_115_xauusd_5m_asia_range_breakout_0_7_18_0_7_ls` | XAUUSD | 5m | long_short | -12.1% | -8.3% | 13.8% | -1.45 | -1.59 | -1.06 | -2.4% | 215 | 41.9% | 0.68 | +5.1% |
| `alpha_116_ethusdt_5m_donchian_breakout_72_24_ls` | ETHUSDT | 5m | long_short | -85.5% | -73.0% | 87.6% | -2.33 | -1.85 | -3.51 | -55.5% | 1,651 | 31.0% | 0.81 | -35.2% |
| `alpha_117_ethusdt_5m_bollinger_reversion_30_2_8_0_0_ls_sl1tp1_2` | ETHUSDT | 5m | long_short | -85.3% | -72.7% | 86.1% | -4.61 | -3.89 | -6.43 | -53.2% | 2,026 | 58.0% | 0.73 | -35.2% |
| `alpha_118_ethusdt_5m_vol_expansion_breakout_20_2_5_12_ls` | ETHUSDT | 5m | long_short | -46.7% | -34.7% | 58.6% | -1.22 | -0.42 | -3.53 | -35.2% | 1,209 | 37.7% | 0.87 | -35.2% |
| `alpha_119_ethusdt_5m_heiken_ma_cross_ema_18_54_lo` | ETHUSDT | 5m | long_only | -82.4% | -69.2% | 87.4% | -2.37 | -2.28 | -2.62 | -42.0% | 1,594 | 23.9% | 0.77 | -35.2% |
| `alpha_120_ethusdt_5m_rsi_reversion_14_20_80_50_50_ls_sl1_2tp0` | ETHUSDT | 5m | long_short | -46.8% | -34.8% | 46.8% | -2.27 | -2.17 | -2.56 | -17.8% | 474 | 54.6% | 0.73 | -35.2% |
| `alpha_121_xauusd_15m_ma_cross_ema_20_80_ls_sl1tp2_5` | XAUUSD | 15m | long_short | -48.1% | -23.4% | 52.8% | -1.23 | -1.51 | -0.70 | -12.4% | 1,428 | 20.5% | 0.85 | +54.1% |
| `alpha_122_xauusd_30m_donchian_breakout_30_12_lo` | XAUUSD | 30m | long_only | +8.7% | +2.8% | 22.1% | 0.26 | 0.25 | 0.27 | +2.9% | 469 | 37.1% | 1.08 | +79.9% |
| `alpha_123_xauusd_30m_donchian_breakout_50_15_lo` | XAUUSD | 30m | long_only | +26.3% | +8.1% | 24.1% | 0.58 | 0.53 | 0.69 | +9.1% | 333 | 40.8% | 1.21 | +79.9% |
| `alpha_124_xauusd_4h_ma_cross_ema_8_26_ls` | XAUUSD | 4h | long_short | +74.9% | +11.8% | 26.4% | 0.69 | 0.41 | 1.15 | +46.4% | 410 | 30.2% | 1.30 | +98.9% |
| `alpha_125_xauusd_1h_momentum_roc_48_lo` | XAUUSD | 1h | long_only | -17.4% | -4.7% | 36.8% | -0.24 | -0.72 | 0.44 | +8.5% | 1,333 | 26.5% | 0.94 | +103.9% |
| `alpha_126_ethusdt_4h_ma_cross_ema_8_26_ls` | ETHUSDT | 4h | long_short | -63.0% | -18.0% | 80.3% | -0.02 | 0.13 | -0.38 | -45.1% | 477 | 26.4% | 1.00 | -58.1% |
| `alpha_127_ethusdt_4h_ma_cross_ema_12_40_lo` | ETHUSDT | 4h | long_only | -36.5% | -8.7% | 54.8% | 0.01 | -0.02 | 0.08 | -7.3% | 160 | 21.9% | 1.03 | -58.1% |
| `alpha_128_ethusdt_30m_donchian_breakout_50_15_ls` | ETHUSDT | 30m | long_short | -64.6% | -29.2% | 74.2% | -0.46 | -0.80 | 0.37 | +6.0% | 753 | 35.6% | 0.93 | -18.0% |
| `alpha_129_ethusdt_1h_momentum_roc_48_ls` | ETHUSDT | 1h | long_short | -81.9% | -34.8% | 87.7% | -0.40 | -0.72 | 0.37 | +4.8% | 2,421 | 26.1% | 0.93 | +41.4% |
| `alpha_130_ethusdt_1h_ma_cross_ema_20_60_ls_sl3tp7_5` | ETHUSDT | 1h | long_short | -55.5% | -18.3% | 79.7% | -0.24 | 0.09 | -0.95 | -48.3% | 638 | 25.6% | 0.95 | +41.4% |
| `alpha_131_xauusd_1d_donchian_breakout_20_10_lo` | XAUUSD | 1d | long_only | +51.8% | +7.2% | 21.3% | 0.57 | 0.39 | 0.86 | +30.6% | 29 | 37.9% | 2.27 | +98.2% |
| `alpha_132_xauusd_1d_ma_cross_sma_20_60_lo` | XAUUSD | 1d | long_only | +83.7% | +10.7% | 20.1% | 0.75 | 0.48 | 1.17 | +51.3% | 16 | 43.8% | 4.35 | +98.2% |
| `alpha_133_xauusd_1d_rsi_regime_14_55_48_42_lo` | XAUUSD | 1d | long_only | +41.0% | +5.9% | 30.1% | 0.47 | 0.66 | 0.25 | +5.4% | 56 | 32.1% | 1.63 | +98.2% |
| `alpha_134_xauusd_4h_bollinger_reversion_20_2_2_0_2_lo` | XAUUSD | 4h | long_only | +5.0% | +1.0% | 17.7% | 0.15 | 0.42 | -0.16 | -4.6% | 173 | 67.6% | 1.09 | +98.9% |
| `alpha_135_xauusd_1h_session_time_20_4_long_inside_short_outside` | XAUUSD | 1h | long_short | -46.3% | -14.4% | 54.7% | -0.74 | -1.58 | 0.33 | +6.3% | 2,921 | 46.9% | 0.92 | +103.9% |
| `alpha_136_ethusdt_1d_ma_cross_sma_20_50_lo` | ETHUSDT | 1d | long_only | +70.5% | +9.3% | 53.0% | 0.42 | 0.35 | 0.59 | +33.5% | 21 | 52.4% | 1.82 | +214.3% |
| `alpha_137_ethusdt_1d_ma_cross_ema_7_21_ls` | ETHUSDT | 1d | long_short | +57.0% | +7.8% | 84.3% | 0.44 | -0.05 | 1.84 | +395.0% | 87 | 29.9% | 1.34 | +214.3% |
| `alpha_138_ethusdt_1d_donchian_breakout_30_15_lo` | ETHUSDT | 1d | long_only | +263.9% | +24.0% | 59.9% | 0.68 | 0.84 | 0.17 | -0.3% | 23 | 52.2% | 2.62 | +214.3% |
| `alpha_139_ethusdt_1d_heiken_ma_cross_ema_5_15_ls` | ETHUSDT | 1d | long_short | +120.4% | +14.1% | 82.2% | 0.54 | 0.40 | 0.98 | +107.2% | 120 | 27.5% | 1.46 | +214.3% |
| `alpha_140_ethusdt_4h_rsi_regime_21_55_50_45_lo` | ETHUSDT | 4h | long_only | -3.3% | -0.7% | 52.6% | 0.18 | 0.34 | -0.24 | -21.3% | 208 | 24.5% | 1.11 | -58.1% |
| `alpha_311_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 1d | long_only | +9.4% | +16.9% | 3.7% | 1.82 | 1.54 | 2.63 | +3.5% | 19 | 42.1% | 2.55 | +18.4% |
| `alpha_312_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 1d | long_only | -2.0% | -3.4% | 6.2% | -0.31 | 0.94 | -2.65 | -5.1% | 11 | 63.6% | 0.79 | +18.4% |
| `alpha_313_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +2.0% | +3.5% | 4.3% | 0.50 | 0.52 | 0.46 | +0.5% | 5 | 40.0% | 2.96 | +18.4% |
| `alpha_314_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_lo` | NASDAQ | 1d | long_only | +2.4% | +4.2% | 10.0% | 0.41 | 1.22 | -2.09 | -3.4% | 3 | 33.3% | 1.56 | +18.4% |
| `alpha_315_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 1d | long_only | +9.8% | +17.7% | 4.0% | 1.44 | 1.50 | 1.33 | +2.7% | 6 | 66.7% | 4.86 | +18.4% |
| `alpha_316_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 1d | long_only | -2.2% | -3.9% | 7.9% | -0.25 | -0.19 | -0.95 | -0.7% | 2 | 0.0% | 0.00 | +18.4% |
| `alpha_317_nasdaq_1d_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 1d | long_only | +0.2% | +0.3% | 5.6% | 0.08 | -0.86 | 2.15 | +2.7% | 17 | 35.3% | 1.05 | +18.4% |
| `alpha_318_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 1d | long_short | -8.6% | -14.6% | 12.1% | -1.22 | 0.08 | -3.71 | -8.7% | 19 | 52.6% | 0.49 | +18.4% |
| `alpha_319_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | -1.8% | -3.1% | 5.5% | -0.29 | -0.52 | 0.46 | +0.5% | 8 | 37.5% | 0.66 | +18.4% |
| `alpha_320_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls` | NASDAQ | 1d | long_short | -1.6% | -2.8% | 17.0% | -0.11 | 0.07 | -0.59 | -1.5% | 5 | 40.0% | 0.90 | +18.4% |
| `alpha_321_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 1d | long_short | +6.3% | +11.2% | 9.7% | 0.75 | 0.68 | 0.96 | +2.0% | 11 | 54.5% | 1.64 | +18.4% |
| `alpha_322_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 1d | long_short | -2.2% | -3.9% | 7.9% | -0.25 | -0.19 | -0.95 | -0.7% | 2 | 0.0% | 0.00 | +18.4% |
| `alpha_323_nasdaq_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1d | long_only | +7.5% | +13.4% | 4.1% | 1.32 | 2.10 | -0.77 | -1.2% | 6 | 66.7% | 6.88 | +18.4% |
| `alpha_324_nasdaq_1d_hurst_variance_regime_3_36_0_16_1_8_lo` | NASDAQ | 1d | long_only | -3.8% | -6.5% | 7.5% | -0.97 | 1.14 | -4.23 | -6.1% | 7 | 42.9% | 0.51 | +18.4% |
| `alpha_325_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +0.7% | +1.3% | 5.9% | 0.19 | -0.02 | 0.61 | +0.9% | 4 | 25.0% | 2.11 | +18.4% |
| `alpha_326_nasdaq_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo` | NASDAQ | 1d | long_only | -0.2% | -0.4% | 11.3% | 0.02 | 0.72 | -2.09 | -3.4% | 3 | 33.3% | 1.01 | +18.4% |
| `alpha_327_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_lo` | NASDAQ | 1d | long_only | +7.0% | +12.6% | 6.5% | 0.93 | 1.27 | 0.14 | +0.2% | 5 | 60.0% | 2.04 | +18.4% |
| `alpha_328_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +18.4% |
| `alpha_329_nasdaq_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1d | long_only | +1.3% | +2.2% | 4.1% | 0.34 | 0.23 | 0.61 | +0.7% | 3 | 66.7% | 19.75 | +18.4% |
| `alpha_330_nasdaq_1d_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 1d | long_short | -8.3% | -14.0% | 10.7% | -1.79 | 0.75 | -5.46 | -10.0% | 11 | 36.4% | 0.35 | +18.4% |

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

- `alpha_311_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `TRADES_LT_30`
- `alpha_317_nasdaq_1d_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `TRADES_LT_30`
- `alpha_137_ethusdt_1d_ma_cross_ema_7_21_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_315_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_132_xauusd_1d_ma_cross_sma_20_60_lo`: เหตุผล `TRADES_LT_30`
- `alpha_139_ethusdt_1d_heiken_ma_cross_ema_5_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_321_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_131_xauusd_1d_donchian_breakout_20_10_lo`: เหตุผล `TRADES_LT_30`
- `alpha_329_nasdaq_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `TRADES_LT_30`
- `alpha_325_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_136_ethusdt_1d_ma_cross_sma_20_50_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_313_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_319_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_128_ethusdt_30m_donchian_breakout_50_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_129_ethusdt_1h_momentum_roc_48_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_135_xauusd_1h_session_time_20_4_long_inside_short_outside`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_138_ethusdt_1d_donchian_breakout_30_15_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_327_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `TRADES_LT_30`
- `alpha_127_ethusdt_4h_ma_cross_ema_12_40_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_108_ethusdt_1d_calendar_turn_x_long_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_328_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_101_xauusd_1d_calendar_turn_x_long_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_134_xauusd_4h_bollinger_reversion_20_2_2_0_2_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_107_ethusdt_1d_calendar_turn_x_long_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_140_ethusdt_4h_rsi_regime_21_55_50_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_126_ethusdt_4h_ma_cross_ema_8_26_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_103_xauusd_1d_calendar_turn_x_long_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_320_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_106_ethusdt_1d_calendar_turn_x_long_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_121_xauusd_15m_ma_cross_ema_20_80_ls_sl1tp2_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_109_ethusdt_1d_calendar_turn_x_short_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_323_nasdaq_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_130_ethusdt_1h_ma_cross_ema_20_60_ls_sl3tp7_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_316_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_322_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_115_xauusd_5m_asia_range_breakout_0_7_18_0_7_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_110_ethusdt_1h_session_time_13_21_long_inside_short_outsid`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_314_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_326_nasdaq_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_120_ethusdt_5m_rsi_reversion_14_20_80_50_50_ls_sl1_2tp0`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_119_ethusdt_5m_heiken_ma_cross_ema_18_54_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_312_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_112_xauusd_5m_donchian_breakout_60_20_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_116_ethusdt_5m_donchian_breakout_72_24_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_118_ethusdt_5m_vol_expansion_breakout_20_2_5_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_318_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_111_xauusd_5m_heiken_ma_cross_sma_15_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_324_nasdaq_1d_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_113_xauusd_5m_rsi_reversion_14_25_75_50_50_ls_sl0_4tp0`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_330_nasdaq_1d_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_117_ethusdt_5m_bollinger_reversion_30_2_8_0_0_ls_sl1tp1_2`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_114_xauusd_5m_vol_expansion_breakout_20_2_2_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
