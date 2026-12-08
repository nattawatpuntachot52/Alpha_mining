# Alpha_mining — Alpha Mining Daily Summary (2026-12-08)

- **Generated (UTC):** `2026-12-08T01:57:13Z`
- **Models Tested Today:** `308` (`ETHUSDT`: 111, `NASDAQ`: 160, `XAUUSD`: 37) | **Rounds:** `[1, 2]` | **Cumulative Trials (`N_trials`):** `1716`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=1716` trials = `0.997829`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-08 — 308 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +1.4% | +0.2% | 23.9% | 0.08 | 0.12 | 0.02 | -1.4% | 53 | 43.4% | 1.06 | +104.7% |
| `alpha_1410_xauusd_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | XAUUSD | 4h | long_short | +47.4% | +8.1% | 20.2% | 0.57 | 0.32 | 0.97 | +31.4% | 230 | 41.3% | 1.33 | +112.0% |
| `alpha_1411_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +26.4% | +4.0% | 20.2% | 0.43 | 0.49 | 0.39 | +8.8% | 56 | 46.4% | 1.46 | +104.7% |
| `alpha_1412_xauusd_4h_asymmetric_semivariance_24_0_22_momentum_ls` | XAUUSD | 4h | long_short | -21.9% | -4.8% | 41.5% | -0.19 | -0.70 | 0.59 | +18.0% | 439 | 38.7% | 0.93 | +112.0% |
| `alpha_1413_xauusd_1h_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 1h | long_only | -5.2% | -1.3% | 25.2% | -0.07 | -0.46 | 0.66 | +9.4% | 475 | 33.5% | 0.96 | +111.5% |
| `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 30m | long_only | -94.6% | -62.0% | 94.6% | -9.09 | -12.27 | -4.74 | -44.3% | 5,094 | 22.5% | 0.48 | +81.8% |
| `alpha_1415_xauusd_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | XAUUSD | 1d | long_only | -0.4% | -0.1% | 12.7% | 0.03 | -0.28 | 0.47 | +7.5% | 81 | 48.1% | 1.02 | +104.7% |
| `alpha_1416_xauusd_4h_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 4h | long_short | -13.0% | -2.7% | 37.0% | -0.13 | -0.92 | 0.89 | +25.5% | 494 | 41.1% | 0.95 | +112.0% |
| `alpha_1417_xauusd_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 30m | long_short | -28.7% | -10.6% | 37.6% | -0.51 | -0.99 | 0.40 | +5.9% | 849 | 33.6% | 0.89 | +81.8% |
| `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 15m | long_only | -43.7% | -20.8% | 44.9% | -4.15 | -5.08 | -1.26 | -3.8% | 1,183 | 26.7% | 0.51 | +61.2% |
| `alpha_1419_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_ls` | XAUUSD | 1d | long_short | +16.6% | +2.6% | 31.5% | 0.24 | 0.25 | 0.25 | +5.6% | 69 | 37.7% | 1.23 | +104.7% |
| `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1h | long_only | -24.1% | -6.7% | 33.8% | -0.68 | 0.14 | -1.53 | -25.4% | 501 | 65.1% | 0.80 | +111.5% |
| `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 5m | long_only | -71.4% | -57.2% | 71.6% | -7.64 | -7.62 | -7.69 | -31.5% | 3,243 | 17.7% | 0.54 | +8.9% |
| `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo` | XAUUSD | 4h | long_only | -0.4% | -0.1% | 18.2% | 0.04 | 0.40 | -0.49 | -9.3% | 220 | 53.2% | 1.01 | +112.0% |
| `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 15m | long_short | -100.0% | -97.1% | 100.0% | -19.26 | -21.30 | -15.28 | -88.9% | 17,277 | 19.7% | 0.42 | +61.2% |
| `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 30m | long_short | -67.2% | -31.0% | 71.4% | -2.56 | -4.06 | -0.54 | -10.1% | 2,055 | 31.5% | 0.74 | +81.8% |
| `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 1h | long_only | -40.7% | -12.3% | 40.7% | -1.77 | -2.16 | -0.79 | -6.5% | 815 | 35.5% | 0.62 | +111.5% |
| `alpha_1426_xauusd_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | XAUUSD | 1d | long_short | +52.1% | +7.2% | 23.7% | 0.50 | 0.14 | 1.02 | +46.3% | 43 | 44.2% | 1.79 | +104.7% |
| `alpha_1427_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 4h | long_only | +29.3% | +5.3% | 18.4% | 0.54 | 0.60 | 0.49 | +9.6% | 277 | 46.2% | 1.24 | +112.0% |
| `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | -4.3% | -0.9% | 43.3% | 0.12 | 0.27 | -0.31 | -15.9% | 243 | 36.2% | 1.06 | -67.2% |
| `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 1d | long_short | +195.8% | +19.8% | 83.2% | 0.60 | 0.21 | 1.61 | +276.1% | 35 | 51.4% | 1.93 | +149.7% |
| `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +89.8% | +13.7% | 51.2% | 0.51 | 0.78 | -0.14 | -19.6% | 128 | 38.3% | 1.33 | -67.2% |
| `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +64.5% | +8.7% | 26.4% | 0.57 | 0.50 | 0.82 | +20.9% | 13 | 61.5% | 2.76 | +149.7% |
| `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | +12.0% | +2.9% | 33.9% | 0.23 | 0.73 | -0.86 | -26.8% | 462 | 42.0% | 1.07 | +12.1% |
| `alpha_1433_ethusdt_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +33.7% | +10.1% | 45.5% | 0.44 | 0.23 | 0.98 | +40.6% | 1,228 | 30.0% | 1.08 | -34.9% |
| `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 4h | long_short | +187.6% | +23.6% | 50.2% | 0.66 | 0.68 | 0.59 | +30.1% | 325 | 36.3% | 1.27 | -67.2% |
| `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 15m | long_short | -100.0% | -98.5% | 100.0% | -9.87 | -10.22 | -9.05 | -93.3% | 9,834 | 21.4% | 0.59 | -59.1% |
| `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -87.0% | -28.9% | 91.1% | -0.64 | -0.57 | -0.77 | -54.1% | 94 | 44.7% | 0.59 | +149.7% |
| `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 5m | long_only | -92.3% | -82.5% | 93.1% | -5.50 | -4.98 | -7.08 | -57.0% | 2,762 | 59.7% | 0.63 | -43.8% |
| `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo` | ETHUSDT | 1h | long_only | -41.2% | -12.4% | 54.4% | -0.36 | -0.11 | -0.92 | -29.6% | 857 | 53.1% | 0.93 | +12.1% |
| `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 5m | long_short | -74.9% | -60.8% | 75.7% | -3.79 | -4.05 | -3.20 | -30.6% | 1,399 | 29.9% | 0.65 | -43.8% |
| `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -20.1% | -7.2% | 43.7% | -0.16 | -0.06 | -0.39 | -11.8% | 722 | 39.8% | 0.97 | -34.9% |
| `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +4.8% | +0.9% | 38.1% | 0.16 | 0.38 | -0.43 | -16.6% | 176 | 40.9% | 1.07 | -67.2% |
| `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | -32.6% | -6.4% | 83.4% | 0.16 | -0.20 | 1.12 | +115.6% | 28 | 35.7% | 1.08 | +149.7% |
| `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 1h | long_short | -92.6% | -47.9% | 94.2% | -0.89 | -1.07 | -0.50 | -41.7% | 1,425 | 31.6% | 0.86 | +12.1% |
| `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo` | ETHUSDT | 4h | long_only | -49.9% | -12.9% | 65.6% | -0.17 | -0.23 | -0.05 | -13.4% | 179 | 61.5% | 0.91 | -67.2% |
| `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -93.6% | -49.7% | 93.7% | -2.02 | -1.68 | -2.76 | -68.9% | 2,180 | 40.8% | 0.74 | +12.1% |
| `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +40.1% | +5.8% | 67.2% | 0.36 | 0.37 | 0.36 | +10.6% | 54 | 42.6% | 1.34 | +149.7% |
| `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -85.1% | -37.9% | 89.6% | -0.64 | -0.50 | -0.96 | -56.2% | 895 | 30.4% | 0.88 | +12.1% |
| `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_only | -22.9% | -6.3% | 37.5% | -0.37 | -0.17 | -0.80 | -15.2% | 199 | 61.8% | 0.84 | +12.1% |
| `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -55.6% | -15.0% | 65.0% | -0.52 | -0.46 | -0.68 | -25.1% | 510 | 41.6% | 0.84 | -67.2% |
| `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 1d | long_short | +130.4% | +14.9% | 56.2% | 0.53 | 0.21 | 1.24 | +158.8% | 29 | 55.2% | 1.86 | +149.7% |
| `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -67.2% | -31.0% | 69.7% | -0.76 | -0.80 | -0.65 | -24.1% | 1,502 | 37.9% | 0.90 | -34.9% |
| `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -25.1% | -9.2% | 50.4% | 0.06 | 0.05 | 0.10 | -5.5% | 974 | 30.5% | 1.02 | -34.9% |
| `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo` | ETHUSDT | 4h | long_only | -35.8% | -8.5% | 65.1% | 0.01 | 0.01 | 0.01 | -11.4% | 166 | 59.6% | 1.01 | -67.2% |
| `alpha_1454_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +79.6% | +10.3% | 35.5% | 0.50 | 0.57 | 0.29 | +7.3% | 44 | 50.0% | 1.65 | +149.7% |
| `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 4h | long_short | +199.9% | +24.6% | 50.4% | 0.67 | 0.58 | 0.90 | +66.4% | 290 | 35.2% | 1.31 | -67.2% |
| `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -84.4% | -26.6% | 87.9% | -0.73 | -0.58 | -1.05 | -55.7% | 65 | 41.5% | 0.49 | +149.7% |
| `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo` | ETHUSDT | 1h | long_only | -64.6% | -22.9% | 73.4% | -0.62 | -0.35 | -1.20 | -44.4% | 748 | 53.3% | 0.87 | +12.1% |
| `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | +33.6% | +6.0% | 44.8% | 0.35 | 0.42 | 0.18 | -2.4% | 486 | 38.5% | 1.11 | -67.2% |
| `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -27.6% | -5.3% | 77.3% | 0.16 | -0.09 | 0.83 | +67.2% | 24 | 41.7% | 1.10 | +149.7% |
| `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +0.7% | +0.1% | 28.7% | 0.10 | 0.19 | -0.17 | -5.7% | 112 | 43.8% | 1.06 | -67.2% |
| `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 1h | long_short | -78.6% | -32.0% | 88.2% | -0.47 | -0.82 | 0.33 | +4.3% | 1,222 | 32.6% | 0.92 | +12.1% |
| `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo` | ETHUSDT | 1h | long_only | -90.9% | -45.1% | 91.3% | -1.95 | -1.55 | -2.75 | -67.2% | 1,691 | 39.7% | 0.71 | +12.1% |
| `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -74.5% | -36.5% | 74.8% | -0.75 | -0.45 | -1.52 | -49.7% | 2,187 | 35.4% | 0.92 | -34.9% |
| `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | ETHUSDT | 4h | long_short | -1.4% | -0.3% | 63.3% | 0.26 | 0.24 | 0.31 | +4.2% | 232 | 32.3% | 1.14 | -67.2% |
| `alpha_1465_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | -1.1% | -0.3% | 10.0% | -0.01 | -0.36 | 0.91 | +6.6% | 51 | 54.9% | 0.99 | +12.1% |
| `alpha_1466_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +19.1% | +3.0% | 42.3% | 0.24 | 0.27 | 0.17 | +1.8% | 34 | 47.1% | 1.27 | +149.7% |
| `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -40.6% | -15.9% | 59.7% | -0.12 | -0.06 | -0.26 | -18.5% | 777 | 31.0% | 0.98 | -34.9% |
| `alpha_1468_ethusdt_4h_hurst_variance_regime_3_96_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -17.0% | -3.7% | 41.6% | -0.08 | -0.23 | 0.33 | +6.8% | 300 | 42.3% | 0.97 | -67.2% |
| `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l` | ETHUSDT | 1d | long_short | -56.3% | -12.9% | 81.5% | -0.03 | -0.29 | 0.52 | +28.0% | 20 | 40.0% | 0.72 | +149.7% |
| `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo` | ETHUSDT | 1h | long_only | -57.3% | -19.2% | 76.7% | -0.33 | 0.25 | -1.56 | -59.8% | 654 | 52.6% | 0.91 | +12.1% |
| `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -48.4% | -15.3% | 57.8% | -0.26 | 0.02 | -0.89 | -39.1% | 904 | 39.3% | 0.95 | +12.1% |
| `alpha_1472_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +137.5% | +15.5% | 41.5% | 0.60 | 0.58 | 0.71 | +30.7% | 34 | 55.9% | 1.98 | +149.7% |
| `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo` | ETHUSDT | 4h | long_only | -57.7% | -15.8% | 65.0% | -0.41 | -0.38 | -0.48 | -24.6% | 161 | 52.8% | 0.79 | -67.2% |
| `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -75.7% | -29.8% | 84.4% | -0.46 | -0.33 | -0.73 | -47.9% | 756 | 32.5% | 0.90 | +12.1% |
| `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 4h | long_short | +122.8% | +17.4% | 60.6% | 0.56 | 0.35 | 1.11 | +92.1% | 237 | 36.3% | 1.27 | -67.2% |
| `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -82.5% | -25.2% | 87.2% | -0.82 | -0.63 | -1.26 | -53.2% | 49 | 42.9% | 0.43 | +149.7% |
| `alpha_1477_ethusdt_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +29.2% | +8.9% | 40.1% | 0.43 | 0.11 | 1.26 | +61.3% | 1,292 | 30.9% | 1.07 | -34.9% |
| `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +5.4% | +1.0% | 30.5% | 0.15 | 0.18 | 0.08 | -0.5% | 109 | 41.3% | 1.09 | -67.2% |
| `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1h | long_short | -76.9% | -30.7% | 87.9% | -0.48 | -0.79 | 0.23 | -1.4% | 1,043 | 32.7% | 0.91 | +12.1% |
| `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -51.6% | -21.4% | 55.4% | -0.65 | -0.36 | -1.34 | -32.9% | 1,048 | 36.7% | 0.90 | -34.9% |
| `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -18.2% | -3.9% | 30.3% | -0.19 | -0.26 | -0.04 | -3.0% | 195 | 36.4% | 0.90 | -67.2% |
| `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -68.2% | -17.4% | 86.0% | -0.11 | -0.37 | 0.53 | +28.3% | 23 | 30.4% | 0.72 | +149.7% |
| `alpha_1483_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | +2.6% | +0.7% | 10.2% | 0.13 | -0.15 | 0.92 | +7.0% | 50 | 64.0% | 1.11 | +12.1% |
| `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls` | ETHUSDT | 4h | long_short | -78.9% | -26.8% | 86.8% | -0.21 | -0.13 | -0.41 | -46.0% | 353 | 62.9% | 0.94 | -67.2% |
| `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +78.9% | +10.2% | 44.8% | 0.44 | 0.68 | -0.25 | -22.0% | 29 | 48.3% | 1.72 | +149.7% |
| `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 1h | long_short | -99.9% | -80.5% | 99.9% | -3.32 | -3.41 | -3.14 | -86.5% | 4,690 | 39.7% | 0.72 | +12.1% |
| `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -100.0% | 100.0% | -0.24 | -0.29 | 0.00 | +0.0% | 66 | 50.0% | 0.48 | +149.7% |
| `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo` | ETHUSDT | 1h | long_only | -31.5% | -9.1% | 45.0% | -0.26 | -0.18 | -0.43 | -17.5% | 702 | 52.6% | 0.94 | +12.1% |
| `alpha_1489_ethusdt_4h_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | +180.3% | +22.9% | 30.3% | 0.71 | 0.62 | 0.91 | +55.3% | 340 | 44.4% | 1.28 | -67.2% |
| `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +81.4% | +10.5% | 16.7% | 0.66 | 0.54 | 0.98 | +29.3% | 19 | 63.2% | 2.67 | +149.7% |
| `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -41.2% | -16.2% | 54.2% | -0.06 | -0.25 | 0.42 | +8.1% | 1,089 | 29.9% | 0.99 | -34.9% |
| `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -82.3% | -25.1% | 86.5% | -0.57 | -0.42 | -0.87 | -56.4% | 79 | 38.0% | 0.56 | +149.7% |
| `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 4h | long_short | +135.9% | +18.8% | 55.4% | 0.59 | 0.65 | 0.43 | +14.0% | 193 | 37.3% | 1.31 | -67.2% |
| `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | -32.7% | -9.5% | 44.6% | -0.19 | 0.21 | -1.13 | -36.4% | 709 | 34.8% | 0.96 | +12.1% |
| `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +115.2% | +16.6% | 50.4% | 0.55 | 0.53 | 0.61 | +30.7% | 180 | 36.1% | 1.32 | -67.2% |
| `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 30m | long_only | -17.2% | -6.1% | 39.0% | -0.13 | -0.12 | -0.14 | -5.2% | 832 | 38.9% | 0.98 | -34.9% |
| `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 1h | long_short | -61.4% | -21.2% | 74.2% | -0.18 | -0.27 | 0.03 | -14.9% | 973 | 33.9% | 0.97 | +12.1% |
| `alpha_1498_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +11.4% | +2.2% | 41.4% | 0.21 | 0.00 | 0.69 | +25.6% | 226 | 40.7% | 1.10 | -67.2% |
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
| `alpha_1579_xauusd_1d_comp_asymmetric_donchian_b_filter_lo` | XAUUSD | 1d | long_only | +79.8% | +10.3% | 11.7% | 0.89 | 0.79 | 1.10 | +35.0% | 20 | 50.0% | 5.22 | +104.7% |
| `alpha_1580_xauusd_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | XAUUSD | 4h | long_short | +28.4% | +5.1% | 20.2% | 0.41 | 0.21 | 0.71 | +20.4% | 204 | 37.8% | 1.24 | +112.0% |
| `alpha_1581_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +21.2% | +3.3% | 11.7% | 0.43 | 0.53 | 0.40 | +7.7% | 32 | 65.6% | 1.98 | +104.7% |
| `alpha_1582_xauusd_4h_asymmetric_semivariance_24_0_32_momentum_ls` | XAUUSD | 4h | long_short | -9.8% | -2.1% | 31.9% | -0.05 | -0.40 | 0.43 | +11.3% | 377 | 39.0% | 0.98 | +112.0% |
| `alpha_1583_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 30m | long_only | -22.0% | -7.9% | 32.1% | -0.72 | -1.00 | -0.08 | -1.3% | 824 | 25.7% | 0.83 | +81.8% |
| `alpha_1584_xauusd_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | XAUUSD | 1h | long_short | -21.5% | -5.9% | 41.8% | -0.23 | -0.87 | 0.66 | +17.5% | 694 | 33.4% | 0.93 | +111.5% |
| `alpha_1585_xauusd_1d_hurst_variance_regime_4_48_0_2_2_0_lo` | XAUUSD | 1d | long_only | +14.6% | +2.3% | 10.8% | 0.38 | 0.14 | 0.74 | +11.8% | 69 | 49.3% | 1.40 | +104.7% |
| `alpha_1586_xauusd_4h_comp_asymmetric_impulse_ef_agree_lo` | XAUUSD | 4h | long_only | +0.2% | +0.0% | 16.5% | 0.05 | -0.23 | 0.47 | +7.8% | 177 | 52.0% | 1.02 | +112.0% |
| `alpha_1587_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 1h | long_only | -67.9% | -24.8% | 69.6% | -2.44 | -3.02 | -1.16 | -15.9% | 1,856 | 27.1% | 0.61 | +111.5% |
| `alpha_1588_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 15m | long_short | -91.7% | -63.7% | 91.9% | -7.77 | -9.42 | -3.38 | -22.7% | 4,475 | 25.5% | 0.47 | +61.2% |
| `alpha_1589_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_ls` | XAUUSD | 1d | long_short | +53.8% | +7.4% | 19.7% | 0.53 | 0.48 | 0.66 | +24.7% | 56 | 48.2% | 1.81 | +104.7% |
| `alpha_1590_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_lo` | XAUUSD | 4h | long_only | +17.3% | +3.3% | 19.4% | 0.34 | 0.58 | 0.02 | -1.2% | 193 | 56.0% | 1.17 | +112.0% |
| `alpha_1591_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 30m | long_only | -17.5% | -6.2% | 30.1% | -0.53 | 0.33 | -1.60 | -21.3% | 868 | 66.5% | 0.89 | +81.8% |
| `alpha_1592_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 5m | long_only | -67.3% | -53.1% | 67.5% | -7.08 | -6.64 | -8.25 | -30.4% | 2,911 | 17.7% | 0.54 | +8.9% |
| `alpha_1593_xauusd_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls` | XAUUSD | 1d | long_short | +48.9% | +6.9% | 25.8% | 0.49 | -0.05 | 1.24 | +58.1% | 37 | 48.6% | 1.75 | +104.7% |
| `alpha_1594_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 4h | long_only | +38.3% | +6.7% | 7.8% | 0.93 | 0.77 | 1.22 | +18.9% | 196 | 54.6% | 1.62 | +112.0% |
| `alpha_1595_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 15m | long_short | -99.5% | -88.2% | 99.5% | -14.61 | -16.02 | -12.15 | -77.9% | 10,512 | 19.7% | 0.46 | +61.2% |
| `alpha_1596_xauusd_1h_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 1h | long_short | -34.0% | -9.9% | 44.1% | -0.64 | -1.27 | 0.31 | +5.1% | 841 | 39.4% | 0.84 | +111.5% |
| `alpha_1597_ethusdt_4h_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | +157.5% | +20.9% | 23.0% | 0.89 | 1.07 | 0.48 | +13.7% | 159 | 47.2% | 1.58 | -67.2% |
| `alpha_1598_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +45.0% | +6.4% | 80.3% | 0.40 | -0.00 | 1.65 | +244.9% | 28 | 39.3% | 1.56 | +149.7% |
| `alpha_1599_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 4h | long_short | +317.2% | +33.1% | 43.7% | 0.80 | 0.85 | 0.67 | +36.1% | 155 | 38.7% | 1.50 | -67.2% |
| `alpha_1600_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +86.2% | +10.9% | 30.6% | 0.58 | 0.48 | 0.92 | +30.3% | 18 | 72.2% | 2.50 | +149.7% |
| `alpha_1601_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -53.2% | -17.3% | 65.7% | -0.18 | -0.14 | -0.25 | -26.8% | 631 | 34.1% | 0.96 | +12.1% |
| `alpha_1602_ethusdt_30m_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 30m | long_only | +29.0% | +8.8% | 42.3% | 0.41 | 0.38 | 0.48 | +10.6% | 524 | 33.6% | 1.10 | -34.9% |
| `alpha_1603_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo` | ETHUSDT | 4h | long_only | -68.0% | -20.4% | 73.1% | -0.43 | -0.35 | -0.61 | -36.2% | 133 | 57.9% | 0.77 | -67.2% |
| `alpha_1604_ethusdt_1h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 1h | long_short | -29.9% | -8.5% | 61.3% | 0.08 | -0.15 | 0.58 | +22.7% | 795 | 35.9% | 1.02 | +12.1% |
| `alpha_1605_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -75.4% | -20.9% | 79.8% | -0.56 | -0.38 | -0.90 | -51.6% | 62 | 33.9% | 0.51 | +149.7% |
| `alpha_1606_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1h | long_only | -40.2% | -12.1% | 53.8% | -0.37 | -0.02 | -1.22 | -33.7% | 918 | 40.4% | 0.93 | +12.1% |
| `alpha_1607_ethusdt_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -33.7% | -12.8% | 50.2% | -0.01 | -0.14 | 0.31 | +3.5% | 936 | 30.8% | 1.00 | -34.9% |
| `alpha_1608_ethusdt_15m_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 15m | long_short | -26.3% | -11.7% | 33.9% | -0.70 | -1.02 | 0.47 | +3.4% | 250 | 38.4% | 0.82 | -59.1% |
| `alpha_1609_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +19.9% | +3.7% | 35.5% | 0.27 | 0.23 | 0.34 | +9.3% | 195 | 40.5% | 1.12 | -67.2% |
| `alpha_1610_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 1d | long_short | -97.0% | -44.4% | 97.2% | -0.18 | 0.03 | -0.75 | -83.7% | 56 | 48.2% | 0.53 | +149.7% |
| `alpha_1611_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_lo` | ETHUSDT | 1h | long_only | -44.0% | -13.5% | 58.0% | -0.36 | -0.08 | -0.87 | -34.4% | 610 | 53.0% | 0.92 | +12.1% |
| `alpha_1612_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -83.8% | -30.5% | 86.2% | -0.82 | -0.61 | -1.27 | -56.9% | 681 | 40.2% | 0.79 | -67.2% |
| `alpha_1613_ethusdt_4h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +282.2% | +30.8% | 47.7% | 0.79 | 0.87 | 0.59 | +28.0% | 155 | 36.8% | 1.52 | -67.2% |
| `alpha_1614_ethusdt_1h_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -41.2% | -12.5% | 55.4% | -0.17 | 0.23 | -1.08 | -44.4% | 1,065 | 38.4% | 0.97 | +12.1% |
| `alpha_1615_ethusdt_1h_hurst_variance_regime_3_48_0_2_2_0_lo` | ETHUSDT | 1h | long_only | -89.8% | -43.5% | 89.8% | -2.16 | -1.61 | -3.26 | -68.1% | 1,276 | 38.4% | 0.64 | +12.1% |
| `alpha_1616_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | -59.5% | -14.0% | 80.6% | -0.05 | -0.35 | 0.87 | +62.8% | 206 | 55.3% | 0.97 | +149.7% |
| `alpha_1617_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +84.6% | +10.8% | 15.1% | 0.81 | 0.95 | 0.50 | +11.6% | 12 | 75.0% | 5.19 | +149.7% |
| `alpha_1618_ethusdt_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 30m | long_short | -27.8% | -10.3% | 60.5% | 0.12 | -0.25 | 1.08 | +49.8% | 1,291 | 30.9% | 1.02 | -34.9% |
| `alpha_1619_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 4h | long_short | +275.3% | +30.3% | 51.3% | 0.77 | 0.80 | 0.71 | +39.0% | 122 | 41.8% | 1.55 | -67.2% |
| `alpha_1620_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 4h | long_only | -72.5% | -22.8% | 79.5% | -0.45 | -0.32 | -0.77 | -43.1% | 120 | 58.3% | 0.76 | -67.2% |
| `alpha_1621_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 15m | long_only | -12.6% | -5.3% | 36.2% | -0.24 | -0.99 | 2.23 | +22.6% | 297 | 49.5% | 0.94 | -59.1% |
| `alpha_1622_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -58.4% | -13.6% | 69.8% | -0.48 | -0.37 | -0.71 | -33.5% | 38 | 44.7% | 0.54 | +149.7% |
| `alpha_1623_ethusdt_1h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 1h | long_short | -45.2% | -14.0% | 53.5% | -0.08 | -0.01 | -0.24 | -24.5% | 655 | 33.4% | 0.99 | +12.1% |
| `alpha_1624_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +95.4% | +14.4% | 21.1% | 0.74 | 0.50 | 1.25 | +47.1% | 150 | 46.0% | 1.47 | -67.2% |
| `alpha_1625_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 30m | long_short | -69.6% | -32.6% | 74.2% | -0.77 | -0.82 | -0.65 | -23.2% | 1,681 | 38.2% | 0.90 | -34.9% |
| `alpha_1626_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_lo` | ETHUSDT | 1h | long_only | -56.0% | -18.6% | 72.0% | -0.40 | 0.25 | -1.59 | -59.3% | 527 | 52.6% | 0.89 | +12.1% |
| `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -8.8% | -1.5% | 84.3% | 0.26 | -0.14 | 1.46 | +181.5% | 26 | 38.5% | 1.34 | +149.7% |
| `alpha_1628_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -52.8% | 100.0% | 0.27 | 0.42 | -0.93 | -90.3% | 51 | 52.9% | 0.41 | +149.7% |
| `alpha_1629_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -73.7% | -23.5% | 76.8% | -0.68 | -0.61 | -0.85 | -40.4% | 571 | 38.5% | 0.81 | -67.2% |
| `alpha_1630_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1h | long_short | -78.3% | -31.8% | 83.5% | -0.81 | -0.90 | -0.61 | -31.9% | 1,824 | 38.6% | 0.90 | +12.1% |
| `alpha_1631_ethusdt_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -46.7% | -18.9% | 60.8% | -0.08 | -0.26 | 0.40 | +7.2% | 1,142 | 30.6% | 0.99 | -34.9% |
| `alpha_1632_ethusdt_4h_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 4h | long_only | +168.8% | +21.9% | 35.7% | 0.76 | 0.76 | 0.75 | +32.1% | 102 | 35.3% | 1.62 | -67.2% |
| `alpha_1633_ethusdt_1h_hurst_variance_regime_3_72_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -98.0% | -62.2% | 98.0% | -3.17 | -2.91 | -3.75 | -77.3% | 1,883 | 38.2% | 0.60 | +12.1% |
| `alpha_1634_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -71.7% | -27.1% | 83.0% | -0.31 | -0.13 | -0.70 | -49.6% | 888 | 30.4% | 0.94 | +12.1% |
| `alpha_1635_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +38.9% | +5.6% | 19.9% | 0.39 | 0.39 | 0.39 | +9.3% | 12 | 75.0% | 2.17 | +149.7% |
| `alpha_1636_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 15m | long_short | -37.2% | -17.2% | 48.9% | -0.65 | -1.11 | 0.95 | +11.5% | 576 | 46.5% | 0.89 | -59.1% |
| `alpha_1637_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_ls` | NASDAQ | 4h | long_short | +4.1% | +6.2% | 12.3% | 0.40 | -0.10 | 1.15 | +5.6% | 15 | 53.3% | 1.35 | +12.1% |
| `alpha_1638_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.2% |
| `alpha_1639_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls` | NASDAQ | 1d | long_short | +14.9% | +23.0% | 6.1% | 1.39 | 0.54 | 2.49 | +12.3% | 10 | 80.0% | 3.65 | +12.2% |
| `alpha_1640_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -6.3% | -9.2% | 17.0% | -0.41 | 0.57 | -1.76 | -9.5% | 34 | 38.2% | 0.84 | +12.1% |
| `alpha_1641_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_lo` | NASDAQ | 1h | long_only | -11.7% | -17.0% | 16.7% | -1.69 | -1.79 | -1.75 | -5.4% | 109 | 41.3% | 0.66 | +11.9% |
| `alpha_1642_nasdaq_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 30m | long_short | -22.6% | -31.8% | 26.3% | -1.60 | -1.00 | -2.74 | -13.8% | 290 | 28.6% | 0.79 | +11.9% |
| `alpha_1643_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +11.2% | +17.1% | 2.4% | 2.36 | 2.52 | 1.94 | +2.3% | 16 | 68.8% | 3.78 | +12.1% |
| `alpha_1644_nasdaq_1h_asymmetric_semivariance_36_0_22_momentum_ls` | NASDAQ | 1h | long_short | -19.0% | -26.9% | 22.6% | -1.38 | -1.53 | -1.05 | -5.0% | 174 | 32.2% | 0.74 | +11.9% |
| `alpha_1645_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_lo` | NASDAQ | 15m | long_only | -33.6% | -45.7% | 35.3% | -6.93 | -7.54 | -5.90 | -11.4% | 411 | 26.3% | 0.40 | +12.1% |
| `alpha_1646_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 4h | long_only | -11.5% | -16.6% | 14.1% | -1.39 | -1.24 | -1.69 | -5.2% | 23 | 47.8% | 0.38 | +12.1% |
| `alpha_1647_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 1h | long_short | -4.5% | -6.6% | 16.4% | -0.23 | 0.27 | -1.32 | -6.0% | 147 | 37.4% | 0.95 | +11.9% |
| `alpha_1648_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 1d | long_short | -3.5% | -5.1% | 10.8% | -0.26 | 1.47 | -0.64 | -4.3% | 2 | 50.0% | 0.09 | +12.2% |
| `alpha_1649_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 4h | long_only | -8.7% | -12.7% | 10.6% | -1.62 | -1.50 | -1.87 | -3.3% | 71 | 36.6% | 0.63 | +12.1% |
| `alpha_1650_nasdaq_30m_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -26.5% | -36.8% | 32.3% | -2.24 | -2.71 | -1.29 | -5.8% | 260 | 28.9% | 0.70 | +11.9% |
| `alpha_1651_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_only | -19.3% | -27.4% | 25.7% | -2.87 | -3.25 | -1.96 | -4.2% | 174 | 31.0% | 0.61 | +11.9% |
| `alpha_1652_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +0.3% | +0.4% | 10.8% | 0.11 | 1.08 | -0.66 | -4.1% | 5 | 60.0% | 1.09 | +12.2% |
| `alpha_1653_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 4h | long_short | -20.1% | -28.4% | 29.9% | -1.38 | -0.66 | -2.49 | -14.9% | 42 | 30.9% | 0.59 | +12.1% |
| `alpha_1654_nasdaq_1h_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -27.0% | -37.4% | 30.9% | -3.17 | -3.40 | -2.72 | -8.5% | 189 | 33.9% | 0.58 | +11.9% |
| `alpha_1655_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.2% |
| `alpha_1656_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_lo` | NASDAQ | 1h | long_only | -28.6% | -39.4% | 29.7% | -5.72 | -5.68 | -5.81 | -10.2% | 241 | 28.2% | 0.39 | +11.9% |
| `alpha_1657_nasdaq_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 30m | long_short | -16.0% | -22.9% | 20.0% | -1.11 | -0.86 | -1.60 | -8.2% | 261 | 29.9% | 0.83 | +11.9% |
| `alpha_1658_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 4h | long_only | -12.4% | -17.9% | 19.1% | -1.09 | -0.39 | -2.07 | -10.0% | 20 | 60.0% | 0.47 | +12.1% |
| `alpha_1659_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 1d | long_short | +1.1% | +1.7% | 10.8% | 0.20 | 0.00 | 0.36 | +1.1% | 2 | 50.0% | 2.64 | +12.2% |
| `alpha_1660_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 15m | long_short | -8.6% | -12.5% | 9.4% | -3.31 | -2.29 | -7.03 | -4.1% | 53 | 24.5% | 0.35 | +12.1% |
| `alpha_1661_nasdaq_1h_liquidity_sweep_reversal_24_0_38_10_lo` | NASDAQ | 1h | long_only | -8.9% | -13.0% | 16.8% | -1.01 | -0.58 | -1.75 | -5.8% | 96 | 47.9% | 0.77 | +11.9% |
| `alpha_1662_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_ls` | NASDAQ | 4h | long_short | -4.9% | -7.2% | 15.0% | -0.29 | -0.59 | 0.05 | -0.4% | 12 | 41.7% | 0.78 | +12.1% |
| `alpha_1663_nasdaq_30m_comp_asymmetric_vwap_volum_filter_lo` | NASDAQ | 30m | long_only | -12.1% | -17.5% | 20.2% | -2.19 | -3.09 | -0.49 | -1.1% | 197 | 33.0% | 0.71 | +11.9% |
| `alpha_1664_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +6.9% | +10.5% | 5.1% | 1.35 | 2.99 | -3.29 | -4.2% | 28 | 46.4% | 1.71 | +12.1% |
| `alpha_1665_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 1h | long_short | -0.0% | -0.0% | 16.6% | 0.10 | 0.84 | -1.39 | -6.5% | 131 | 41.2% | 1.02 | +11.9% |
| `alpha_1666_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +2.6% | +4.0% | 10.8% | 0.35 | 0.22 | 0.55 | +1.9% | 4 | 75.0% | 10.44 | +12.2% |
| `alpha_1667_nasdaq_1h_asymmetric_semivariance_36_0_32_momentum_ls` | NASDAQ | 1h | long_short | -25.6% | -35.7% | 28.8% | -1.95 | -2.33 | -1.30 | -6.9% | 157 | 29.9% | 0.62 | +11.9% |
| `alpha_1668_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_only | -0.4% | -0.5% | 1.6% | -0.18 | -0.42 | 0.01 | -0.0% | 2 | 0.0% | 0.00 | +12.2% |
| `alpha_1669_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_ls` | NASDAQ | 4h | long_short | -31.0% | -42.5% | 31.6% | -4.35 | -5.41 | -1.88 | -4.7% | 165 | 32.1% | 0.43 | +12.1% |
| `alpha_1670_nasdaq_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 30m | long_short | -12.7% | -18.3% | 18.1% | -0.87 | -0.82 | -0.99 | -5.1% | 234 | 29.1% | 0.86 | +11.9% |
| `alpha_1671_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 15m | long_only | -4.8% | -7.0% | 6.5% | -2.10 | -1.55 | -5.47 | -2.0% | 39 | 28.2% | 0.48 | +12.1% |
| `alpha_1672_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_only | -19.3% | -27.4% | 24.2% | -2.69 | -2.11 | -4.09 | -9.1% | 156 | 32.7% | 0.62 | +11.9% |
| `alpha_1673_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 4h | long_short | -10.4% | -15.1% | 23.1% | -0.61 | -1.88 | 1.25 | +6.7% | 63 | 57.1% | 0.83 | +12.1% |
| `alpha_1674_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 4h | long_short | -11.1% | -16.0% | 22.5% | -0.71 | 0.38 | -2.19 | -13.1% | 36 | 36.1% | 0.72 | +12.1% |
| `alpha_1675_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_lo` | NASDAQ | 1h | long_only | -30.6% | -42.0% | 33.5% | -4.36 | -3.86 | -5.37 | -15.2% | 338 | 34.0% | 0.51 | +11.9% |
| `alpha_1676_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo` | NASDAQ | 1d | long_only | -1.5% | -2.3% | 4.4% | -0.43 | -0.90 | 0.43 | +0.5% | 2 | 50.0% | 0.08 | +12.2% |
| `alpha_1677_nasdaq_30m_comp_asymmetric_vwap_volum_dip_in_ls` | NASDAQ | 30m | long_short | -2.1% | -3.1% | 4.7% | -0.64 | -1.12 | 0.23 | +0.2% | 49 | 38.8% | 0.81 | +11.9% |
| `alpha_1678_nasdaq_1h_liquidity_sweep_reversal_24_0_38_16_lo` | NASDAQ | 1h | long_only | -3.5% | -5.2% | 14.2% | -0.29 | -0.47 | -0.01 | -0.4% | 86 | 51.2% | 0.93 | +11.9% |
| `alpha_1679_nasdaq_4h_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +8.3% | +12.6% | 5.6% | 1.09 | 1.27 | 0.82 | +2.1% | 56 | 55.4% | 1.38 | +12.1% |
| `alpha_1680_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.42 | 1.88 | +1.3% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1681_nasdaq_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 30m | long_short | -19.6% | -27.7% | 27.2% | -1.68 | -1.28 | -2.58 | -9.7% | 214 | 29.4% | 0.76 | +11.9% |
| `alpha_1682_nasdaq_1h_asymmetric_semivariance_36_0_42_momentum_ls` | NASDAQ | 1h | long_short | -19.1% | -27.1% | 22.3% | -1.47 | -1.10 | -2.13 | -10.7% | 129 | 34.1% | 0.66 | +11.9% |
| `alpha_1683_nasdaq_1d_hurst_variance_regime_8_72_0_2_2_0_lo` | NASDAQ | 1d | long_only | +2.6% | +4.0% | 10.8% | 0.35 | 0.31 | 0.47 | +1.6% | 2 | 100.0% | 999.00 | +12.2% |
| `alpha_1684_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 15m | long_short | -9.3% | -13.5% | 11.1% | -2.27 | -2.18 | -2.48 | -3.6% | 151 | 42.4% | 0.65 | +12.1% |
| `alpha_1685_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +4.2% | +6.3% | 8.1% | 0.70 | 2.69 | -4.18 | -7.2% | 24 | 50.0% | 1.31 | +12.1% |
| `alpha_1686_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 4h | long_short | -13.4% | -19.3% | 20.0% | -0.79 | -1.30 | 0.03 | -0.6% | 54 | 57.4% | 0.69 | +12.1% |
| `alpha_1687_nasdaq_1h_comp_asymmetric_donchian_b_filter_lo` | NASDAQ | 1h | long_only | -4.6% | -6.8% | 10.0% | -0.51 | 0.17 | -2.14 | -5.2% | 73 | 31.5% | 0.86 | +11.9% |
| `alpha_1688_nasdaq_4h_liquidity_sweep_reversal_24_0_38_6_lo` | NASDAQ | 4h | long_only | -10.4% | -15.1% | 12.8% | -1.44 | -1.53 | -1.23 | -2.9% | 25 | 44.0% | 0.50 | +12.1% |
| `alpha_1689_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 1h | long_short | -3.6% | -5.3% | 18.2% | -0.19 | 0.81 | -2.21 | -9.3% | 119 | 36.1% | 0.95 | +11.9% |
| `alpha_1690_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 4h | long_only | -11.5% | -16.6% | 11.6% | -2.61 | -2.21 | -3.73 | -4.5% | 55 | 36.4% | 0.40 | +12.1% |
| `alpha_1691_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_short | -32.6% | -44.4% | 35.1% | -3.58 | -4.35 | -2.00 | -7.0% | 304 | 31.6% | 0.62 | +11.9% |
| `alpha_1692_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo` | NASDAQ | 1d | long_only | -0.5% | -0.8% | 2.0% | -0.22 | -1.47 | 0.43 | +0.5% | 1 | 0.0% | 0.00 | +12.2% |
| `alpha_1693_nasdaq_30m_comp_hurst_vari_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -30.8% | -42.2% | 31.5% | -5.55 | -4.05 | -8.63 | -17.7% | 317 | 24.6% | 0.47 | +11.9% |
| `alpha_1694_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_lo` | NASDAQ | 1h | long_only | -14.9% | -21.4% | 19.3% | -2.36 | -3.14 | -1.57 | -4.5% | 84 | 42.9% | 0.51 | +11.9% |
| `alpha_1695_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 4h | long_short | -8.7% | -12.7% | 21.6% | -0.65 | -0.24 | -1.34 | -6.5% | 35 | 37.1% | 0.73 | +12.1% |
| `alpha_1696_nasdaq_1d_hurst_variance_regime_8_96_0_12_1_6_lo` | NASDAQ | 1d | long_only | +4.1% | +6.2% | 5.3% | 0.62 | 0.93 | 0.33 | +0.8% | 6 | 83.3% | 2.88 | +12.2% |
| `alpha_1697_nasdaq_30m_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 30m | long_short | -20.2% | -28.6% | 25.2% | -1.89 | -1.07 | -3.58 | -12.8% | 178 | 27.5% | 0.71 | +11.9% |
| `alpha_1698_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 1h | long_only | -18.0% | -25.6% | 22.1% | -2.61 | -2.86 | -2.22 | -5.9% | 254 | 35.8% | 0.63 | +11.9% |
| `alpha_1699_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -0.0% | -0.0% | 1.1% | -0.02 | -0.42 | 0.81 | +0.3% | 1 | 0.0% | 0.00 | +12.2% |
| `alpha_1700_nasdaq_4h_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -2.2% | -3.3% | 15.8% | -0.10 | -0.07 | -0.14 | -1.3% | 34 | 41.2% | 0.95 | +12.1% |
| `alpha_1701_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_lo` | NASDAQ | 1d | long_only | +0.5% | +0.8% | 1.6% | 0.31 | 0.00 | 0.56 | +0.5% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1702_nasdaq_4h_liquidity_sweep_reversal_24_0_38_10_lo` | NASDAQ | 4h | long_only | -8.9% | -13.0% | 11.6% | -1.11 | -1.11 | -1.11 | -3.2% | 22 | 45.5% | 0.44 | +12.1% |
| `alpha_1703_nasdaq_1h_asymmetric_semivariance_60_0_22_momentum_ls` | NASDAQ | 1h | long_short | -9.6% | -14.0% | 15.7% | -0.60 | -1.12 | 0.48 | +1.7% | 98 | 32.6% | 0.83 | +11.9% |
| `alpha_1704_nasdaq_30m_comp_kalman_eff_donchian_b_filter_lo` | NASDAQ | 30m | long_only | -12.2% | -17.7% | 20.2% | -1.46 | -0.94 | -2.81 | -6.7% | 145 | 30.3% | 0.73 | +11.9% |
| `alpha_1705_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +1.4% | +2.1% | 8.2% | 0.23 | -0.05 | 0.66 | +1.9% | 57 | 47.4% | 1.07 | +12.1% |
| `alpha_1706_nasdaq_30m_kalman_efficiency_trend_18_3_0_55_3_30_ls` | NASDAQ | 30m | long_short | -8.0% | -11.7% | 15.4% | -0.71 | -0.28 | -1.58 | -5.6% | 138 | 31.9% | 0.86 | +11.9% |
| `alpha_1707_nasdaq_1h_liquidity_sweep_reversal_40_0_28_10_lo` | NASDAQ | 1h | long_only | -14.9% | -21.4% | 19.1% | -2.16 | -2.47 | -1.94 | -5.9% | 75 | 42.7% | 0.54 | +11.9% |
| `alpha_1708_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | NASDAQ | 4h | long_only | -12.6% | -18.2% | 14.8% | -2.03 | -1.13 | -4.31 | -7.7% | 82 | 37.8% | 0.56 | +12.1% |
| `alpha_1709_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_short | -35.4% | -47.9% | 38.1% | -3.59 | -3.68 | -3.43 | -13.3% | 279 | 32.3% | 0.60 | +11.9% |
| `alpha_1710_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_lo` | NASDAQ | 1d | long_only | +9.2% | +14.0% | 4.1% | 1.50 | 1.06 | 2.23 | +5.5% | 5 | 80.0% | 5.13 | +12.2% |
| `alpha_1711_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 4h | long_short | -11.7% | -17.0% | 16.9% | -0.70 | -0.76 | -0.61 | -4.2% | 46 | 60.9% | 0.71 | +12.1% |
| `alpha_1712_nasdaq_1h_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -1.4% | -2.1% | 18.7% | -0.01 | 0.48 | -1.00 | -4.7% | 119 | 42.9% | 1.00 | +11.9% |
| `alpha_1713_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 4h | long_short | -13.7% | -19.8% | 23.0% | -1.27 | 0.07 | -3.60 | -13.7% | 28 | 39.3% | 0.58 | +12.1% |
| `alpha_1714_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.2% |
| `alpha_1715_nasdaq_1h_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 1h | long_only | -18.0% | -25.7% | 19.6% | -3.48 | -3.52 | -3.39 | -5.0% | 184 | 33.7% | 0.50 | +11.9% |
| `alpha_1716_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 1h | long_short | -10.1% | -14.6% | 22.0% | -0.71 | -0.39 | -1.34 | -6.3% | 114 | 35.1% | 0.83 | +11.9% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | 2.59 | +11.4% | 25.0% | 93 | 0.00 | `2026-12-08` |
| **#2** | `alpha_1621_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 15m | 2.23 | +22.6% | 36.2% | 297 | 0.00 | `2026-12-08` |
| **#3** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#4** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#5** | `alpha_438_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1d | 1.73 | +5.6% | 14.2% | 45 | 0.00 | `2026-12-02` |
| **#6** | `alpha_766_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 4h | 1.58 | +5.8% | 19.3% | 248 | 0.00 | `2026-12-04` |
| **#7** | `alpha_929_ethusdt_1d_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.48 | +160.9% | 34.9% | 54 | 0.00 | `2026-12-05` |
| **#8** | `alpha_678_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | XAUUSD | 4h | 1.47 | +45.8% | 20.2% | 166 | 0.00 | `2026-12-04` |
| **#9** | `alpha_1271_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.37 | +150.3% | 42.5% | 76 | 0.00 | `2026-12-07` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_1499_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1519_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1639_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1710_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1643_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1680_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1598_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1637_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1579_xauusd_1d_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1618_ethusdt_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1600_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1616_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1699_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1619_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1604_ethusdt_1h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1701_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1666_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1617_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1683_nasdaq_1d_hurst_variance_regime_8_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1692_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1676_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1631_ethusdt_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1635_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1659_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1696_nasdaq_1d_hurst_variance_regime_8_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1607_ethusdt_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1578_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1662_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1686_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1590_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1668_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1638_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1655_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1714_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `LIQUIDATED, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1678_nasdaq_1h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1583_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1700_nasdaq_4h_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1623_ethusdt_1h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1601_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1663_nasdaq_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1711_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1630_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1603_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1648_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1625_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1652_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1634_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1622_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1610_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1620_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1629_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1611_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1605_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1628_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1670_nasdaq_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1712_nasdaq_1h_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1644_nasdaq_1h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1614_ethusdt_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1702_nasdaq_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1587_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1606_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1688_nasdaq_4h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1612_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1650_nasdaq_30m_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1667_nasdaq_1h_asymmetric_semivariance_36_0_32_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1647_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1695_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1716_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1665_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1694_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1706_nasdaq_30m_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1626_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1591_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1657_nasdaq_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1646_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1661_nasdaq_1h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1641_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1640_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1649_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1669_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1707_nasdaq_1h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1651_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1691_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1658_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1682_nasdaq_1h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1687_nasdaq_1h_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1674_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1689_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1698_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1684_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1653_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1681_nasdaq_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1654_nasdaq_1h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1642_nasdaq_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1704_nasdaq_30m_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1615_ethusdt_1h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1664_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1588_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1715_nasdaq_1h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1709_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1697_nasdaq_30m_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1713_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1690_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1633_ethusdt_1h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1672_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1685_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1708_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1675_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1671_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1656_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1645_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1660_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1592_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1693_nasdaq_30m_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1595_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
