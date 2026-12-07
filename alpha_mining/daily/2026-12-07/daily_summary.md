# Alpha_mining — Alpha Mining Daily Summary (2026-12-07)

- **Generated (UTC):** `2026-12-07T13:15:51Z`
- **Models Tested Today:** `349` (`ETHUSDT`: 151, `NASDAQ`: 160, `XAUUSD`: 38) | **Rounds:** `[1, 2]` | **Cumulative Trials (`N_trials`):** `1578`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=1578` trials = `1.027894`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-07 — 349 โมเดล)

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
| `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +1.4% | +0.2% | 23.9% | 0.08 | 0.12 | 0.02 | -1.4% | 53 | 43.4% | 1.06 | +101.6% |
| `alpha_1410_xauusd_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | XAUUSD | 4h | long_short | +47.4% | +8.1% | 20.2% | 0.57 | 0.32 | 0.97 | +31.4% | 230 | 41.3% | 1.33 | +111.1% |
| `alpha_1411_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +28.7% | +4.3% | 20.2% | 0.45 | 0.54 | 0.39 | +8.8% | 56 | 48.2% | 1.49 | +101.6% |
| `alpha_1412_xauusd_4h_asymmetric_semivariance_24_0_22_momentum_ls` | XAUUSD | 4h | long_short | -21.9% | -4.8% | 41.5% | -0.19 | -0.70 | 0.59 | +18.0% | 439 | 38.7% | 0.93 | +111.1% |
| `alpha_1413_xauusd_1h_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 1h | long_only | -5.5% | -1.4% | 25.2% | -0.08 | -0.47 | 0.66 | +9.4% | 476 | 33.4% | 0.96 | +111.5% |
| `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 30m | long_only | -94.6% | -62.1% | 94.7% | -9.11 | -12.31 | -4.74 | -44.3% | 5,099 | 22.5% | 0.48 | +84.8% |
| `alpha_1415_xauusd_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | XAUUSD | 1d | long_only | -0.4% | -0.1% | 12.7% | 0.03 | -0.28 | 0.47 | +7.5% | 81 | 48.1% | 1.02 | +101.6% |
| `alpha_1416_xauusd_4h_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 4h | long_short | -13.0% | -2.7% | 37.0% | -0.13 | -0.92 | 0.89 | +25.5% | 494 | 41.1% | 0.95 | +111.1% |
| `alpha_1417_xauusd_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 30m | long_short | -30.1% | -11.2% | 37.6% | -0.54 | -1.04 | 0.40 | +5.9% | 850 | 33.5% | 0.89 | +84.8% |
| `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 15m | long_only | -43.7% | -20.8% | 45.1% | -4.13 | -5.07 | -1.26 | -3.8% | 1,190 | 26.7% | 0.51 | +63.2% |
| `alpha_1419_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_ls` | XAUUSD | 1d | long_short | +16.6% | +2.6% | 31.5% | 0.24 | 0.25 | 0.25 | +5.6% | 69 | 37.7% | 1.23 | +101.6% |
| `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1h | long_only | -24.1% | -6.7% | 33.8% | -0.68 | 0.14 | -1.53 | -25.4% | 501 | 65.1% | 0.80 | +111.5% |
| `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 5m | long_only | -71.4% | -57.2% | 71.6% | -7.64 | -7.62 | -7.69 | -31.5% | 3,248 | 17.7% | 0.54 | +8.4% |
| `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo` | XAUUSD | 4h | long_only | -0.4% | -0.1% | 18.2% | 0.04 | 0.40 | -0.49 | -9.3% | 220 | 53.2% | 1.01 | +111.1% |
| `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 15m | long_short | -100.0% | -97.1% | 100.0% | -19.27 | -21.29 | -15.35 | -89.1% | 17,296 | 19.7% | 0.42 | +63.2% |
| `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 30m | long_short | -67.6% | -31.2% | 71.4% | -2.59 | -4.11 | -0.54 | -10.1% | 2,056 | 31.5% | 0.74 | +84.8% |
| `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 1h | long_only | -40.7% | -12.2% | 40.7% | -1.77 | -2.15 | -0.79 | -6.5% | 816 | 35.5% | 0.62 | +111.5% |
| `alpha_1426_xauusd_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | XAUUSD | 1d | long_short | +55.4% | +7.6% | 23.7% | 0.52 | 0.17 | 1.02 | +46.3% | 43 | 44.2% | 1.85 | +101.6% |
| `alpha_1427_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 4h | long_only | +29.3% | +5.3% | 18.4% | 0.54 | 0.60 | 0.49 | +9.6% | 277 | 46.2% | 1.24 | +111.1% |
| `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | -3.1% | -0.6% | 43.3% | 0.13 | 0.28 | -0.31 | -15.9% | 243 | 36.2% | 1.06 | -66.7% |
| `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 1d | long_short | +183.9% | +19.0% | 83.2% | 0.59 | 0.19 | 1.61 | +276.1% | 35 | 51.4% | 1.89 | +157.9% |
| `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +89.8% | +13.7% | 51.2% | 0.51 | 0.78 | -0.14 | -19.6% | 128 | 38.3% | 1.33 | -66.7% |
| `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +64.5% | +8.7% | 26.4% | 0.57 | 0.50 | 0.82 | +20.9% | 13 | 61.5% | 2.76 | +157.9% |
| `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | +12.0% | +2.9% | 33.9% | 0.23 | 0.73 | -0.86 | -26.8% | 462 | 42.0% | 1.07 | +16.7% |
| `alpha_1433_ethusdt_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +34.8% | +10.4% | 46.8% | 0.45 | 0.24 | 0.98 | +40.6% | 1,229 | 30.0% | 1.08 | -33.9% |
| `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 4h | long_short | +187.6% | +23.5% | 50.2% | 0.66 | 0.68 | 0.59 | +30.1% | 325 | 36.3% | 1.27 | -66.7% |
| `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 15m | long_short | -100.0% | -98.5% | 100.0% | -9.87 | -10.19 | -9.11 | -93.5% | 9,844 | 21.4% | 0.59 | -59.8% |
| `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -87.0% | -28.9% | 91.1% | -0.64 | -0.57 | -0.77 | -54.1% | 94 | 44.7% | 0.59 | +157.9% |
| `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 5m | long_only | -92.4% | -82.5% | 93.1% | -5.51 | -5.00 | -7.08 | -57.0% | 2,765 | 59.7% | 0.63 | -43.4% |
| `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo` | ETHUSDT | 1h | long_only | -41.5% | -12.6% | 54.4% | -0.36 | -0.12 | -0.92 | -29.6% | 858 | 53.0% | 0.93 | +16.7% |
| `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 5m | long_short | -74.8% | -60.7% | 75.7% | -3.77 | -4.03 | -3.20 | -30.6% | 1,400 | 29.9% | 0.65 | -43.4% |
| `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -18.5% | -6.6% | 43.7% | -0.14 | -0.02 | -0.39 | -11.8% | 723 | 39.8% | 0.97 | -33.9% |
| `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +4.8% | +0.9% | 38.1% | 0.16 | 0.38 | -0.43 | -16.6% | 176 | 40.9% | 1.07 | -66.7% |
| `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | -32.6% | -6.4% | 83.4% | 0.16 | -0.20 | 1.12 | +115.6% | 28 | 35.7% | 1.08 | +157.9% |
| `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 1h | long_short | -92.6% | -47.9% | 94.2% | -0.89 | -1.07 | -0.50 | -41.7% | 1,426 | 31.6% | 0.86 | +16.7% |
| `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo` | ETHUSDT | 4h | long_only | -49.9% | -12.9% | 65.6% | -0.17 | -0.23 | -0.05 | -13.4% | 179 | 61.5% | 0.91 | -66.7% |
| `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -93.6% | -49.7% | 93.7% | -2.02 | -1.68 | -2.76 | -68.9% | 2,180 | 40.8% | 0.74 | +16.7% |
| `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +40.1% | +5.8% | 67.2% | 0.36 | 0.37 | 0.36 | +10.6% | 54 | 42.6% | 1.34 | +157.9% |
| `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -84.9% | -37.7% | 89.6% | -0.64 | -0.49 | -0.96 | -56.2% | 896 | 30.5% | 0.88 | +16.7% |
| `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_only | -22.9% | -6.3% | 37.5% | -0.37 | -0.17 | -0.80 | -15.2% | 199 | 61.8% | 0.84 | +16.7% |
| `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -55.2% | -14.8% | 65.0% | -0.52 | -0.45 | -0.68 | -25.1% | 511 | 41.7% | 0.84 | -66.7% |
| `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 1d | long_short | +130.4% | +14.9% | 56.2% | 0.53 | 0.21 | 1.24 | +158.8% | 29 | 55.2% | 1.86 | +157.9% |
| `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -66.6% | -30.5% | 70.2% | -0.75 | -0.78 | -0.65 | -24.1% | 1,503 | 37.9% | 0.91 | -33.9% |
| `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -25.3% | -9.2% | 50.4% | 0.06 | 0.04 | 0.10 | -5.5% | 975 | 30.6% | 1.02 | -33.9% |
| `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo` | ETHUSDT | 4h | long_only | -35.8% | -8.5% | 65.1% | 0.01 | 0.01 | 0.01 | -11.4% | 166 | 59.6% | 1.01 | -66.7% |
| `alpha_1454_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +86.0% | +10.9% | 35.5% | 0.52 | 0.60 | 0.29 | +7.3% | 44 | 52.3% | 1.69 | +157.9% |
| `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 4h | long_short | +193.7% | +24.1% | 50.4% | 0.66 | 0.56 | 0.90 | +66.4% | 290 | 35.2% | 1.30 | -66.7% |
| `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -84.4% | -26.6% | 87.9% | -0.73 | -0.58 | -1.05 | -55.7% | 65 | 41.5% | 0.49 | +157.9% |
| `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo` | ETHUSDT | 1h | long_only | -65.0% | -23.1% | 73.4% | -0.63 | -0.36 | -1.20 | -44.4% | 748 | 53.2% | 0.87 | +16.7% |
| `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | +35.2% | +6.2% | 44.8% | 0.36 | 0.43 | 0.18 | -2.4% | 486 | 38.5% | 1.11 | -66.7% |
| `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -22.0% | -4.1% | 77.3% | 0.19 | -0.06 | 0.83 | +67.2% | 24 | 41.7% | 1.14 | +157.9% |
| `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +0.7% | +0.1% | 28.7% | 0.10 | 0.19 | -0.17 | -5.7% | 112 | 43.8% | 1.06 | -66.7% |
| `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 1h | long_short | -78.7% | -32.1% | 88.2% | -0.47 | -0.82 | 0.33 | +4.3% | 1,223 | 32.6% | 0.92 | +16.7% |
| `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo` | ETHUSDT | 1h | long_only | -90.9% | -45.1% | 91.3% | -1.95 | -1.55 | -2.75 | -67.2% | 1,691 | 39.7% | 0.71 | +16.7% |
| `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -74.0% | -36.0% | 75.1% | -0.74 | -0.43 | -1.52 | -49.7% | 2,188 | 35.5% | 0.92 | -33.9% |
| `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | ETHUSDT | 4h | long_short | -5.5% | -1.1% | 63.3% | 0.24 | 0.22 | 0.31 | +4.2% | 233 | 32.2% | 1.13 | -66.7% |
| `alpha_1465_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | -1.1% | -0.3% | 10.0% | -0.01 | -0.36 | 0.91 | +6.6% | 51 | 54.9% | 0.99 | +16.7% |
| `alpha_1466_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +19.1% | +3.0% | 42.3% | 0.24 | 0.27 | 0.17 | +1.8% | 34 | 47.1% | 1.27 | +157.9% |
| `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -40.1% | -15.6% | 59.7% | -0.11 | -0.05 | -0.26 | -18.5% | 778 | 31.1% | 0.98 | -33.9% |
| `alpha_1468_ethusdt_4h_hurst_variance_regime_3_96_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -17.0% | -3.7% | 41.6% | -0.08 | -0.23 | 0.33 | +6.8% | 300 | 42.3% | 0.97 | -66.7% |
| `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l` | ETHUSDT | 1d | long_short | -56.3% | -12.9% | 81.5% | -0.03 | -0.29 | 0.52 | +28.0% | 20 | 40.0% | 0.72 | +157.9% |
| `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo` | ETHUSDT | 1h | long_only | -57.8% | -19.4% | 76.7% | -0.34 | 0.24 | -1.56 | -59.8% | 654 | 52.5% | 0.91 | +16.7% |
| `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -48.4% | -15.3% | 57.8% | -0.26 | 0.02 | -0.89 | -39.1% | 904 | 39.3% | 0.95 | +16.7% |
| `alpha_1472_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +173.9% | +18.3% | 41.5% | 0.68 | 0.68 | 0.71 | +30.7% | 34 | 58.8% | 2.11 | +157.9% |
| `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo` | ETHUSDT | 4h | long_only | -57.7% | -15.8% | 65.0% | -0.41 | -0.38 | -0.48 | -24.6% | 161 | 52.8% | 0.79 | -66.7% |
| `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -75.2% | -29.5% | 84.4% | -0.45 | -0.32 | -0.73 | -47.9% | 757 | 32.6% | 0.90 | +16.7% |
| `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 4h | long_short | +118.2% | +16.9% | 60.6% | 0.56 | 0.34 | 1.11 | +92.1% | 237 | 36.3% | 1.26 | -66.7% |
| `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -82.5% | -25.2% | 87.2% | -0.82 | -0.63 | -1.26 | -53.2% | 49 | 42.9% | 0.43 | +157.9% |
| `alpha_1477_ethusdt_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +31.5% | +9.5% | 40.5% | 0.44 | 0.12 | 1.26 | +61.3% | 1,293 | 30.9% | 1.07 | -33.9% |
| `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +5.4% | +1.0% | 30.5% | 0.15 | 0.18 | 0.08 | -0.5% | 109 | 41.3% | 1.09 | -66.7% |
| `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1h | long_short | -77.1% | -30.9% | 87.9% | -0.48 | -0.80 | 0.23 | -1.4% | 1,044 | 32.7% | 0.91 | +16.7% |
| `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -50.6% | -20.9% | 55.4% | -0.63 | -0.33 | -1.34 | -32.9% | 1,049 | 36.8% | 0.90 | -33.9% |
| `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -18.2% | -3.9% | 30.3% | -0.19 | -0.26 | -0.04 | -3.0% | 195 | 36.4% | 0.90 | -66.7% |
| `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -67.1% | -16.9% | 86.0% | -0.10 | -0.36 | 0.53 | +28.3% | 23 | 34.8% | 0.74 | +157.9% |
| `alpha_1483_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | +2.6% | +0.7% | 10.2% | 0.13 | -0.15 | 0.92 | +7.0% | 50 | 64.0% | 1.11 | +16.7% |
| `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls` | ETHUSDT | 4h | long_short | -78.9% | -26.8% | 86.8% | -0.21 | -0.13 | -0.41 | -46.0% | 353 | 62.9% | 0.94 | -66.7% |
| `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +78.9% | +10.2% | 44.8% | 0.44 | 0.68 | -0.25 | -22.0% | 29 | 48.3% | 1.72 | +157.9% |
| `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 1h | long_short | -99.9% | -80.5% | 99.9% | -3.32 | -3.41 | -3.14 | -86.5% | 4,693 | 39.7% | 0.72 | +16.7% |
| `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -100.0% | 100.0% | 0.17 | 0.20 | 0.00 | +0.0% | 66 | 50.0% | 0.47 | +157.9% |
| `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo` | ETHUSDT | 1h | long_only | -31.3% | -9.0% | 45.0% | -0.26 | -0.17 | -0.43 | -17.5% | 703 | 52.6% | 0.94 | +16.7% |
| `alpha_1489_ethusdt_4h_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | +174.8% | +22.4% | 30.3% | 0.70 | 0.61 | 0.91 | +55.3% | 340 | 44.4% | 1.28 | -66.7% |
| `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +81.4% | +10.4% | 16.7% | 0.66 | 0.54 | 0.98 | +29.3% | 19 | 63.2% | 2.67 | +157.9% |
| `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -40.3% | -15.8% | 55.0% | -0.05 | -0.24 | 0.42 | +8.1% | 1,090 | 30.0% | 1.00 | -33.9% |
| `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -82.3% | -25.1% | 86.5% | -0.57 | -0.42 | -0.87 | -56.4% | 79 | 38.0% | 0.56 | +157.9% |
| `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 4h | long_short | +145.4% | +19.7% | 55.4% | 0.60 | 0.68 | 0.43 | +14.0% | 193 | 37.3% | 1.32 | -66.7% |
| `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | -32.7% | -9.4% | 44.6% | -0.19 | 0.21 | -1.13 | -36.4% | 709 | 34.8% | 0.96 | +16.7% |
| `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +115.2% | +16.6% | 50.4% | 0.55 | 0.53 | 0.61 | +30.7% | 180 | 36.1% | 1.32 | -66.7% |
| `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 30m | long_only | -15.6% | -5.5% | 39.0% | -0.10 | -0.09 | -0.14 | -5.2% | 834 | 39.1% | 0.98 | -33.9% |
| `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 1h | long_short | -62.2% | -21.6% | 74.2% | -0.19 | -0.28 | 0.03 | -14.9% | 974 | 33.9% | 0.97 | +16.7% |
| `alpha_1498_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +11.4% | +2.2% | 41.4% | 0.21 | 0.00 | 0.69 | +25.6% | 226 | 40.7% | 1.10 | -66.7% |
| `alpha_1499_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_ls` | NASDAQ | 1d | long_short | +9.4% | +14.4% | 5.9% | 1.28 | -0.89 | 4.47 | +13.7% | 5 | 40.0% | 3.49 | +12.2% |
| `alpha_1500_nasdaq_4h_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 4h | long_short | +10.2% | +15.5% | 6.2% | 1.18 | 1.61 | 0.58 | +1.7% | 42 | 47.6% | 1.49 | +12.1% |
| `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.42 | 1.88 | +1.3% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls` | NASDAQ | 4h | long_short | -0.4% | -0.5% | 18.9% | 0.09 | 0.15 | 0.00 | -0.9% | 38 | 36.8% | 1.02 | +12.1% |
| `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 1h | long_only | -6.6% | -9.7% | 15.0% | -0.69 | -0.13 | -1.62 | -5.7% | 113 | 50.4% | 0.85 | +11.9% |
| `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls` | NASDAQ | 1d | long_short | -5.2% | -7.6% | 13.5% | -0.39 | -1.29 | 0.14 | +0.0% | 3 | 33.3% | 0.49 | +12.2% |
| `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -10.7% | -15.5% | 17.6% | -1.80 | -2.34 | -0.13 | -0.2% | 161 | 32.3% | 0.70 | +11.9% |
| `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls` | NASDAQ | 1h | long_short | -22.3% | -31.3% | 26.8% | -1.71 | -2.18 | -0.82 | -4.4% | 246 | 30.1% | 0.76 | +11.9% |
| `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +0.5% | +0.8% | 5.0% | 0.16 | 0.97 | -1.92 | -2.3% | 26 | 34.6% | 1.07 | +12.1% |
| `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 30m | long_short | -23.6% | -33.1% | 27.9% | -1.77 | -1.79 | -1.75 | -8.5% | 297 | 28.6% | 0.76 | +11.9% |
| `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo` | NASDAQ | 4h | long_only | -18.0% | -25.6% | 20.5% | -2.96 | -2.86 | -3.18 | -6.2% | 92 | 34.8% | 0.42 | +12.1% |
| `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls` | NASDAQ | 1d | long_short | +3.0% | +4.6% | 7.2% | 0.37 | -1.47 | 0.87 | +4.1% | 2 | 50.0% | 6.58 | +12.2% |
| `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 4h | long_only | -7.1% | -10.4% | 12.6% | -0.69 | -0.83 | -0.44 | -1.8% | 31 | 45.2% | 0.68 | +12.1% |
| `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 1h | long_short | -25.0% | -34.9% | 28.0% | -2.88 | -2.40 | -3.84 | -12.5% | 163 | 33.1% | 0.57 | +11.9% |
| `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo` | NASDAQ | 1h | long_only | -37.6% | -50.5% | 38.4% | -5.70 | -4.20 | -8.65 | -22.5% | 378 | 34.1% | 0.46 | +11.9% |
| `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 4h | long_short | -10.7% | -15.5% | 21.9% | -0.73 | 0.48 | -2.55 | -13.4% | 40 | 35.0% | 0.73 | +12.1% |
| `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 1h | long_only | +3.1% | +4.7% | 3.1% | 0.97 | 1.83 | -0.53 | -0.6% | 27 | 55.6% | 1.57 | +11.9% |
| `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo` | NASDAQ | 1d | long_only | -8.4% | -12.2% | 14.3% | -0.72 | -0.40 | -1.17 | -6.7% | 5 | 0.0% | 0.00 | +12.2% |
| `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -29.1% | -40.1% | 32.6% | -3.23 | -4.06 | -1.39 | -4.6% | 333 | 30.0% | 0.63 | +11.9% |
| `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 1h | long_short | -10.6% | -15.4% | 23.0% | -0.70 | -0.47 | -1.21 | -5.6% | 151 | 33.8% | 0.85 | +11.9% |
| `alpha_1519_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +0.8% | +1.2% | 1.8% | 0.33 | -0.91 | 3.93 | +2.5% | 3 | 33.3% | 1.59 | +12.2% |
| `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 4h | long_only | -6.8% | -10.0% | 17.4% | -0.45 | 0.25 | -1.46 | -8.0% | 27 | 55.6% | 0.79 | +12.1% |
| `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls` | NASDAQ | 1d | long_short | -1.6% | -2.3% | 8.8% | -0.11 | 0.00 | -0.20 | -1.6% | 2 | 50.0% | 0.24 | +12.2% |
| `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 30m | long_short | -22.0% | -30.9% | 25.7% | -1.71 | -1.82 | -1.51 | -7.4% | 267 | 27.7% | 0.76 | +11.9% |
| `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 1h | long_only | -5.0% | -7.4% | 14.5% | -0.38 | -0.36 | -0.44 | -2.5% | 101 | 50.5% | 0.92 | +11.9% |
| `alpha_1524_nasdaq_4h_asymmetric_semivariance_36_0_32_momentum_ls` | NASDAQ | 4h | long_short | +3.4% | +5.1% | 14.7% | 0.34 | 0.46 | 0.18 | +0.2% | 31 | 45.2% | 1.17 | +12.1% |
| `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 4h | long_only | +6.4% | +9.6% | 4.2% | 1.39 | 2.01 | -0.40 | -0.5% | 19 | 42.1% | 1.92 | +12.1% |
| `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo` | NASDAQ | 1h | long_only | -34.1% | -46.3% | 35.5% | -5.62 | -4.93 | -7.03 | -16.7% | 295 | 29.5% | 0.41 | +11.9% |
| `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 4h | long_short | -0.8% | -1.2% | 10.3% | 0.01 | 0.51 | -0.95 | -3.9% | 78 | 43.6% | 1.00 | +12.1% |
| `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo` | NASDAQ | 1d | long_only | -7.7% | -11.3% | 12.0% | -1.30 | -1.28 | -1.35 | -2.7% | 2 | 0.0% | 0.00 | +12.2% |
| `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -44.5% | -58.4% | 47.6% | -4.69 | -5.75 | -2.21 | -8.0% | 514 | 28.2% | 0.59 | +11.9% |
| `alpha_1530_nasdaq_1h_asymmetric_semivariance_24_0_32_momentum_ls` | NASDAQ | 1h | long_short | -20.9% | -29.5% | 27.6% | -1.58 | -2.95 | 1.30 | +5.4% | 219 | 29.7% | 0.76 | +11.9% |
| `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.6% | +1.0% | 10.8% | 0.14 | -0.05 | 0.34 | +1.0% | 5 | 60.0% | 1.32 | +12.2% |
| `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | NASDAQ | 1h | long_only | -1.2% | -1.8% | 3.0% | -1.16 | 0.85 | -2.68 | -1.5% | 5 | 40.0% | 0.27 | +11.9% |
| `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 4h | long_short | -12.7% | -18.4% | 22.7% | -1.02 | 0.33 | -3.18 | -14.3% | 35 | 37.1% | 0.63 | +12.1% |
| `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -23.2% | -32.5% | 25.5% | -2.77 | -3.30 | -1.77 | -5.6% | 186 | 35.0% | 0.63 | +11.9% |
| `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo` | NASDAQ | 4h | long_only | -9.2% | -13.5% | 12.1% | -1.94 | -2.13 | -1.56 | -2.5% | 67 | 35.8% | 0.57 | +12.1% |
| `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | long_only | -2.8% | -4.1% | 4.5% | -0.81 | -1.57 | 1.88 | +1.3% | 2 | 50.0% | 0.26 | +12.2% |
| `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | long_short | -13.3% | -19.2% | 25.0% | -1.18 | -3.72 | 2.59 | +11.4% | 93 | 39.8% | 0.75 | +12.1% |
| `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 30m | long_short | -16.9% | -24.1% | 21.7% | -1.35 | -1.60 | -0.86 | -4.0% | 234 | 28.2% | 0.80 | +11.9% |
| `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 1d | long_short | -7.8% | -11.4% | 14.5% | -0.49 | -0.95 | -0.13 | -1.8% | 4 | 50.0% | 0.05 | +12.2% |
| `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo` | NASDAQ | 1h | long_only | -12.4% | -17.9% | 18.0% | -1.71 | -1.59 | -2.02 | -6.2% | 118 | 41.5% | 0.67 | +11.9% |
| `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -24.2% | -33.9% | 31.3% | -3.45 | -3.49 | -3.42 | -6.7% | 255 | 29.4% | 0.61 | +11.9% |
| `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls` | NASDAQ | 4h | long_short | +2.7% | +4.0% | 16.5% | 0.29 | 0.81 | -0.36 | -3.0% | 25 | 52.0% | 1.16 | +12.1% |
| `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 1h | long_short | -8.5% | -12.3% | 23.1% | -0.55 | -0.13 | -1.39 | -6.5% | 131 | 36.6% | 0.87 | +11.9% |
| `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo` | NASDAQ | 1d | long_only | +7.4% | +11.2% | 10.8% | 0.76 | 1.44 | -0.04 | -0.6% | 7 | 71.4% | 3.95 | +12.2% |
| `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +7.2% | +11.0% | 3.5% | 1.38 | 1.89 | 0.23 | +0.3% | 24 | 54.2% | 1.75 | +12.1% |
| `alpha_1546_nasdaq_1h_asymmetric_semivariance_24_0_42_momentum_ls` | NASDAQ | 1h | long_short | -20.8% | -29.4% | 27.6% | -1.69 | -2.97 | 0.39 | +1.3% | 191 | 30.9% | 0.73 | +11.9% |
| `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 4h | long_only | +6.6% | +10.0% | 6.7% | 1.10 | 2.21 | -1.75 | -3.0% | 28 | 50.0% | 1.54 | +12.1% |
| `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | long_only | -0.0% | -0.0% | 1.1% | -0.02 | -0.42 | 0.81 | +0.3% | 1 | 0.0% | 0.00 | +12.2% |
| `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 1h | long_short | -63.0% | -77.3% | 63.6% | -8.87 | -7.72 | -11.43 | -36.1% | 814 | 32.2% | 0.44 | +11.9% |
| `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo` | NASDAQ | 1d | long_only | -8.7% | -12.7% | 12.9% | -1.49 | -1.28 | -1.93 | -3.8% | 2 | 0.0% | 0.00 | +12.2% |
| `alpha_1551_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_ls` | NASDAQ | 4h | long_short | -15.7% | -22.4% | 26.5% | -1.17 | -2.93 | 1.26 | +6.2% | 72 | 45.8% | 0.71 | +12.1% |
| `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 1h | long_only | -13.7% | -19.7% | 19.1% | -1.98 | -1.29 | -3.61 | -7.6% | 131 | 32.8% | 0.67 | +11.9% |
| `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo` | NASDAQ | 30m | long_only | -1.5% | -2.2% | 10.0% | -0.08 | 0.71 | -1.88 | -5.7% | 150 | 33.3% | 0.98 | +11.9% |
| `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 1d | long_short | -8.0% | -11.7% | 15.3% | -0.58 | -0.60 | -0.69 | -4.8% | 4 | 50.0% | 0.39 | +12.2% |
| `alpha_1555_nasdaq_4h_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 4h | long_short | -31.8% | -43.5% | 35.2% | -4.05 | -6.11 | 0.11 | +0.1% | 203 | 36.0% | 0.50 | +12.1% |
| `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 1h | long_only | -7.4% | -10.8% | 15.6% | -0.81 | -0.09 | -2.03 | -6.7% | 105 | 47.6% | 0.82 | +11.9% |
| `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -44.5% | -58.4% | 47.7% | -5.04 | -6.77 | -2.32 | -9.7% | 521 | 31.5% | 0.60 | +11.9% |
| `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | NASDAQ | 1h | long_only | -2.9% | -4.3% | 3.8% | -2.22 | -0.65 | -4.00 | -2.6% | 5 | 20.0% | 0.12 | +11.9% |
| `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 4h | long_short | -18.9% | -26.8% | 28.9% | -1.19 | -0.55 | -2.21 | -13.9% | 46 | 30.4% | 0.64 | +12.1% |
| `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo` | NASDAQ | 1d | long_only | +0.1% | +0.1% | 10.8% | 0.08 | 0.22 | -0.04 | -0.6% | 4 | 50.0% | 1.04 | +12.2% |
| `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls` | NASDAQ | 4h | long_short | -4.5% | -6.7% | 14.4% | -0.23 | -0.39 | -0.00 | -0.8% | 24 | 45.8% | 0.80 | +12.1% |
| `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.42 | 1.88 | +1.3% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 1h | long_short | -13.1% | -18.9% | 23.2% | -1.00 | -0.32 | -2.52 | -9.8% | 116 | 35.3% | 0.76 | +11.9% |
| `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -35.5% | -48.0% | 39.0% | -2.91 | -3.09 | -2.55 | -11.9% | 362 | 27.9% | 0.67 | +11.9% |
| `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo` | NASDAQ | 4h | long_only | -10.0% | -14.5% | 12.4% | -1.36 | -1.46 | -1.14 | -2.8% | 29 | 48.3% | 0.53 | +12.1% |
| `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 1h | long_short | -23.6% | -33.1% | 29.9% | -1.94 | -1.68 | -2.47 | -11.0% | 246 | 54.5% | 0.73 | +11.9% |
| `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +6.6% | +10.0% | 1.9% | 1.81 | 2.29 | 0.40 | +0.3% | 16 | 50.0% | 2.44 | +12.1% |
| `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo` | NASDAQ | 30m | long_only | -1.8% | -2.7% | 9.9% | -0.13 | 0.61 | -1.78 | -5.2% | 138 | 33.3% | 0.97 | +11.9% |
| `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 1h | long_short | -57.5% | -72.0% | 58.0% | -8.20 | -7.29 | -10.20 | -30.8% | 664 | 31.8% | 0.43 | +11.9% |
| `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 1d | long_short | -0.9% | -1.3% | 14.6% | 0.02 | 1.72 | -1.19 | -7.8% | 4 | 50.0% | 0.94 | +12.2% |
| `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 1h | long_only | -1.8% | -2.6% | 12.2% | -0.10 | -0.02 | -0.23 | -1.2% | 91 | 50.5% | 0.98 | +11.9% |
| `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +1.1% | +1.7% | 8.0% | 0.19 | 0.94 | -1.23 | -4.1% | 52 | 44.2% | 1.06 | +12.1% |
| `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo` | NASDAQ | 1d | long_only | -9.4% | -13.7% | 13.5% | -1.62 | -1.29 | -2.30 | -4.4% | 2 | 0.0% | 0.00 | +12.2% |
| `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo` | NASDAQ | 4h | long_only | -13.4% | -19.4% | 15.4% | -1.96 | -1.76 | -2.42 | -5.2% | 93 | 39.8% | 0.58 | +12.1% |
| `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1h | long_short | -17.3% | -24.6% | 18.1% | -2.45 | -2.43 | -2.56 | -7.1% | 162 | 42.6% | 0.61 | +11.9% |
| `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -2.0% | -3.0% | 13.1% | -0.07 | -0.06 | -0.10 | -0.9% | 130 | 35.4% | 0.98 | +11.9% |
| `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.4% | +0.6% | 10.8% | 0.11 | 0.31 | -0.04 | -0.6% | 3 | 66.7% | 1.20 | +12.2% |
| `alpha_1578_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -30.7% | -42.1% | 35.6% | -3.70 | -5.80 | 0.07 | -0.1% | 368 | 32.3% | 0.63 | +11.9% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | 2.59 | +11.4% | 25.0% | 93 | 0.00 | `2026-12-07` |
| **#2** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#3** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#4** | `alpha_438_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1d | 1.73 | +5.6% | 14.2% | 45 | 0.00 | `2026-12-02` |
| **#5** | `alpha_766_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 4h | 1.58 | +5.8% | 19.3% | 248 | 0.00 | `2026-12-04` |
| **#6** | `alpha_929_ethusdt_1d_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.48 | +160.9% | 34.9% | 54 | 0.00 | `2026-12-05` |
| **#7** | `alpha_678_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | XAUUSD | 4h | 1.47 | +45.8% | 20.2% | 166 | 0.00 | `2026-12-04` |
| **#8** | `alpha_1271_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.37 | +150.3% | 42.5% | 76 | 0.00 | `2026-12-07` |
| **#9** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_1499_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1519_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1380_nasdaq_1d_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1320_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1297_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1330_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1276_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1376_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1263_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1356_nasdaq_1d_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1281_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1250_ethusdt_1d_kalman_efficiency_trend_40_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1354_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1311_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1285_ethusdt_1d_kalman_efficiency_trend_40_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1368_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1275_ethusdt_30m_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1253_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1283_ethusdt_4h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1252_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1384_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1339_nasdaq_1d_asymmetric_semivariance_36_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1390_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1279_ethusdt_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1307_ethusdt_4h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1315_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1578_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1385_nasdaq_30m_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1247_xauusd_1d_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1293_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `LIQUIDATED, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1306_ethusdt_1d_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1233_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1386_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1302_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1313_ethusdt_30m_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1292_ethusdt_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1324_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1314_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1282_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1268_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1286_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1241_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1290_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1305_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1335_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1265_ethusdt_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1400_nasdaq_4h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1254_ethusdt_1h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1326_ethusdt_30m_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1329_nasdaq_4h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1294_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1261_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1239_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1288_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1259_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1289_ethusdt_1d_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1260_ethusdt_1d_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1401_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1238_xauusd_1h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1274_ethusdt_4h_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1406_nasdaq_1d_hurst_variance_regime_8_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1272_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1316_ethusdt_1d_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1273_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1353_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1343_nasdaq_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1299_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1341_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1319_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1357_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1327_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1346_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1403_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1372_nasdaq_30m_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1243_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1396_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1377_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1251_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1352_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1336_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1331_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1361_nasdaq_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1245_xauusd_1h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1351_nasdaq_4h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1407_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1374_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1382_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1322_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1399_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1270_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1350_nasdaq_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1392_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1388_nasdaq_4h_asymmetric_semivariance_24_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1402_nasdaq_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1358_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1277_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1317_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1266_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1345_nasdaq_1h_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1296_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1295_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1395_nasdaq_1d_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1398_nasdaq_30m_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1365_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1284_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1332_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1371_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1334_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1378_nasdaq_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1328_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1375_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1362_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1262_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1304_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1323_ethusdt_1h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1340_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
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
- `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1312_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1404_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1379_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1310_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1342_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1369_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1291_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1325_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1256_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1269_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1236_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1303_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1242_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1309_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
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
