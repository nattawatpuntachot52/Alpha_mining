# Alpha_mining — Alpha Mining Daily Summary (2026-11-26)

- **Generated (UTC):** `2026-12-01T16:12:33Z`
- **Models Tested Today:** `60` (`ETHUSDT`: 20, `NASDAQ`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4, 5]` | **Cumulative Trials (`N_trials`):** `310`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=310` trials = `0.355045`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses `NQ=F` futures via Yahoo Finance (2 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-26 — 60 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_061_xauusd_1h_impulse_efficiency_3_20_1_8_0_7_10_continuat` | XAUUSD | 1h | long_short | -57.3% | -19.2% | 59.2% | -1.91 | -2.64 | -0.80 | -13.1% | 1,274 | 40.1% | 0.76 | +102.8% |
| `alpha_062_xauusd_1h_impulse_efficiency_3_20_2_2_0_8_12_reversal` | XAUUSD | 1h | long_short | -27.6% | -7.8% | 34.7% | -0.97 | -0.73 | -1.42 | -15.6% | 825 | 51.1% | 0.86 | +102.8% |
| `alpha_063_xauusd_15m_impulse_efficiency_4_30_2_2_0_75_16_continu` | XAUUSD | 15m | long_short | -50.8% | -25.0% | 53.0% | -2.75 | -2.56 | -3.17 | -23.8% | 1,511 | 37.0% | 0.77 | +54.2% |
| `alpha_064_xauusd_30m_impulse_efficiency_3_24_2_0_0_75_12_continu` | XAUUSD | 30m | long_only | -11.7% | -4.1% | 23.1% | -0.50 | -0.06 | -1.40 | -10.5% | 690 | 41.7% | 0.92 | +79.1% |
| `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | long_short | +16.7% | +3.1% | 35.5% | 0.32 | -0.52 | 1.79 | +44.6% | 481 | 44.5% | 1.08 | +97.6% |
| `alpha_066_ethusdt_1h_impulse_efficiency_3_20_2_2_0_78_12_reversa` | ETHUSDT | 1h | long_short | -80.6% | -33.7% | 82.8% | -1.42 | -1.80 | -0.61 | -22.2% | 1,000 | 48.6% | 0.81 | +39.3% |
| `alpha_067_ethusdt_15m_impulse_efficiency_4_30_2_4_0_78_16_contin` | ETHUSDT | 15m | long_short | -79.5% | -47.5% | 81.4% | -1.78 | -1.45 | -2.74 | -46.1% | 1,401 | 40.6% | 0.83 | -54.4% |
| `alpha_068_ethusdt_30m_impulse_efficiency_3_24_2_0_0_75_12_contin` | ETHUSDT | 30m | long_short | -77.5% | -39.1% | 81.9% | -1.12 | -1.04 | -1.33 | -39.0% | 1,662 | 40.8% | 0.89 | -14.1% |
| `alpha_069_ethusdt_4h_impulse_efficiency_3_20_1_8_0_75_12_continu` | ETHUSDT | 4h | long_short | +27.0% | +4.9% | 58.7% | 0.31 | -0.12 | 1.29 | +83.0% | 438 | 41.8% | 1.08 | -59.2% |
| `alpha_070_ethusdt_1h_impulse_efficiency_6_24_2_0_0_7_18_continua` | ETHUSDT | 1h | long_only | +66.5% | +13.6% | 34.2% | 0.56 | 0.87 | -0.17 | -11.0% | 326 | 46.9% | 1.20 | +39.3% |
| `alpha_071_xauusd_1d_rsi_reversion_2_10_90_65_35_lo` | XAUUSD | 1d | long_only | -9.0% | -1.6% | 18.9% | -0.13 | -0.34 | 0.14 | +1.8% | 92 | 62.0% | 0.90 | +98.6% |
| `alpha_072_xauusd_4h_rsi_reversion_3_15_85_60_40_lo` | XAUUSD | 4h | long_only | +0.3% | +0.1% | 18.2% | 0.05 | 0.39 | -0.32 | -7.4% | 322 | 66.2% | 1.02 | +99.2% |
| `alpha_073_xauusd_1h_rsi_reversion_14_28_72_55_45_ls` | XAUUSD | 1h | long_short | -28.5% | -8.1% | 44.3% | -0.48 | 0.11 | -1.38 | -29.7% | 310 | 57.4% | 0.81 | +104.4% |
| `alpha_074_xauusd_1h_rsi_regime_14_58_50_42_lo` | XAUUSD | 1h | long_only | -7.9% | -2.0% | 33.1% | -0.10 | -0.48 | 0.43 | +7.6% | 790 | 28.4% | 0.97 | +104.4% |
| `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | long_short | +79.4% | +12.4% | 25.4% | 0.76 | 0.51 | 1.17 | +43.9% | 609 | 32.8% | 1.28 | +99.2% |
| `alpha_076_ethusdt_1d_rsi_reversion_2_10_90_65_35_lo` | ETHUSDT | 1d | long_only | -24.8% | -4.6% | 62.0% | 0.12 | 0.08 | 0.24 | +2.9% | 99 | 63.6% | 1.03 | +223.6% |
| `alpha_077_ethusdt_4h_rsi_reversion_4_20_80_55_45_ls` | ETHUSDT | 4h | long_short | -86.4% | -33.0% | 90.5% | -0.52 | -0.30 | -1.06 | -61.2% | 607 | 63.1% | 0.85 | -59.2% |
| `alpha_078_ethusdt_1h_rsi_reversion_14_25_75_50_50_ls_sl2_5tp0` | ETHUSDT | 1h | long_short | -71.0% | -26.6% | 76.5% | -1.48 | -1.80 | -0.75 | -18.7% | 284 | 48.6% | 0.69 | +39.3% |
| `alpha_079_ethusdt_4h_rsi_regime_14_55_50_45_ls` | ETHUSDT | 4h | long_short | -59.1% | -16.4% | 76.4% | -0.02 | 0.02 | -0.11 | -27.4% | 657 | 26.5% | 1.00 | -59.2% |
| `alpha_080_ethusdt_1d_rsi_regime_14_55_48_42_lo` | ETHUSDT | 1d | long_only | +795.6% | +44.2% | 53.8% | 0.96 | 0.91 | 1.13 | +107.2% | 45 | 33.3% | 2.74 | +223.6% |
| `alpha_081_xauusd_30m_heiken_ma_cross_sma_12_26_lo` | XAUUSD | 30m | long_only | +4.9% | +1.6% | 28.2% | 0.18 | 0.13 | 0.26 | +2.9% | 1,149 | 32.8% | 1.03 | +80.5% |
| `alpha_082_xauusd_1h_heiken_ma_cross_ema_9_21_ls` | XAUUSD | 1h | long_short | -34.4% | -10.0% | 55.8% | -0.39 | -1.59 | 1.11 | +40.6% | 1,536 | 26.2% | 0.92 | +104.4% |
| `alpha_083_xauusd_4h_heiken_ma_cross_ema_8_21_lo` | XAUUSD | 4h | long_only | +88.8% | +13.6% | 21.8% | 0.95 | 0.94 | 1.01 | +29.6% | 216 | 33.8% | 1.64 | +99.2% |
| `alpha_084_xauusd_1h_ma_cross_ema_12_48_lo` | XAUUSD | 1h | long_only | +51.6% | +11.0% | 22.4% | 0.78 | 0.77 | 0.84 | +19.3% | 439 | 28.9% | 1.31 | +104.4% |
| `alpha_085_xauusd_1d_ma_cross_ema_10_50_lo` | XAUUSD | 1d | long_only | +118.4% | +13.9% | 15.2% | 0.94 | 0.79 | 1.23 | +53.9% | 25 | 40.0% | 5.10 | +98.6% |
| `alpha_086_ethusdt_15m_ma_cross_sma_28_101_lo` | ETHUSDT | 15m | long_only | -30.5% | -13.7% | 54.5% | -0.05 | -0.18 | 0.35 | +4.8% | 545 | 32.8% | 0.99 | -54.1% |
| `alpha_087_ethusdt_1h_ma_cross_ema_12_36_ls` | ETHUSDT | 1h | long_short | -58.3% | -19.6% | 70.3% | -0.08 | 0.15 | -0.62 | -47.7% | 1,082 | 25.1% | 0.99 | +40.4% |
| `alpha_088_ethusdt_1h_heiken_ma_cross_ema_9_26_ls` | ETHUSDT | 1h | long_short | -85.2% | -38.0% | 88.4% | -0.49 | -0.48 | -0.52 | -45.4% | 1,425 | 25.3% | 0.92 | +40.4% |
| `alpha_089_ethusdt_4h_heiken_ma_cross_ema_8_21_ls` | ETHUSDT | 4h | long_short | -74.9% | -24.1% | 84.5% | -0.14 | 0.11 | -0.76 | -62.0% | 521 | 26.5% | 0.97 | -58.9% |
| `alpha_090_ethusdt_1d_ma_cross_ema_10_30_lo` | ETHUSDT | 1d | long_only | +51.5% | +7.2% | 71.2% | 0.39 | 0.16 | 1.01 | +89.2% | 35 | 34.3% | 1.47 | +226.0% |
| `alpha_091_xauusd_15m_bollinger_reversion_20_2_2_0_0_ls_sl0_6tp0` | XAUUSD | 15m | long_short | -48.3% | -23.5% | 55.9% | -2.34 | -1.82 | -3.51 | -26.3% | 2,706 | 60.9% | 0.83 | +55.4% |
| `alpha_092_xauusd_1h_bollinger_reversion_20_2_0_0_0_lo` | XAUUSD | 1h | long_only | -9.2% | -2.4% | 32.0% | -0.15 | 0.97 | -1.25 | -25.3% | 623 | 68.7% | 0.95 | +104.4% |
| `alpha_093_xauusd_5m_bollinger_reversion_30_2_5_0_0_ls_sl0_35tp0` | XAUUSD | 5m | long_short | -65.3% | -51.1% | 65.4% | -7.20 | -7.38 | -7.03 | -30.5% | 2,651 | 51.9% | 0.66 | +6.2% |
| `alpha_094_xauusd_1h_vol_expansion_breakout_14_1_6_8_ls` | XAUUSD | 1h | long_short | -40.4% | -12.1% | 46.9% | -0.99 | -1.74 | 0.21 | +2.4% | 869 | 40.9% | 0.80 | +104.4% |
| `alpha_095_xauusd_30m_vol_expansion_breakout_20_1_8_10_lo` | XAUUSD | 30m | long_only | -10.2% | -3.5% | 27.8% | -0.39 | -0.29 | -0.56 | -6.3% | 467 | 44.3% | 0.91 | +80.5% |
| `alpha_096_ethusdt_1h_bollinger_reversion_20_2_2_0_0_ls_sl2_5tp0` | ETHUSDT | 1h | long_short | -77.7% | -31.3% | 79.2% | -1.04 | -0.89 | -1.37 | -44.2% | 1,178 | 61.4% | 0.87 | +40.4% |
| `alpha_097_ethusdt_4h_bollinger_reversion_20_2_0_0_0_lo` | ETHUSDT | 4h | long_only | -76.3% | -25.0% | 81.8% | -0.52 | -0.70 | -0.08 | -15.1% | 200 | 64.5% | 0.73 | -58.9% |
| `alpha_098_ethusdt_15m_bollinger_reversion_24_2_5_0_0_ls_sl1_5tp2` | ETHUSDT | 15m | long_short | -88.5% | -58.4% | 89.0% | -2.65 | -2.31 | -3.63 | -53.4% | 1,906 | 58.5% | 0.79 | -54.1% |
| `alpha_099_ethusdt_1h_vol_expansion_breakout_14_1_8_8_ls` | ETHUSDT | 1h | long_short | -13.1% | -3.4% | 41.6% | 0.05 | 0.09 | -0.05 | -8.0% | 782 | 45.4% | 1.01 | +40.4% |
| `alpha_100_ethusdt_4h_vol_expansion_breakout_14_1_6_8_ls` | ETHUSDT | 4h | long_short | +36.4% | +6.4% | 41.1% | 0.35 | 0.35 | 0.35 | +9.9% | 322 | 46.9% | 1.13 | -58.9% |
| `alpha_291_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 5m | long_only | -34.1% | -34.1% | 34.2% | -12.95 | -12.24 | -14.34 | -15.3% | 1,004 | 21.7% | 0.45 | -12.7% |
| `alpha_292_nasdaq_5m_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 5m | long_only | -30.0% | -30.0% | 32.2% | -13.41 | -15.62 | -12.13 | -13.7% | 682 | 30.5% | 0.47 | -12.7% |
| `alpha_293_nasdaq_5m_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 5m | long_only | -0.2% | -0.2% | 2.9% | -0.07 | 1.28 | -4.10 | -1.7% | 181 | 47.5% | 1.00 | -12.7% |
| `alpha_294_nasdaq_5m_kalman_efficiency_trend_12_3_0_25_3_30_lo` | NASDAQ | 5m | long_only | -4.8% | -4.8% | 9.1% | -1.94 | -2.74 | -1.03 | -1.2% | 122 | 27.9% | 0.79 | -12.7% |
| `alpha_295_nasdaq_5m_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 5m | long_only | -15.4% | -15.4% | 16.6% | -6.45 | -5.25 | -8.46 | -8.9% | 324 | 42.0% | 0.62 | -12.7% |
| `alpha_296_nasdaq_5m_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 5m | long_only | -0.3% | -0.3% | 3.6% | -0.28 | -2.48 | 1.61 | +0.7% | 29 | 51.7% | 0.95 | -12.7% |
| `alpha_297_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 5m | long_only | -22.9% | -22.9% | 23.0% | -12.33 | -12.04 | -12.90 | -9.4% | 633 | 20.5% | 0.46 | -12.7% |
| `alpha_298_nasdaq_5m_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 5m | long_short | -44.5% | -44.5% | 45.7% | -16.05 | -18.37 | -14.01 | -20.0% | 1,407 | 33.8% | 0.55 | -12.7% |
| `alpha_299_nasdaq_5m_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 5m | long_short | -0.5% | -0.5% | 3.6% | -0.22 | 1.45 | -4.11 | -2.4% | 294 | 48.0% | 0.99 | -12.7% |
| `alpha_300_nasdaq_5m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | NASDAQ | 5m | long_short | -5.5% | -5.5% | 9.5% | -1.30 | -1.67 | -0.60 | -1.0% | 269 | 29.0% | 0.90 | -12.7% |
| `alpha_301_nasdaq_5m_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 5m | long_short | -20.6% | -20.6% | 22.0% | -7.37 | -9.24 | -5.74 | -7.9% | 609 | 43.7% | 0.68 | -12.7% |
| `alpha_302_nasdaq_5m_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 5m | long_short | -0.6% | -0.6% | 5.9% | -0.21 | -5.00 | 2.86 | +3.0% | 65 | 52.3% | 0.96 | -12.7% |
| `alpha_303_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 5m | long_only | -10.5% | -10.5% | 14.4% | -3.67 | -5.21 | -0.72 | -0.8% | 266 | 59.4% | 0.69 | -12.7% |
| `alpha_304_nasdaq_5m_hurst_variance_regime_3_36_0_16_1_8_lo` | NASDAQ | 5m | long_only | -24.9% | -24.9% | 26.3% | -12.93 | -16.16 | -11.02 | -10.9% | 555 | 28.8% | 0.47 | -12.7% |
| `alpha_305_nasdaq_5m_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 5m | long_only | +1.8% | +1.8% | 3.7% | 1.03 | 0.97 | 1.17 | +0.6% | 164 | 56.7% | 1.11 | -12.7% |
| `alpha_306_nasdaq_5m_kalman_efficiency_trend_12_3_0_4_3_30_lo` | NASDAQ | 5m | long_only | -2.6% | -2.6% | 7.7% | -1.14 | -3.63 | 2.52 | +2.1% | 98 | 29.6% | 0.87 | -12.7% |
| `alpha_307_nasdaq_5m_liquidity_sweep_reversal_16_0_28_10_lo` | NASDAQ | 5m | long_only | -19.9% | -19.9% | 23.1% | -7.32 | -7.35 | -7.28 | -7.7% | 259 | 44.0% | 0.53 | -12.7% |
| `alpha_308_nasdaq_5m_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 5m | long_only | -0.4% | -0.4% | 2.3% | -0.52 | 0.41 | -1.65 | -0.5% | 15 | 33.3% | 0.89 | -12.7% |
| `alpha_309_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 5m | long_only | -12.1% | -12.1% | 14.2% | -4.22 | -5.08 | -2.25 | -1.9% | 238 | 63.5% | 0.62 | -12.7% |
| `alpha_310_nasdaq_5m_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 5m | long_short | -37.6% | -37.6% | 38.5% | -13.85 | -17.04 | -11.47 | -16.5% | 1,148 | 32.3% | 0.56 | -12.7% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_302_nasdaq_5m_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 5m | 2.86 | +3.0% | 5.9% | 65 | 0.00 | `2026-11-26` |
| **#2** | `alpha_277_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 30m | 2.71 | +2.6% | 10.8% | 166 | 0.00 | `2026-11-25` |
| **#3** | `alpha_306_nasdaq_5m_kalman_efficiency_trend_12_3_0_4_3_30_lo` | NASDAQ | 5m | 2.52 | +2.1% | 7.7% | 98 | 0.00 | `2026-11-26` |
| **#4** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#5** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#6** | `alpha_280_nasdaq_5m_heiken_ma_cross_ema_18_54_lo` | NASDAQ | 5m | 1.65 | +1.7% | 5.9% | 91 | 0.00 | `2026-11-25` |
| **#7** | `alpha_271_nasdaq_4h_kalman_efficiency_trend_16_4_0_25_lo` | NASDAQ | 4h | 1.65 | +10.5% | 12.3% | 36 | 0.00 | `2026-11-25` |
| **#8** | `alpha_279_nasdaq_15m_heiken_ma_cross_ema_12_34_lo` | NASDAQ | 15m | 1.38 | +1.5% | 8.5% | 47 | 0.01 | `2026-11-25` |
| **#9** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_296_nasdaq_5m_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_069_ethusdt_4h_impulse_efficiency_3_20_1_8_0_75_12_continu`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_085_xauusd_1d_ma_cross_ema_10_50_lo`: เหตุผล `TRADES_LT_30`
- `alpha_080_ethusdt_1d_rsi_regime_14_55_48_42_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_082_xauusd_1h_heiken_ma_cross_ema_9_21_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_090_ethusdt_1d_ma_cross_ema_10_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_086_ethusdt_15m_ma_cross_sma_28_101_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_076_ethusdt_1d_rsi_reversion_2_10_90_65_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_099_ethusdt_1h_vol_expansion_breakout_14_1_8_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_097_ethusdt_4h_bollinger_reversion_20_2_0_0_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_079_ethusdt_4h_rsi_regime_14_55_50_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_070_ethusdt_1h_impulse_efficiency_6_24_2_0_0_7_18_continua`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_072_xauusd_4h_rsi_reversion_3_15_85_60_40_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_088_ethusdt_1h_heiken_ma_cross_ema_9_26_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_095_xauusd_30m_vol_expansion_breakout_20_1_8_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_300_nasdaq_5m_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_066_ethusdt_1h_impulse_efficiency_3_20_2_2_0_78_12_reversa`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_087_ethusdt_1h_ma_cross_ema_12_36_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_303_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_078_ethusdt_1h_rsi_reversion_14_25_75_50_50_ls_sl2_5tp0`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_089_ethusdt_4h_heiken_ma_cross_ema_8_21_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_061_xauusd_1h_impulse_efficiency_3_20_1_8_0_7_10_continuat`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_294_nasdaq_5m_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_077_ethusdt_4h_rsi_reversion_4_20_80_55_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_092_xauusd_1h_bollinger_reversion_20_2_0_0_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_068_ethusdt_30m_impulse_efficiency_3_24_2_0_0_75_12_contin`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_096_ethusdt_1h_bollinger_reversion_20_2_2_0_0_ls_sl2_5tp0`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_073_xauusd_1h_rsi_reversion_14_28_72_55_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_064_xauusd_30m_impulse_efficiency_3_24_2_0_0_75_12_continu`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_062_xauusd_1h_impulse_efficiency_3_20_2_2_0_8_12_reversal`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_308_nasdaq_5m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_309_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_067_ethusdt_15m_impulse_efficiency_4_30_2_4_0_78_16_contin`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_063_xauusd_15m_impulse_efficiency_4_30_2_2_0_75_16_continu`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_091_xauusd_15m_bollinger_reversion_20_2_2_0_0_ls_sl0_6tp0`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_098_ethusdt_15m_bollinger_reversion_24_2_5_0_0_ls_sl1_5tp2`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_293_nasdaq_5m_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_299_nasdaq_5m_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_301_nasdaq_5m_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_093_xauusd_5m_bollinger_reversion_30_2_5_0_0_ls_sl0_35tp0`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_307_nasdaq_5m_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_295_nasdaq_5m_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_304_nasdaq_5m_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_310_nasdaq_5m_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_292_nasdaq_5m_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_297_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_298_nasdaq_5m_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_291_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
