# Alpha_mining — Alpha Mining Daily Summary (2026-12-07)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `179` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 19) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-07 — 179 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_1230_xauusd_1d_comp_asymmetric_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +32.3% | +4.8% | 11.8% | 0.52 | 0.54 | 0.54 | +12.6% | 37 | 54.0% | 1.99 | +100.1% |
| `alpha_1231_xauusd_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | XAUUSD | 4h | long_short | +35.8% | +6.3% | 21.5% | 0.45 | 0.23 | 0.81 | +26.0% | 272 | 39.3% | 1.22 | +109.5% |
| `alpha_1232_xauusd_1h_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 1h | long_only | -20.2% | -5.5% | 34.7% | -0.45 | -0.91 | 0.39 | +5.1% | 566 | 30.2% | 0.83 | +110.0% |
| `alpha_1233_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +20.7% | +3.2% | 19.0% | 0.37 | 0.76 | -0.05 | -3.2% | 62 | 51.6% | 1.42 | +100.1% |
| `alpha_1234_xauusd_4h_asymmetric_semivariance_24_0_22_momentum_lo` | XAUUSD | 4h | long_only | +80.3% | +12.5% | 15.3% | 0.89 | 0.70 | 1.21 | +37.1% | 187 | 46.5% | 1.68 | +109.5% |
| `alpha_1235_xauusd_30m_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 30m | long_short | -29.8% | -11.1% | 43.4% | -0.88 | -2.05 | 0.59 | +8.1% | 1,216 | 37.1% | 0.87 | +83.4% |
| `alpha_1236_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 15m | long_only | -98.9% | -84.1% | 98.9% | -15.32 | -18.11 | -10.44 | -64.6% | 8,896 | 20.2% | 0.41 | +62.0% |
| `alpha_1237_xauusd_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls` | XAUUSD | 1d | long_short | +33.6% | +4.9% | 18.1% | 0.41 | 0.02 | 0.93 | +35.3% | 30 | 43.3% | 1.85 | +100.1% |
| `alpha_1238_xauusd_1h_thermo_entropy_regime_30_1_25_0_15_lo` | XAUUSD | 1h | long_only | -58.4% | -19.7% | 58.6% | -1.90 | -2.16 | -1.15 | -11.8% | 1,414 | 31.3% | 0.62 | +110.0% |
| `alpha_1239_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_lo` | XAUUSD | 4h | long_only | -21.2% | -4.7% | 28.2% | -0.57 | -0.33 | -0.98 | -14.4% | 238 | 47.9% | 0.77 | +109.5% |
| `alpha_1240_xauusd_1d_hurst_variance_regime_4_48_0_12_1_6_lo` | XAUUSD | 1d | long_only | +0.6% | +0.1% | 16.4% | 0.06 | -0.33 | 0.54 | +11.4% | 103 | 48.5% | 1.04 | +100.1% |
| `alpha_1241_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_ls` | XAUUSD | 30m | long_short | -44.1% | -17.6% | 46.1% | -1.31 | -1.84 | -0.42 | -7.3% | 1,440 | 25.2% | 0.78 | +83.4% |
| `alpha_1242_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 5m | long_short | -96.7% | -90.1% | 96.8% | -14.09 | -13.97 | -14.38 | -65.9% | 9,437 | 45.0% | 0.51 | +7.6% |
| `alpha_1243_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_lo` | XAUUSD | 15m | long_only | -68.5% | -37.5% | 69.8% | -5.48 | -6.84 | -1.73 | -8.6% | 2,385 | 26.5% | 0.52 | +62.0% |
| `alpha_1244_xauusd_4h_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 4h | long_short | -24.1% | -5.4% | 33.3% | -0.38 | -0.89 | 0.25 | +4.4% | 328 | 44.5% | 0.85 | +109.5% |
| `alpha_1245_xauusd_1h_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 1h | long_only | -87.9% | -41.1% | 88.4% | -4.10 | -5.04 | -1.97 | -26.8% | 3,191 | 26.6% | 0.54 | +110.0% |
| `alpha_1246_xauusd_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | XAUUSD | 30m | long_short | -35.7% | -13.7% | 41.5% | -0.64 | -1.17 | 0.33 | +4.6% | 1,083 | 30.2% | 0.88 | +83.4% |
| `alpha_1247_xauusd_1d_asymmetric_semivariance_24_0_22_momentum_ls` | XAUUSD | 1d | long_short | +8.6% | +1.4% | 35.9% | 0.17 | 0.28 | 0.04 | -3.6% | 83 | 41.0% | 1.13 | +100.1% |
| `alpha_1248_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 4h | long_only | +12.9% | +2.5% | 13.1% | 0.30 | 0.03 | 0.69 | +13.1% | 314 | 46.8% | 1.13 | +109.5% |
| `alpha_1249_ethusdt_4h_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | +171.6% | +22.2% | 30.6% | 0.93 | 1.19 | 0.26 | +5.2% | 144 | 45.1% | 1.62 | -69.0% |
| `alpha_1250_ethusdt_1d_kalman_efficiency_trend_40_3_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +57.8% | +7.9% | 70.6% | 0.40 | 0.10 | 1.17 | +123.0% | 25 | 36.0% | 1.71 | +139.4% |
| `alpha_1251_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 15m | long_only | -74.4% | -42.5% | 74.6% | -1.88 | -1.87 | -1.91 | -33.0% | 1,395 | 22.9% | 0.74 | -62.7% |
| `alpha_1252_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 4h | long_short | +51.7% | +8.7% | 71.6% | 0.43 | 0.36 | 0.62 | +33.3% | 434 | 35.5% | 1.15 | -69.0% |
| `alpha_1253_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +180.4% | +18.8% | 30.1% | 0.82 | 0.85 | 0.73 | +26.8% | 24 | 62.5% | 2.87 | +139.4% |
| `alpha_1254_ethusdt_1h_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -31.1% | -8.9% | 45.2% | -0.07 | 0.16 | -0.62 | -29.8% | 952 | 40.5% | 0.99 | +8.3% |
| `alpha_1255_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 5m | long_only | -90.8% | -80.1% | 90.8% | -7.35 | -7.54 | -6.92 | -46.1% | 2,285 | 23.9% | 0.49 | -47.5% |
| `alpha_1256_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 15m | long_only | -100.0% | -96.2% | 100.0% | -9.40 | -9.45 | -9.28 | -90.0% | 8,200 | 21.7% | 0.55 | -62.7% |
| `alpha_1257_ethusdt_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +224.0% | +26.5% | 41.8% | 0.70 | 0.83 | 0.41 | +12.3% | 230 | 34.4% | 1.36 | -69.0% |
| `alpha_1258_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 5m | long_only | -93.5% | -84.3% | 93.5% | -7.05 | -7.12 | -6.92 | -58.1% | 2,651 | 17.4% | 0.54 | -47.5% |
| `alpha_1259_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -63.3% | -28.3% | 65.3% | -0.65 | -0.50 | -1.01 | -34.3% | 1,367 | 38.4% | 0.91 | -38.6% |
| `alpha_1260_ethusdt_1d_hurst_variance_regime_6_48_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -60.2% | -14.2% | 79.5% | -0.14 | 0.27 | -1.09 | -63.9% | 104 | 47.1% | 0.93 | +139.4% |
| `alpha_1261_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_ls` | ETHUSDT | 1h | long_short | -97.4% | -60.0% | 97.5% | -2.05 | -2.58 | -0.76 | -36.1% | 1,930 | 51.1% | 0.75 | +8.3% |
| `alpha_1262_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 15m | long_only | -91.5% | -63.3% | 91.8% | -2.72 | -2.40 | -4.07 | -53.2% | 1,633 | 63.4% | 0.70 | -62.7% |
| `alpha_1263_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1d | long_short | +318.1% | +27.0% | 60.4% | 0.70 | 0.46 | 1.38 | +189.3% | 56 | 51.8% | 1.85 | +139.4% |
| `alpha_1264_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +25.9% | +4.7% | 43.0% | 0.30 | 0.28 | 0.34 | +9.1% | 281 | 40.6% | 1.13 | -69.0% |
| `alpha_1265_ethusdt_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -74.1% | -28.7% | 84.2% | -0.43 | -0.35 | -0.61 | -42.7% | 853 | 29.4% | 0.91 | +8.3% |
| `alpha_1266_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 15m | long_only | -75.2% | -43.3% | 75.6% | -2.17 | -1.90 | -2.74 | -42.9% | 1,828 | 32.4% | 0.75 | -62.7% |
| `alpha_1267_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 5m | long_short | -100.0% | -100.0% | 100.0% | -46.74 | -44.99 | -51.57 | -100.0% | 30,748 | 17.3% | 0.35 | -47.5% |
| `alpha_1268_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_lo` | ETHUSDT | 4h | long_only | -54.9% | -14.7% | 63.3% | -0.18 | -0.11 | -0.35 | -29.3% | 196 | 61.7% | 0.91 | -69.0% |
| `alpha_1269_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 5m | long_short | -99.8% | -98.4% | 99.8% | -9.08 | -8.74 | -9.99 | -84.4% | 6,564 | 56.3% | 0.59 | -47.5% |
| `alpha_1270_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -96.2% | -55.8% | 96.2% | -2.40 | -2.47 | -2.25 | -62.2% | 2,341 | 39.5% | 0.71 | +8.3% |
| `alpha_1271_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +254.7% | +23.5% | 42.5% | 0.70 | 0.41 | 1.37 | +150.3% | 76 | 51.3% | 1.68 | +139.4% |
| `alpha_1272_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp` | ETHUSDT | 1h | long_only | -58.8% | -19.9% | 61.0% | -0.98 | -0.84 | -1.30 | -29.3% | 619 | 53.3% | 0.79 | +8.3% |
| `alpha_1273_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 15m | long_only | -64.4% | -34.3% | 65.0% | -1.50 | -1.55 | -1.37 | -23.8% | 1,161 | 23.8% | 0.76 | -62.7% |
| `alpha_1274_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_ls` | ETHUSDT | 4h | long_short | -51.8% | -13.6% | 60.2% | -0.52 | -0.23 | -1.15 | -36.6% | 472 | 41.1% | 0.85 | -69.0% |
| `alpha_1275_ethusdt_30m_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 30m | long_short | -30.4% | -11.3% | 51.7% | 0.02 | -0.27 | 0.75 | +25.2% | 1,060 | 34.8% | 1.00 | -38.6% |
| `alpha_1276_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 1d | long_short | +990.1% | +49.0% | 63.5% | 0.96 | 0.67 | 1.83 | +331.8% | 51 | 47.1% | 2.43 | +139.4% |
| `alpha_1277_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 5m | long_only | -43.0% | -31.7% | 45.0% | -2.35 | -2.20 | -2.69 | -17.2% | 658 | 26.3% | 0.67 | -47.5% |
| `alpha_1278_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 15m | long_only | -99.2% | -86.2% | 99.2% | -6.58 | -7.03 | -5.57 | -71.8% | 4,843 | 20.9% | 0.58 | -62.7% |
| `alpha_1279_ethusdt_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +63.0% | +10.3% | 55.3% | 0.44 | 0.51 | 0.27 | +2.0% | 206 | 35.9% | 1.23 | -69.0% |
| `alpha_1280_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 5m | long_only | -90.7% | -80.0% | 90.7% | -6.57 | -6.90 | -6.00 | -52.2% | 2,246 | 17.8% | 0.53 | -47.5% |
| `alpha_1281_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +116.4% | +13.8% | 54.7% | 0.52 | 0.27 | 1.18 | +97.4% | 58 | 51.7% | 1.57 | +139.4% |
| `alpha_1282_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_lo` | ETHUSDT | 1h | long_only | -43.2% | -13.2% | 53.0% | -0.35 | -0.36 | -0.34 | -16.0% | 936 | 53.5% | 0.93 | +8.3% |
| `alpha_1283_ethusdt_4h_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 4h | long_short | -8.8% | -1.8% | 71.4% | 0.25 | 0.06 | 0.71 | +43.0% | 373 | 34.6% | 1.09 | -69.0% |
| `alpha_1284_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 15m | long_only | -92.4% | -64.9% | 92.9% | -2.78 | -2.64 | -3.46 | -49.1% | 1,367 | 64.2% | 0.66 | -62.7% |
| `alpha_1285_ethusdt_1d_kalman_efficiency_trend_40_3_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +11.4% | +1.8% | 67.4% | 0.27 | -0.02 | 0.89 | +75.8% | 22 | 40.9% | 1.39 | +139.4% |
| `alpha_1286_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 15m | long_only | -34.9% | -16.0% | 37.8% | -0.77 | -0.96 | -0.36 | -6.9% | 624 | 36.4% | 0.83 | -62.7% |
| `alpha_1287_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 5m | long_short | -100.0% | -100.0% | 100.0% | -31.11 | -29.73 | -34.91 | -99.8% | 19,167 | 16.9% | 0.38 | -47.5% |
| `alpha_1288_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -76.8% | -30.6% | 80.5% | -0.66 | -0.50 | -1.01 | -46.2% | 1,454 | 34.5% | 0.90 | +8.3% |
| `alpha_1289_ethusdt_1d_hurst_variance_regime_6_48_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -43.5% | -9.1% | 68.0% | -0.04 | 0.41 | -1.03 | -60.2% | 83 | 50.6% | 0.99 | +139.4% |
| `alpha_1290_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_lo` | ETHUSDT | 4h | long_only | -45.9% | -11.6% | 61.5% | -0.04 | 0.11 | -0.42 | -34.0% | 178 | 60.1% | 0.99 | -69.0% |
| `alpha_1291_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 5m | long_short | -99.6% | -97.4% | 99.6% | -7.94 | -7.65 | -8.72 | -81.0% | 5,490 | 58.2% | 0.60 | -47.5% |
| `alpha_1292_ethusdt_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -49.6% | -15.8% | 67.4% | -0.15 | -0.14 | -0.19 | -21.8% | 656 | 32.9% | 0.97 | +8.3% |
| `alpha_1293_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +46.4% | +7.9% | 37.9% | 0.40 | 0.56 | 0.00 | -5.9% | 248 | 36.7% | 1.18 | -69.0% |
| `alpha_1294_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -42.2% | -16.7% | 52.5% | -0.59 | -0.52 | -0.74 | -19.0% | 670 | 39.5% | 0.89 | -38.6% |
| `alpha_1295_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 15m | long_short | -90.5% | -61.6% | 92.0% | -2.27 | -2.00 | -3.05 | -55.2% | 2,698 | 23.6% | 0.78 | -62.7% |
| `alpha_1296_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_lo` | ETHUSDT | 1h | long_only | -93.4% | -49.3% | 93.6% | -2.21 | -1.89 | -2.93 | -67.1% | 1,915 | 38.5% | 0.70 | +8.3% |
| `alpha_1297_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 1d | long_short | +1338.7% | +56.0% | 58.3% | 1.06 | 0.72 | 2.02 | +408.8% | 42 | 54.8% | 3.12 | +139.4% |
| `alpha_1298_ethusdt_4h_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | +430.1% | +39.7% | 36.8% | 1.05 | 1.19 | 0.71 | +35.3% | 299 | 47.2% | 1.49 | -69.0% |
| `alpha_1299_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp` | ETHUSDT | 1h | long_only | -66.2% | -23.8% | 70.6% | -0.97 | -0.75 | -1.43 | -39.3% | 578 | 59.5% | 0.78 | +8.3% |
| `alpha_1300_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 5m | long_only | -100.0% | -100.0% | 100.0% | -32.41 | -32.07 | -33.24 | -99.3% | 15,382 | 17.3% | 0.34 | -47.5% |
| `alpha_1301_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 15m | long_short | -95.9% | -72.8% | 96.7% | -3.51 | -2.87 | -4.98 | -74.5% | 3,693 | 32.5% | 0.73 | -62.7% |
| `alpha_1302_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_lo` | ETHUSDT | 4h | long_only | +10.0% | +1.9% | 25.3% | 0.20 | 0.33 | -0.13 | -5.3% | 227 | 41.4% | 1.09 | -69.0% |
| `alpha_1303_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 5m | long_short | -99.4% | -97.0% | 99.5% | -8.87 | -8.32 | -10.53 | -79.9% | 5,192 | 18.3% | 0.57 | -47.5% |
| `alpha_1304_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 15m | long_short | -99.0% | -84.5% | 99.1% | -3.59 | -3.43 | -4.21 | -72.1% | 3,207 | 63.3% | 0.70 | -62.7% |
| `alpha_1305_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_lo` | ETHUSDT | 1h | long_only | -63.7% | -22.4% | 70.2% | -0.57 | -0.59 | -0.53 | -27.5% | 810 | 53.5% | 0.88 | +8.3% |
| `alpha_1306_ethusdt_1d_kalman_efficiency_trend_40_3_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -45.6% | -9.7% | 77.6% | -0.00 | 0.03 | -0.05 | -24.2% | 17 | 35.3% | 0.95 | +139.4% |
| `alpha_1307_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 4h | long_only | -18.6% | -4.0% | 59.5% | 0.17 | 0.16 | 0.19 | -2.6% | 175 | 42.9% | 1.10 | -69.0% |
| `alpha_1308_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +195.4% | +19.8% | 26.8% | 0.77 | 0.82 | 0.65 | +28.6% | 35 | 54.3% | 2.26 | +139.4% |
| `alpha_1309_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 15m | long_short | -100.0% | -99.9% | 100.0% | -13.43 | -12.93 | -15.00 | -99.2% | 16,177 | 22.2% | 0.56 | -62.7% |
| `alpha_1310_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 5m | long_short | -99.2% | -96.1% | 99.2% | -9.83 | -10.79 | -7.84 | -70.5% | 4,614 | 24.9% | 0.51 | -47.5% |
| `alpha_1311_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +109.2% | +13.1% | 18.9% | 1.02 | 1.05 | 0.96 | +23.8% | 13 | 61.5% | 6.16 | +139.4% |
| `alpha_1312_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 5m | long_only | -94.3% | -85.6% | 94.6% | -6.01 | -5.54 | -7.35 | -60.3% | 3,356 | 58.4% | 0.63 | -47.5% |
| `alpha_1313_ethusdt_30m_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 30m | long_short | -61.7% | -27.3% | 68.2% | -0.62 | -0.79 | -0.17 | -9.8% | 1,677 | 38.0% | 0.92 | -38.6% |
| `alpha_1314_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_lo` | ETHUSDT | 4h | long_only | -60.2% | -16.8% | 68.6% | -0.44 | -0.51 | -0.29 | -19.5% | 216 | 52.3% | 0.81 | -69.0% |
| `alpha_1315_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -6.8% | -1.8% | 47.5% | 0.16 | 0.20 | 0.09 | -7.1% | 517 | 34.4% | 1.04 | +8.3% |
| `alpha_1316_ethusdt_1d_hurst_variance_regime_6_48_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -63.7% | -15.6% | 75.5% | -0.28 | 0.17 | -1.34 | -63.1% | 64 | 45.3% | 0.78 | +139.4% |
| `alpha_1317_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 15m | long_short | -84.4% | -53.0% | 86.5% | -1.89 | -1.61 | -2.70 | -48.2% | 2,276 | 24.8% | 0.80 | -62.7% |
| `alpha_1318_ethusdt_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +248.8% | +28.4% | 39.9% | 0.77 | 0.89 | 0.46 | +17.0% | 157 | 38.9% | 1.49 | -69.0% |
| `alpha_1319_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_only | -39.6% | -11.9% | 42.5% | -1.02 | -0.81 | -1.50 | -20.0% | 201 | 50.2% | 0.64 | +8.3% |
| `alpha_1320_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 1d | long_short | +649.1% | +39.9% | 71.6% | 0.90 | 0.44 | 2.05 | +410.7% | 34 | 58.8% | 3.22 | +139.4% |
| `alpha_1321_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 5m | long_only | -100.0% | -99.9% | 100.0% | -22.52 | -24.02 | -19.83 | -94.9% | 9,523 | 16.4% | 0.36 | -47.5% |
| `alpha_1322_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 15m | long_short | -67.4% | -36.6% | 71.1% | -1.46 | -1.26 | -2.04 | -33.3% | 1,298 | 35.2% | 0.80 | -62.7% |
| `alpha_1323_ethusdt_1h_hurst_variance_regime_3_36_0_2_2_0_lo` | ETHUSDT | 1h | long_only | -92.9% | -48.5% | 92.9% | -2.54 | -1.69 | -4.36 | -76.3% | 1,497 | 36.1% | 0.63 | +8.3% |
| `alpha_1324_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +1.1% | +0.2% | 29.0% | 0.12 | 0.25 | -0.25 | -9.7% | 187 | 41.2% | 1.06 | -69.0% |
| `alpha_1325_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 5m | long_short | -98.8% | -95.1% | 98.9% | -8.04 | -7.61 | -9.27 | -74.6% | 4,372 | 18.6% | 0.57 | -47.5% |
| `alpha_1326_ethusdt_30m_comp_kalman_eff_donchian_b_filter_ls` | ETHUSDT | 30m | long_short | -33.6% | -12.7% | 61.4% | -0.00 | 0.24 | -0.63 | -31.7% | 1,030 | 34.5% | 1.00 | -38.6% |
| `alpha_1327_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_lo` | ETHUSDT | 1h | long_only | -69.9% | -25.9% | 80.3% | -0.52 | -0.04 | -1.53 | -60.9% | 701 | 51.4% | 0.88 | +8.3% |
| `alpha_1328_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 15m | long_short | -98.9% | -84.0% | 99.0% | -3.50 | -3.44 | -3.78 | -68.4% | 2,672 | 63.9% | 0.68 | -62.7% |
| `alpha_1329_nasdaq_4h_comp_asymmetric_impulse_ef_agree_ls` | NASDAQ | 4h | long_short | +8.6% | +13.1% | 7.4% | 0.96 | 1.93 | -0.68 | -2.5% | 39 | 38.5% | 1.42 | +10.9% |
| `alpha_1330_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_lo` | NASDAQ | 1d | long_only | +11.3% | +17.4% | 4.2% | 1.39 | 1.15 | 1.87 | +6.7% | 7 | 85.7% | 6.05 | +11.0% |
| `alpha_1331_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | long_short | -4.0% | -6.0% | 8.2% | -0.70 | -0.01 | -1.93 | -3.9% | 4 | 0.0% | 0.00 | +11.0% |
| `alpha_1332_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | NASDAQ | 4h | long_short | -12.9% | -18.6% | 24.3% | -1.08 | 0.47 | -3.54 | -15.2% | 36 | 30.6% | 0.65 | +10.9% |
| `alpha_1333_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 15m | long_short | -99.2% | -99.9% | 99.2% | -36.60 | -40.50 | -30.09 | -73.7% | 4,576 | 14.4% | 0.23 | +10.9% |
| `alpha_1334_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_lo` | NASDAQ | 1h | long_only | -17.4% | -24.9% | 22.1% | -2.34 | -1.51 | -3.66 | -11.6% | 138 | 41.3% | 0.60 | +10.7% |
| `alpha_1335_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_ls` | NASDAQ | 4h | long_short | +1.9% | +2.8% | 11.5% | 0.24 | 0.71 | -0.54 | -3.8% | 54 | 40.7% | 1.07 | +10.9% |
| `alpha_1336_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -8.8% | -12.8% | 17.1% | -1.46 | -1.34 | -1.93 | -2.7% | 156 | 35.3% | 0.76 | +10.7% |
| `alpha_1337_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5` | NASDAQ | 15m | long_only | -35.9% | -48.6% | 38.5% | -4.64 | -4.00 | -6.10 | -22.5% | 562 | 47.9% | 0.49 | +10.9% |
| `alpha_1338_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 5m | long_only | -77.0% | -88.9% | 77.6% | -21.22 | -22.76 | -18.24 | -33.7% | 1,483 | 11.2% | 0.22 | +10.8% |
| `alpha_1339_nasdaq_1d_asymmetric_semivariance_36_0_32_momentum_ls` | NASDAQ | 1d | long_short | +8.1% | +12.4% | 9.6% | 0.71 | 1.18 | 0.36 | +1.3% | 4 | 50.0% | 11.24 | +11.0% |
| `alpha_1340_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 15m | long_only | -34.2% | -46.5% | 34.2% | -7.83 | -10.05 | -4.54 | -8.7% | 410 | 17.6% | 0.33 | +10.9% |
| `alpha_1341_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 4h | long_short | -10.9% | -15.9% | 15.2% | -1.05 | -0.80 | -1.49 | -5.9% | 90 | 41.1% | 0.77 | +10.9% |
| `alpha_1342_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_lo` | NASDAQ | 1h | long_only | -36.9% | -49.9% | 38.9% | -5.28 | -3.53 | -8.50 | -24.3% | 396 | 33.1% | 0.47 | +10.7% |
| `alpha_1343_nasdaq_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls` | NASDAQ | 1d | long_short | -10.3% | -15.0% | 18.2% | -0.98 | -0.79 | -1.41 | -7.7% | 3 | 0.0% | 0.00 | +11.0% |
| `alpha_1344_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 5m | long_short | -100.0% | -100.0% | 100.0% | -86.08 | -90.77 | -77.80 | -98.7% | 14,184 | 9.1% | 0.12 | +10.8% |
| `alpha_1345_nasdaq_1h_comp_asymmetric_impulse_ef_agree_ls` | NASDAQ | 1h | long_short | -24.2% | -34.0% | 26.1% | -2.87 | -2.94 | -2.79 | -9.1% | 182 | 33.5% | 0.59 | +10.7% |
| `alpha_1346_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_lo` | NASDAQ | 4h | long_only | -10.0% | -14.6% | 16.0% | -0.98 | -0.65 | -1.57 | -5.8% | 31 | 45.2% | 0.61 | +10.9% |
| `alpha_1347_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 15m | long_only | -34.6% | -47.1% | 37.1% | -6.51 | -6.74 | -5.97 | -9.9% | 498 | 16.5% | 0.44 | +10.9% |
| `alpha_1348_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 5m | long_short | -97.6% | -99.6% | 97.6% | -32.81 | -37.46 | -27.09 | -69.4% | 3,730 | 20.4% | 0.16 | +10.8% |
| `alpha_1349_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 5m | long_only | -63.1% | -77.5% | 63.5% | -18.18 | -17.59 | -20.39 | -24.5% | 983 | 9.9% | 0.13 | +10.8% |
| `alpha_1350_nasdaq_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | NASDAQ | 1h | long_short | -12.9% | -18.7% | 26.5% | -0.95 | -0.27 | -2.33 | -10.0% | 151 | 37.8% | 0.81 | +10.7% |
| `alpha_1351_nasdaq_4h_hurst_variance_regime_3_36_0_16_1_8_lo` | NASDAQ | 4h | long_only | -18.3% | -26.1% | 21.3% | -2.76 | -3.13 | -1.97 | -4.5% | 106 | 36.8% | 0.47 | +10.9% |
| `alpha_1352_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1h | long_only | -1.9% | -2.8% | 6.4% | -0.33 | 0.63 | -1.91 | -3.7% | 77 | 50.6% | 0.91 | +10.7% |
| `alpha_1353_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -26.7% | -37.2% | 30.6% | -3.12 | -3.88 | -1.38 | -4.2% | 303 | 32.7% | 0.65 | +10.7% |
| `alpha_1354_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_ls` | NASDAQ | 1d | long_short | +7.5% | +11.5% | 7.7% | 0.74 | 0.63 | 0.98 | +4.5% | 4 | 50.0% | 2.46 | +11.0% |
| `alpha_1355_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 15m | long_short | -96.1% | -99.2% | 96.2% | -26.14 | -30.29 | -20.36 | -61.3% | 3,060 | 14.2% | 0.25 | +10.9% |
| `alpha_1356_nasdaq_1d_hurst_variance_regime_6_96_0_16_1_8_lo` | NASDAQ | 1d | long_only | +7.7% | +11.7% | 4.3% | 1.12 | 1.07 | 1.30 | +3.6% | 6 | 100.0% | 999.00 | +11.0% |
| `alpha_1357_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_lo` | NASDAQ | 4h | long_only | -4.6% | -6.7% | 17.1% | -0.25 | 0.61 | -1.50 | -8.3% | 28 | 57.1% | 0.87 | +10.9% |
| `alpha_1358_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | long_short | -1.8% | -2.7% | 6.4% | -0.28 | 1.55 | -2.54 | -6.0% | 3 | 66.7% | 0.76 | +11.0% |
| `alpha_1359_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8` | NASDAQ | 15m | long_only | -29.3% | -40.5% | 32.7% | -3.65 | -2.04 | -6.09 | -22.2% | 476 | 47.9% | 0.55 | +10.9% |
| `alpha_1360_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 5m | long_only | -73.9% | -86.6% | 74.4% | -19.57 | -20.86 | -16.99 | -31.2% | 1,354 | 10.5% | 0.21 | +10.8% |
| `alpha_1361_nasdaq_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | NASDAQ | 1h | long_short | -8.8% | -12.8% | 20.2% | -0.67 | -0.06 | -1.97 | -7.6% | 127 | 37.0% | 0.84 | +10.7% |
| `alpha_1362_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 15m | long_only | -13.3% | -19.3% | 14.2% | -4.77 | -5.48 | -4.01 | -4.7% | 139 | 24.5% | 0.38 | +10.9% |
| `alpha_1363_nasdaq_4h_asymmetric_semivariance_24_0_32_momentum_ls` | NASDAQ | 4h | long_short | +1.6% | +2.4% | 14.2% | 0.22 | 0.25 | 0.17 | +0.2% | 46 | 39.1% | 1.07 | +10.9% |
| `alpha_1364_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 5m | long_short | -100.0% | -100.0% | 100.0% | -70.68 | -77.31 | -60.03 | -94.6% | 9,686 | 9.4% | 0.13 | +10.8% |
| `alpha_1365_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_lo` | NASDAQ | 1h | long_only | -10.3% | -15.0% | 18.8% | -1.10 | 0.39 | -3.45 | -11.9% | 122 | 50.8% | 0.79 | +10.7% |
| `alpha_1366_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_ls` | NASDAQ | 4h | long_short | +13.8% | +21.3% | 10.6% | 1.32 | 1.53 | 0.91 | +2.9% | 57 | 42.1% | 1.50 | +10.9% |
| `alpha_1367_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 15m | long_only | -31.9% | -43.8% | 34.8% | -6.10 | -6.02 | -6.35 | -10.5% | 460 | 17.4% | 0.44 | +10.9% |
| `alpha_1368_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls` | NASDAQ | 1d | long_short | -7.5% | -11.0% | 17.1% | -0.56 | -2.03 | 0.77 | +3.6% | 4 | 25.0% | 0.48 | +11.0% |
| `alpha_1369_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 5m | long_only | -25.7% | -35.9% | 26.8% | -8.12 | -7.96 | -8.64 | -8.1% | 263 | 16.7% | 0.20 | +10.8% |
| `alpha_1370_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 5m | long_short | -95.8% | -99.1% | 95.8% | -27.82 | -32.94 | -21.97 | -62.8% | 3,241 | 22.7% | 0.18 | +10.8% |
| `alpha_1371_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 4h | long_only | -4.4% | -6.6% | 9.8% | -0.69 | 0.63 | -3.60 | -6.8% | 46 | 37.0% | 0.81 | +10.9% |
| `alpha_1372_nasdaq_30m_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -12.6% | -18.3% | 18.6% | -0.96 | -0.54 | -1.72 | -8.1% | 260 | 31.9% | 0.85 | +10.7% |
| `alpha_1373_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_lo` | NASDAQ | 1h | long_only | -32.9% | -45.0% | 34.9% | -4.85 | -3.76 | -6.88 | -19.6% | 324 | 30.2% | 0.44 | +10.7% |
| `alpha_1374_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_ls` | NASDAQ | 1h | long_short | -30.5% | -42.0% | 34.7% | -2.87 | -3.31 | -2.04 | -8.5% | 257 | 33.1% | 0.63 | +10.7% |
| `alpha_1375_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_lo` | NASDAQ | 4h | long_only | -18.1% | -25.8% | 19.1% | -3.03 | -2.70 | -3.79 | -7.3% | 82 | 31.7% | 0.40 | +10.9% |
| `alpha_1376_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_ls` | NASDAQ | 1d | long_short | +0.2% | +0.2% | 11.0% | 0.10 | -1.62 | 1.45 | +7.5% | 4 | 50.0% | 1.09 | +11.0% |
| `alpha_1377_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1h | long_only | -2.2% | -3.2% | 6.9% | -0.35 | 0.60 | -1.84 | -4.0% | 71 | 54.9% | 0.91 | +10.7% |
| `alpha_1378_nasdaq_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | NASDAQ | 4h | long_short | -14.5% | -20.9% | 24.5% | -1.39 | 0.20 | -3.70 | -15.2% | 33 | 27.3% | 0.58 | +10.9% |
| `alpha_1379_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5` | NASDAQ | 15m | long_short | -63.9% | -78.3% | 64.6% | -8.24 | -9.06 | -7.64 | -31.5% | 1,154 | 43.6% | 0.44 | +10.9% |
| `alpha_1380_nasdaq_1d_hurst_variance_regime_6_96_0_2_2_0_lo` | NASDAQ | 1d | long_only | +12.2% | +18.8% | 2.3% | 2.35 | 1.63 | 3.50 | +8.0% | 3 | 100.0% | 999.00 | +11.0% |
| `alpha_1381_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 15m | long_short | -59.6% | -74.2% | 60.5% | -8.55 | -9.94 | -6.05 | -19.9% | 865 | 16.8% | 0.42 | +10.9% |
| `alpha_1382_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_lo` | NASDAQ | 1h | long_only | -8.4% | -12.3% | 16.9% | -0.70 | 0.17 | -2.04 | -9.0% | 107 | 50.5% | 0.86 | +10.7% |
| `alpha_1383_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 5m | long_short | -85.3% | -94.3% | 85.5% | -21.08 | -22.14 | -18.92 | -42.2% | 1,813 | 10.7% | 0.14 | +10.8% |
| `alpha_1384_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | 1.47 | 0.43 | +0.3% | 1 | 100.0% | 999.00 | +11.0% |
| `alpha_1385_nasdaq_30m_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -25.7% | -35.9% | 30.0% | -3.07 | -5.21 | 0.04 | -0.2% | 371 | 32.1% | 0.69 | +10.7% |
| `alpha_1386_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_lo` | NASDAQ | 4h | long_only | -11.2% | -16.2% | 13.7% | -1.30 | -1.94 | -0.12 | -0.6% | 37 | 46.0% | 0.60 | +10.9% |
| `alpha_1387_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 5m | long_short | -93.8% | -98.4% | 93.8% | -27.38 | -29.98 | -23.18 | -56.4% | 2,741 | 12.3% | 0.24 | +10.8% |
| `alpha_1388_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_lo` | NASDAQ | 4h | long_only | -1.7% | -2.6% | 16.3% | -0.04 | 1.65 | -2.45 | -12.1% | 27 | 40.7% | 0.96 | +10.9% |
| `alpha_1389_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 15m | long_short | -52.5% | -67.2% | 52.5% | -9.40 | -11.25 | -5.74 | -13.7% | 764 | 18.3% | 0.38 | +10.9% |
| `alpha_1390_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls` | NASDAQ | 1d | long_short | -12.0% | -17.4% | 20.0% | -0.97 | -2.53 | 0.33 | +1.1% | 4 | 25.0% | 0.29 | +11.0% |
| `alpha_1391_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_lo` | NASDAQ | 1h | long_only | -27.8% | -38.6% | 29.7% | -4.48 | -3.86 | -5.71 | -15.2% | 272 | 29.0% | 0.44 | +10.7% |
| `alpha_1392_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +0.3% | +0.5% | 6.3% | 0.10 | 1.36 | -2.39 | -5.4% | 40 | 47.5% | 1.03 | +10.9% |
| `alpha_1393_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8` | NASDAQ | 15m | long_short | -56.3% | -71.1% | 57.1% | -6.50 | -6.73 | -6.54 | -28.0% | 999 | 44.8% | 0.49 | +10.9% |
| `alpha_1394_nasdaq_1h_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 1h | long_only | -10.9% | -15.8% | 12.9% | -2.17 | -1.00 | -5.17 | -7.4% | 90 | 33.3% | 0.59 | +10.7% |
| `alpha_1395_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_lo` | NASDAQ | 1d | long_only | -2.0% | -3.0% | 7.7% | -0.27 | 0.63 | -3.19 | -4.8% | 3 | 33.3% | 0.65 | +11.0% |
| `alpha_1396_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | NASDAQ | 1h | long_short | -7.4% | -10.8% | 18.5% | -0.55 | -0.01 | -1.80 | -6.6% | 101 | 37.6% | 0.85 | +10.7% |
| `alpha_1397_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 5m | long_short | -91.9% | -97.7% | 92.0% | -26.74 | -29.79 | -22.12 | -52.9% | 2,422 | 11.5% | 0.23 | +10.8% |
| `alpha_1398_nasdaq_30m_comp_asymmetric_donchian_b_filter_lo` | NASDAQ | 30m | long_only | -4.8% | -7.1% | 14.3% | -0.56 | 0.61 | -3.23 | -7.7% | 136 | 32.4% | 0.88 | +10.7% |
| `alpha_1399_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 15m | long_short | -18.4% | -26.2% | 20.5% | -3.88 | -4.88 | -2.19 | -4.0% | 258 | 27.1% | 0.56 | +10.9% |
| `alpha_1400_nasdaq_4h_hurst_variance_regime_3_48_0_12_1_6_lo` | NASDAQ | 4h | long_only | -16.2% | -23.2% | 22.3% | -2.03 | -2.90 | -0.62 | -2.1% | 117 | 39.3% | 0.60 | +10.9% |
| `alpha_1401_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | -0.0% | -0.0% | 1.1% | -0.02 | 1.47 | -1.13 | -0.7% | 1 | 0.0% | 0.00 | +11.0% |
| `alpha_1402_nasdaq_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 4h | long_short | -17.2% | -24.6% | 27.9% | -1.16 | -0.35 | -2.53 | -13.8% | 49 | 32.6% | 0.64 | +10.9% |
| `alpha_1403_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_lo` | NASDAQ | 1h | long_only | -11.8% | -17.1% | 16.1% | -1.64 | -1.72 | -1.70 | -5.4% | 127 | 40.9% | 0.69 | +10.7% |
| `alpha_1404_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 5m | long_short | -44.4% | -58.5% | 45.6% | -9.17 | -9.95 | -7.47 | -13.8% | 512 | 16.6% | 0.24 | +10.8% |
| `alpha_1405_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 15m | long_short | -55.0% | -69.8% | 56.5% | -7.95 | -8.81 | -6.51 | -20.5% | 783 | 17.6% | 0.43 | +10.9% |
| `alpha_1406_nasdaq_1d_hurst_variance_regime_8_36_0_12_1_6_lo` | NASDAQ | 1d | long_only | -6.7% | -9.9% | 13.9% | -0.53 | 0.05 | -1.17 | -6.7% | 8 | 25.0% | 0.36 | +11.0% |
| `alpha_1407_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 1h | long_only | +1.8% | +2.8% | 2.4% | 0.62 | 1.90 | -2.02 | -2.0% | 27 | 51.9% | 1.33 | +10.7% |
| `alpha_1408_nasdaq_4h_asymmetric_semivariance_24_0_42_momentum_ls` | NASDAQ | 4h | long_short | +7.4% | +11.3% | 10.8% | 0.60 | 0.88 | 0.19 | +0.3% | 43 | 41.9% | 1.29 | +10.9% |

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

- `alpha_1380_nasdaq_1d_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1320_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1297_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1330_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1276_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1376_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1263_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1356_nasdaq_1d_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1281_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1250_ethusdt_1d_kalman_efficiency_trend_40_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1354_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1311_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1285_ethusdt_1d_kalman_efficiency_trend_40_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1368_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1275_ethusdt_30m_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1253_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1283_ethusdt_4h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1252_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1384_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1339_nasdaq_1d_asymmetric_semivariance_36_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1390_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1279_ethusdt_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1307_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1315_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1385_nasdaq_30m_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1247_xauusd_1d_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1293_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1306_ethusdt_1d_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1233_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1386_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1302_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1313_ethusdt_30m_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1292_ethusdt_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1324_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1314_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1282_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1268_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1286_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1241_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1290_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1305_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1335_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1265_ethusdt_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1400_nasdaq_4h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1254_ethusdt_1h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1326_ethusdt_30m_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1329_nasdaq_4h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1294_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1261_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1239_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1288_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1259_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1289_ethusdt_1d_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1260_ethusdt_1d_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1401_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1238_xauusd_1h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1274_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1406_nasdaq_1d_hurst_variance_regime_8_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1272_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1316_ethusdt_1d_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1273_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1353_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1343_nasdaq_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1299_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1341_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1319_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1357_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1327_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1346_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1403_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1372_nasdaq_30m_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1243_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1396_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1377_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1251_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1352_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1336_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1331_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1361_nasdaq_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1245_xauusd_1h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1351_nasdaq_4h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1407_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1374_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1382_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1322_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1399_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1270_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1350_nasdaq_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1392_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1388_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1402_nasdaq_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1358_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1277_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1317_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1266_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1345_nasdaq_1h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1296_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1295_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1395_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1398_nasdaq_30m_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1365_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1284_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1332_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1371_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1334_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1378_nasdaq_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1328_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1375_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1362_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1262_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1304_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1323_ethusdt_1h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1340_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1301_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1394_nasdaq_1h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1278_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1391_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1389_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1347_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1280_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1381_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1359_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1337_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1367_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1405_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1393_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1373_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1255_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1258_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1312_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1404_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1379_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1310_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1342_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1369_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1291_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1325_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1256_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1269_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1236_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1303_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1242_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1309_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1360_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1338_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1383_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1321_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1355_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1349_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1370_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1397_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1387_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1348_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1333_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1300_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1287_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1267_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1364_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1344_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
