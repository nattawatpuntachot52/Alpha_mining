# Alpha_mining — Alpha Mining Daily Summary (2026-12-08)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `468` (`ETHUSDT`: 175, `NASDAQ`: 240, `XAUUSD`: 53) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-08 — 468 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +1.4% | +0.2% | 23.9% | 0.08 | 0.12 | 0.02 | -1.4% | 53 | 43.4% | 1.06 | +102.1% |
| `alpha_1410_xauusd_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | XAUUSD | 4h | long_short | +45.4% | +7.8% | 20.2% | 0.55 | 0.32 | 0.93 | +29.9% | 230 | 40.9% | 1.32 | +109.7% |
| `alpha_1411_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +26.4% | +4.0% | 20.2% | 0.42 | 0.49 | 0.39 | +8.7% | 56 | 46.4% | 1.46 | +102.1% |
| `alpha_1412_xauusd_4h_asymmetric_semivariance_24_0_22_momentum_ls` | XAUUSD | 4h | long_short | -23.2% | -5.1% | 41.5% | -0.20 | -0.70 | 0.55 | +16.4% | 441 | 38.5% | 0.93 | +109.7% |
| `alpha_1413_xauusd_1h_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 1h | long_only | -5.7% | -1.4% | 25.2% | -0.08 | -0.46 | 0.63 | +8.9% | 476 | 33.4% | 0.96 | +107.8% |
| `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 30m | long_only | -94.7% | -62.3% | 94.7% | -9.12 | -12.19 | -4.96 | -46.0% | 5,101 | 22.5% | 0.48 | +83.9% |
| `alpha_1415_xauusd_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | XAUUSD | 1d | long_only | -1.7% | -0.3% | 12.7% | -0.00 | -0.28 | 0.39 | +6.1% | 82 | 47.6% | 0.99 | +102.1% |
| `alpha_1416_xauusd_4h_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 4h | long_short | -12.9% | -2.7% | 37.0% | -0.13 | -0.92 | 0.89 | +25.7% | 494 | 41.1% | 0.95 | +109.7% |
| `alpha_1417_xauusd_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 30m | long_short | -31.8% | -11.9% | 37.6% | -0.58 | -0.98 | 0.17 | +1.3% | 852 | 33.5% | 0.88 | +83.9% |
| `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 15m | long_only | -44.2% | -21.1% | 44.9% | -4.19 | -5.07 | -1.52 | -4.6% | 1,182 | 26.6% | 0.51 | +60.9% |
| `alpha_1419_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_ls` | XAUUSD | 1d | long_short | +18.0% | +2.8% | 31.5% | 0.25 | 0.27 | 0.25 | +5.7% | 69 | 37.7% | 1.25 | +102.1% |
| `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1h | long_only | -23.8% | -6.6% | 33.8% | -0.67 | 0.13 | -1.49 | -24.9% | 501 | 65.1% | 0.80 | +107.8% |
| `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 5m | long_only | -71.6% | -57.4% | 71.7% | -7.70 | -7.66 | -7.77 | -31.8% | 3,249 | 17.7% | 0.53 | +8.8% |
| `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo` | XAUUSD | 4h | long_only | -0.4% | -0.1% | 18.2% | 0.04 | 0.40 | -0.49 | -9.3% | 220 | 53.2% | 1.01 | +109.7% |
| `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 15m | long_short | -100.0% | -97.2% | 100.0% | -19.30 | -21.32 | -15.37 | -89.1% | 17,299 | 19.6% | 0.42 | +60.9% |
| `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 30m | long_short | -68.2% | -31.6% | 71.4% | -2.63 | -4.04 | -0.74 | -13.0% | 2,059 | 31.4% | 0.74 | +83.9% |
| `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 1h | long_only | -41.0% | -12.4% | 41.0% | -1.79 | -2.16 | -0.86 | -7.0% | 816 | 35.4% | 0.62 | +107.8% |
| `alpha_1426_xauusd_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | XAUUSD | 1d | long_short | +52.3% | +7.3% | 23.7% | 0.50 | 0.14 | 1.02 | +46.1% | 43 | 44.2% | 1.78 | +102.1% |
| `alpha_1427_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 4h | long_only | +29.3% | +5.3% | 18.4% | 0.54 | 0.60 | 0.49 | +9.6% | 277 | 46.2% | 1.24 | +109.7% |
| `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | -3.1% | -0.6% | 43.3% | 0.13 | 0.28 | -0.31 | -15.9% | 243 | 36.2% | 1.06 | -65.2% |
| `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 1d | long_short | +170.6% | +18.1% | 83.2% | 0.58 | 0.18 | 1.58 | +265.8% | 35 | 51.4% | 1.86 | +157.7% |
| `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +83.8% | +13.0% | 51.2% | 0.50 | 0.76 | -0.15 | -20.3% | 128 | 37.5% | 1.32 | -65.2% |
| `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +64.5% | +8.7% | 26.4% | 0.57 | 0.50 | 0.82 | +20.9% | 13 | 61.5% | 2.76 | +157.7% |
| `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | +11.5% | +2.8% | 33.9% | 0.23 | 0.73 | -0.88 | -27.2% | 463 | 41.9% | 1.07 | +14.1% |
| `alpha_1433_ethusdt_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +38.2% | +11.3% | 45.9% | 0.46 | 0.22 | 1.07 | +46.7% | 1,229 | 30.0% | 1.08 | -35.6% |
| `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 4h | long_short | +185.3% | +23.4% | 50.2% | 0.65 | 0.67 | 0.61 | +31.8% | 325 | 36.3% | 1.27 | -65.2% |
| `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 15m | long_short | -100.0% | -98.5% | 100.0% | -9.83 | -10.21 | -8.94 | -93.1% | 9,835 | 21.4% | 0.59 | -58.9% |
| `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -86.6% | -28.5% | 91.1% | -0.62 | -0.57 | -0.73 | -52.5% | 94 | 45.7% | 0.60 | +157.7% |
| `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 5m | long_only | -92.3% | -82.3% | 93.1% | -5.49 | -4.86 | -7.43 | -58.1% | 2,763 | 59.8% | 0.64 | -43.1% |
| `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo` | ETHUSDT | 1h | long_only | -41.4% | -12.5% | 54.4% | -0.36 | -0.18 | -0.79 | -26.1% | 856 | 53.0% | 0.93 | +14.1% |
| `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 5m | long_short | -75.2% | -61.1% | 76.0% | -3.81 | -4.11 | -3.16 | -30.3% | 1,397 | 29.8% | 0.64 | -43.1% |
| `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -20.0% | -7.1% | 43.7% | -0.16 | -0.09 | -0.33 | -10.3% | 724 | 39.8% | 0.97 | -35.6% |
| `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +4.8% | +0.9% | 38.1% | 0.16 | 0.38 | -0.43 | -16.6% | 176 | 40.9% | 1.07 | -65.2% |
| `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | -29.9% | -5.8% | 83.4% | 0.17 | -0.17 | 1.09 | +109.1% | 28 | 35.7% | 1.10 | +157.7% |
| `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 1h | long_short | -92.4% | -47.5% | 94.2% | -0.88 | -1.02 | -0.55 | -43.7% | 1,423 | 31.7% | 0.86 | +14.1% |
| `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo` | ETHUSDT | 4h | long_only | -51.0% | -13.3% | 65.6% | -0.18 | -0.23 | -0.07 | -14.7% | 178 | 61.2% | 0.91 | -65.2% |
| `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -93.5% | -49.5% | 93.7% | -2.01 | -1.71 | -2.67 | -67.5% | 2,181 | 40.8% | 0.74 | +14.1% |
| `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +39.5% | +5.7% | 67.2% | 0.36 | 0.38 | 0.33 | +7.6% | 54 | 42.6% | 1.34 | +157.7% |
| `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -84.6% | -37.4% | 89.6% | -0.63 | -0.45 | -1.03 | -58.0% | 895 | 30.5% | 0.88 | +14.1% |
| `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_only | -22.9% | -6.3% | 37.5% | -0.37 | -0.25 | -0.64 | -12.3% | 199 | 61.8% | 0.84 | +14.1% |
| `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -56.2% | -15.2% | 65.0% | -0.53 | -0.48 | -0.68 | -25.1% | 509 | 41.5% | 0.84 | -65.2% |
| `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 1d | long_short | +129.4% | +14.9% | 56.2% | 0.53 | 0.22 | 1.21 | +151.6% | 29 | 55.2% | 1.86 | +157.7% |
| `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -66.9% | -30.8% | 69.7% | -0.75 | -0.81 | -0.61 | -22.9% | 1,502 | 38.0% | 0.91 | -35.6% |
| `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -22.9% | -8.3% | 50.4% | 0.08 | 0.04 | 0.20 | -1.6% | 975 | 30.6% | 1.02 | -35.6% |
| `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo` | ETHUSDT | 4h | long_only | -40.6% | -9.9% | 65.1% | -0.03 | -0.03 | -0.02 | -13.1% | 165 | 59.4% | 0.99 | -65.2% |
| `alpha_1454_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +79.6% | +10.3% | 35.5% | 0.50 | 0.57 | 0.29 | +7.3% | 44 | 50.0% | 1.65 | +157.7% |
| `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 4h | long_short | +207.7% | +25.2% | 50.4% | 0.68 | 0.58 | 0.91 | +68.5% | 289 | 35.3% | 1.31 | -65.2% |
| `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -83.8% | -26.2% | 87.9% | -0.71 | -0.56 | -1.04 | -55.3% | 64 | 42.2% | 0.49 | +157.7% |
| `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo` | ETHUSDT | 1h | long_only | -64.7% | -23.0% | 73.4% | -0.63 | -0.42 | -1.07 | -40.7% | 747 | 53.3% | 0.87 | +14.1% |
| `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | +35.2% | +6.2% | 44.8% | 0.36 | 0.42 | 0.21 | -0.5% | 486 | 38.5% | 1.11 | -65.2% |
| `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -27.4% | -5.2% | 77.3% | 0.16 | -0.07 | 0.79 | +61.9% | 24 | 41.7% | 1.10 | +157.7% |
| `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +0.7% | +0.1% | 28.7% | 0.10 | 0.19 | -0.17 | -5.7% | 112 | 43.8% | 1.06 | -65.2% |
| `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 1h | long_short | -78.1% | -31.7% | 88.2% | -0.46 | -0.79 | 0.30 | +2.3% | 1,221 | 32.8% | 0.92 | +14.1% |
| `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo` | ETHUSDT | 1h | long_only | -90.8% | -45.0% | 91.3% | -1.94 | -1.59 | -2.65 | -65.6% | 1,689 | 39.7% | 0.71 | +14.1% |
| `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 30m | long_short | -73.8% | -35.9% | 74.7% | -0.73 | -0.46 | -1.43 | -47.8% | 2,187 | 35.5% | 0.92 | -35.6% |
| `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +2.2% | +0.4% | 63.3% | 0.27 | 0.25 | 0.33 | +5.9% | 232 | 32.3% | 1.14 | -65.2% |
| `alpha_1465_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | -1.1% | -0.3% | 10.0% | -0.01 | -0.36 | 0.91 | +6.6% | 51 | 54.9% | 0.99 | +14.1% |
| `alpha_1466_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +19.1% | +3.0% | 42.3% | 0.24 | 0.27 | 0.17 | +1.8% | 34 | 47.1% | 1.27 | +157.7% |
| `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -38.2% | -14.8% | 59.7% | -0.09 | -0.06 | -0.16 | -15.2% | 778 | 31.1% | 0.99 | -35.6% |
| `alpha_1468_ethusdt_4h_hurst_variance_regime_3_96_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -18.1% | -3.9% | 41.6% | -0.09 | -0.25 | 0.33 | +6.8% | 299 | 42.1% | 0.96 | -65.2% |
| `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l` | ETHUSDT | 1d | long_short | -56.5% | -13.0% | 81.5% | -0.03 | -0.27 | 0.49 | +24.0% | 20 | 40.0% | 0.72 | +157.7% |
| `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo` | ETHUSDT | 1h | long_only | -57.5% | -19.3% | 76.7% | -0.34 | 0.18 | -1.45 | -56.9% | 653 | 52.5% | 0.91 | +14.1% |
| `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -48.3% | -15.2% | 57.8% | -0.26 | 0.03 | -0.90 | -39.4% | 905 | 39.2% | 0.95 | +14.1% |
| `alpha_1472_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +137.5% | +15.5% | 41.5% | 0.60 | 0.58 | 0.71 | +30.7% | 34 | 55.9% | 1.98 | +157.7% |
| `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo` | ETHUSDT | 4h | long_only | -57.7% | -15.8% | 65.0% | -0.41 | -0.38 | -0.49 | -25.0% | 161 | 52.8% | 0.79 | -65.2% |
| `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -75.0% | -29.3% | 84.4% | -0.44 | -0.28 | -0.78 | -49.6% | 755 | 32.6% | 0.91 | +14.1% |
| `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 4h | long_short | +128.6% | +18.0% | 60.6% | 0.57 | 0.36 | 1.10 | +90.6% | 236 | 36.4% | 1.27 | -65.2% |
| `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -81.9% | -24.8% | 87.2% | -0.80 | -0.61 | -1.25 | -52.8% | 48 | 43.8% | 0.43 | +157.7% |
| `alpha_1477_ethusdt_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 30m | long_short | +35.8% | +10.7% | 40.1% | 0.46 | 0.12 | 1.33 | +66.8% | 1,292 | 31.0% | 1.08 | -35.6% |
| `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +5.4% | +1.0% | 30.5% | 0.15 | 0.18 | 0.08 | -0.5% | 109 | 41.3% | 1.09 | -65.2% |
| `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1h | long_short | -76.4% | -30.3% | 87.9% | -0.47 | -0.76 | 0.20 | -3.4% | 1,042 | 32.8% | 0.92 | +14.1% |
| `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 30m | long_only | -50.6% | -20.9% | 55.4% | -0.63 | -0.37 | -1.23 | -30.9% | 1,049 | 36.8% | 0.90 | -35.6% |
| `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -18.2% | -3.9% | 30.3% | -0.19 | -0.26 | -0.04 | -3.0% | 195 | 36.4% | 0.90 | -65.2% |
| `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -63.4% | -15.5% | 86.0% | -0.08 | -0.33 | 0.52 | +27.8% | 22 | 31.8% | 0.77 | +157.7% |
| `alpha_1483_ethusdt_1h_vwap_volume_dislocation_20_2_3_1_7_absorpt` | ETHUSDT | 1h | long_only | +2.6% | +0.7% | 10.2% | 0.13 | -0.15 | 0.92 | +7.0% | 50 | 64.0% | 1.11 | +14.1% |
| `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls` | ETHUSDT | 4h | long_short | -80.5% | -27.9% | 86.8% | -0.24 | -0.16 | -0.44 | -47.0% | 352 | 62.8% | 0.94 | -65.2% |
| `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +78.9% | +10.2% | 44.8% | 0.44 | 0.68 | -0.25 | -22.0% | 29 | 48.3% | 1.72 | +157.7% |
| `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 1h | long_short | -99.9% | -80.8% | 99.9% | -3.35 | -3.44 | -3.15 | -86.7% | 4,691 | 39.7% | 0.71 | +14.1% |
| `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -55.9% | 100.0% | 0.10 | 0.26 | -0.83 | -91.9% | 66 | 50.0% | 0.51 | +157.7% |
| `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo` | ETHUSDT | 1h | long_only | -31.5% | -9.1% | 45.0% | -0.26 | -0.23 | -0.32 | -14.4% | 702 | 52.6% | 0.94 | +14.1% |
| `alpha_1489_ethusdt_4h_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | +208.4% | +25.3% | 30.3% | 0.76 | 0.68 | 0.94 | +58.3% | 338 | 44.7% | 1.31 | -65.2% |
| `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +81.4% | +10.5% | 16.7% | 0.66 | 0.54 | 0.98 | +29.3% | 19 | 63.2% | 2.67 | +157.7% |
| `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -39.3% | -15.3% | 54.1% | -0.04 | -0.25 | 0.49 | +11.6% | 1,090 | 30.0% | 1.00 | -35.6% |
| `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -82.1% | -25.0% | 86.5% | -0.57 | -0.42 | -0.86 | -56.1% | 79 | 38.0% | 0.56 | +157.7% |
| `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 4h | long_short | +156.2% | +20.7% | 55.4% | 0.62 | 0.70 | 0.41 | +13.1% | 192 | 37.5% | 1.33 | -65.2% |
| `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | -32.1% | -9.2% | 44.6% | -0.18 | 0.23 | -1.14 | -36.7% | 708 | 34.9% | 0.96 | +14.1% |
| `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +114.4% | +16.5% | 50.4% | 0.55 | 0.52 | 0.63 | +32.8% | 180 | 36.1% | 1.32 | -65.2% |
| `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 30m | long_only | -18.2% | -6.5% | 39.0% | -0.14 | -0.13 | -0.19 | -6.2% | 834 | 39.0% | 0.98 | -35.6% |
| `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l` | ETHUSDT | 1h | long_short | -60.8% | -20.9% | 74.2% | -0.17 | -0.23 | -0.04 | -18.7% | 973 | 34.0% | 0.97 | +14.1% |
| `alpha_1498_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +11.4% | +2.2% | 41.4% | 0.21 | 0.00 | 0.69 | +25.6% | 226 | 40.7% | 1.10 | -65.2% |
| `alpha_1499_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_ls` | NASDAQ | 1d | long_short | +9.4% | +14.3% | 5.9% | 1.28 | -0.88 | 4.47 | +13.7% | 5 | 40.0% | 3.49 | +9.5% |
| `alpha_1500_nasdaq_4h_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 4h | long_short | +10.2% | +15.4% | 6.2% | 1.18 | 1.61 | 0.58 | +1.7% | 42 | 47.6% | 1.49 | +9.4% |
| `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.63 | 2.13 | +1.5% | 1 | 100.0% | 999.00 | +9.5% |
| `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls` | NASDAQ | 4h | long_short | -0.2% | -0.3% | 18.9% | 0.10 | 0.13 | 0.06 | -0.5% | 39 | 38.5% | 1.02 | +9.4% |
| `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 1h | long_only | -7.2% | -10.6% | 15.0% | -0.76 | 0.05 | -2.12 | -7.2% | 115 | 49.6% | 0.84 | +9.2% |
| `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls` | NASDAQ | 1d | long_short | -3.1% | -4.5% | 13.5% | -0.19 | -1.29 | 0.53 | +2.2% | 3 | 33.3% | 0.72 | +9.5% |
| `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -10.7% | -15.4% | 17.6% | -1.80 | -2.34 | -0.13 | -0.2% | 161 | 32.3% | 0.70 | +9.2% |
| `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls` | NASDAQ | 1h | long_short | -22.2% | -31.1% | 26.8% | -1.70 | -2.24 | -0.67 | -3.7% | 247 | 30.0% | 0.76 | +9.2% |
| `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +0.5% | +0.8% | 5.0% | 0.16 | 0.96 | -1.92 | -2.3% | 26 | 34.6% | 1.07 | +9.4% |
| `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 30m | long_short | -22.6% | -31.6% | 27.9% | -1.67 | -1.75 | -1.50 | -7.5% | 298 | 28.9% | 0.77 | +9.2% |
| `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo` | NASDAQ | 4h | long_only | -18.3% | -25.9% | 20.5% | -3.01 | -2.91 | -3.22 | -6.3% | 93 | 34.4% | 0.42 | +9.4% |
| `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls` | NASDAQ | 1d | long_short | +5.3% | +8.0% | 7.2% | 0.59 | -1.68 | 1.29 | +6.6% | 2 | 50.0% | 10.80 | +9.5% |
| `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 4h | long_only | -8.0% | -11.6% | 12.6% | -0.78 | -0.83 | -0.71 | -2.7% | 31 | 41.9% | 0.64 | +9.4% |
| `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 1h | long_short | -24.8% | -34.5% | 28.0% | -2.84 | -2.53 | -3.47 | -11.3% | 164 | 33.5% | 0.58 | +9.2% |
| `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo` | NASDAQ | 1h | long_only | -38.1% | -50.9% | 39.1% | -5.78 | -4.26 | -8.78 | -22.8% | 380 | 34.0% | 0.46 | +9.2% |
| `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 4h | long_short | -9.8% | -14.3% | 21.9% | -0.65 | 0.39 | -2.24 | -12.0% | 40 | 35.0% | 0.75 | +9.4% |
| `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 1h | long_only | +3.1% | +4.6% | 3.1% | 0.97 | 1.83 | -0.53 | -0.6% | 27 | 55.6% | 1.57 | +9.2% |
| `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo` | NASDAQ | 1d | long_only | -8.4% | -12.2% | 14.3% | -0.72 | -0.40 | -1.17 | -6.7% | 5 | 0.0% | 0.00 | +9.5% |
| `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -28.6% | -39.4% | 32.6% | -3.16 | -4.10 | -1.07 | -3.6% | 334 | 30.2% | 0.64 | +9.2% |
| `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 1h | long_short | -10.3% | -14.9% | 23.0% | -0.68 | -0.50 | -1.07 | -5.0% | 152 | 34.2% | 0.86 | +9.2% |
| `alpha_1519_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +0.8% | +1.2% | 1.8% | 0.33 | -1.00 | 4.25 | +2.6% | 3 | 33.3% | 1.59 | +9.5% |
| `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 4h | long_only | -9.1% | -13.2% | 17.4% | -0.62 | 0.25 | -1.88 | -10.2% | 27 | 51.9% | 0.72 | +9.4% |
| `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls` | NASDAQ | 1d | long_short | +0.9% | +1.3% | 8.8% | 0.16 | 0.00 | 0.30 | +0.9% | 2 | 100.0% | 999.00 | +9.5% |
| `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 30m | long_short | -20.7% | -29.1% | 25.7% | -1.57 | -1.75 | -1.26 | -6.3% | 268 | 28.0% | 0.77 | +9.2% |
| `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 1h | long_only | -6.8% | -9.9% | 14.5% | -0.55 | -0.23 | -1.02 | -5.0% | 102 | 50.0% | 0.88 | +9.2% |
| `alpha_1524_nasdaq_4h_asymmetric_semivariance_36_0_32_momentum_ls` | NASDAQ | 4h | long_short | +3.4% | +5.1% | 14.7% | 0.34 | 0.44 | 0.21 | +0.4% | 31 | 45.2% | 1.17 | +9.4% |
| `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 4h | long_only | +6.4% | +9.6% | 4.2% | 1.39 | 2.00 | -0.40 | -0.5% | 19 | 42.1% | 1.92 | +9.4% |
| `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo` | NASDAQ | 1h | long_only | -34.7% | -46.8% | 35.7% | -5.70 | -4.92 | -7.32 | -17.4% | 297 | 29.3% | 0.40 | +9.2% |
| `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 4h | long_short | -0.6% | -0.9% | 10.3% | 0.03 | 0.51 | -0.91 | -3.7% | 79 | 44.3% | 1.00 | +9.4% |
| `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo` | NASDAQ | 1d | long_only | -7.7% | -11.3% | 12.0% | -1.30 | -1.27 | -1.35 | -2.7% | 2 | 0.0% | 0.00 | +9.5% |
| `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -44.0% | -57.7% | 47.6% | -4.60 | -5.79 | -1.83 | -6.7% | 516 | 28.5% | 0.60 | +9.2% |
| `alpha_1530_nasdaq_1h_asymmetric_semivariance_24_0_32_momentum_ls` | NASDAQ | 1h | long_short | -21.1% | -29.7% | 27.6% | -1.61 | -3.00 | 1.35 | +5.6% | 220 | 29.6% | 0.76 | +9.2% |
| `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.6% | +1.0% | 10.8% | 0.14 | -0.05 | 0.34 | +1.0% | 5 | 60.0% | 1.32 | +9.5% |
| `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | NASDAQ | 1h | long_only | -1.2% | -1.8% | 3.0% | -1.15 | 0.85 | -2.68 | -1.5% | 5 | 40.0% | 0.27 | +9.2% |
| `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 4h | long_short | -12.7% | -18.3% | 22.7% | -1.02 | 0.24 | -3.03 | -13.8% | 35 | 37.1% | 0.63 | +9.4% |
| `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -23.0% | -32.2% | 25.5% | -2.75 | -3.43 | -1.43 | -4.6% | 187 | 35.3% | 0.63 | +9.2% |
| `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo` | NASDAQ | 4h | long_only | -9.6% | -13.9% | 12.1% | -2.00 | -2.20 | -1.61 | -2.6% | 68 | 35.3% | 0.56 | +9.4% |
| `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | long_only | -2.8% | -4.1% | 4.5% | -0.81 | -1.63 | 2.13 | +1.5% | 2 | 50.0% | 0.26 | +9.5% |
| `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | long_short | -13.3% | -19.1% | 25.0% | -1.18 | -3.62 | 2.46 | +10.8% | 93 | 39.8% | 0.75 | +9.4% |
| `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 30m | long_short | -16.1% | -22.9% | 21.7% | -1.27 | -1.52 | -0.77 | -3.6% | 235 | 28.5% | 0.81 | +9.2% |
| `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 1d | long_short | -10.0% | -14.5% | 14.5% | -0.66 | -0.91 | -0.53 | -4.4% | 4 | 50.0% | 0.04 | +9.5% |
| `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo` | NASDAQ | 1h | long_only | -12.7% | -18.3% | 18.0% | -1.75 | -1.50 | -2.24 | -6.9% | 120 | 41.7% | 0.66 | +9.2% |
| `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -24.2% | -33.8% | 31.3% | -3.44 | -3.55 | -3.21 | -6.3% | 255 | 29.4% | 0.61 | +9.2% |
| `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls` | NASDAQ | 4h | long_short | +2.7% | +4.0% | 16.5% | 0.29 | 0.79 | -0.33 | -2.8% | 25 | 52.0% | 1.16 | +9.4% |
| `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 1h | long_short | -7.9% | -11.6% | 23.1% | -0.50 | -0.15 | -1.23 | -5.8% | 132 | 37.1% | 0.88 | +9.2% |
| `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo` | NASDAQ | 1d | long_only | +7.4% | +11.1% | 10.8% | 0.76 | 1.44 | -0.04 | -0.6% | 7 | 71.4% | 3.95 | +9.5% |
| `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +7.2% | +10.9% | 3.5% | 1.38 | 1.88 | 0.23 | +0.3% | 24 | 54.2% | 1.75 | +9.4% |
| `alpha_1546_nasdaq_1h_asymmetric_semivariance_24_0_42_momentum_ls` | NASDAQ | 1h | long_short | -21.3% | -30.0% | 27.6% | -1.74 | -2.94 | 0.22 | +0.5% | 192 | 30.7% | 0.72 | +9.2% |
| `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 4h | long_only | +6.6% | +10.0% | 6.7% | 1.10 | 2.20 | -1.75 | -3.0% | 28 | 50.0% | 1.54 | +9.4% |
| `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | long_only | -0.0% | -0.0% | 1.1% | -0.02 | -0.63 | 1.28 | +0.5% | 1 | 0.0% | 0.00 | +9.5% |
| `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls` | NASDAQ | 1h | long_short | -63.7% | -77.7% | 64.1% | -8.96 | -7.64 | -11.90 | -37.4% | 815 | 32.0% | 0.43 | +9.2% |
| `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo` | NASDAQ | 1d | long_only | -8.7% | -12.7% | 12.9% | -1.48 | -1.27 | -1.93 | -3.8% | 2 | 0.0% | 0.00 | +9.5% |
| `alpha_1551_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_ls` | NASDAQ | 4h | long_short | -16.5% | -23.4% | 26.5% | -1.23 | -2.90 | 1.05 | +5.0% | 72 | 44.4% | 0.70 | +9.4% |
| `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 1h | long_only | -13.7% | -19.6% | 19.1% | -1.98 | -1.36 | -3.44 | -7.3% | 131 | 32.8% | 0.67 | +9.2% |
| `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo` | NASDAQ | 30m | long_only | -1.5% | -2.2% | 10.0% | -0.08 | 0.65 | -1.76 | -5.3% | 150 | 33.3% | 0.98 | +9.2% |
| `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 1d | long_short | -10.2% | -14.8% | 15.3% | -0.76 | -0.60 | -1.07 | -7.1% | 4 | 50.0% | 0.34 | +9.5% |
| `alpha_1555_nasdaq_4h_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 4h | long_short | -31.4% | -42.8% | 35.2% | -3.98 | -6.15 | 0.43 | +1.1% | 204 | 35.8% | 0.51 | +9.4% |
| `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 1h | long_only | -8.0% | -11.7% | 15.6% | -0.88 | 0.10 | -2.55 | -8.2% | 107 | 46.7% | 0.81 | +9.2% |
| `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -43.8% | -57.5% | 47.7% | -4.90 | -6.64 | -2.17 | -9.2% | 523 | 31.7% | 0.61 | +9.2% |
| `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | NASDAQ | 1h | long_only | -2.9% | -4.2% | 3.8% | -2.21 | -0.64 | -4.00 | -2.6% | 5 | 20.0% | 0.12 | +9.2% |
| `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 4h | long_short | -16.9% | -24.0% | 28.9% | -1.02 | -0.62 | -1.68 | -11.2% | 46 | 32.6% | 0.67 | +9.4% |
| `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo` | NASDAQ | 1d | long_only | +0.1% | +0.1% | 10.8% | 0.08 | 0.22 | -0.04 | -0.6% | 4 | 50.0% | 1.04 | +9.5% |
| `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls` | NASDAQ | 4h | long_short | -6.8% | -9.9% | 14.8% | -0.39 | -0.41 | -0.40 | -3.0% | 24 | 41.7% | 0.71 | +9.4% |
| `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.63 | 2.13 | +1.5% | 1 | 100.0% | 999.00 | +9.5% |
| `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 1h | long_short | -13.5% | -19.4% | 23.2% | -1.04 | -0.34 | -2.60 | -10.1% | 117 | 35.9% | 0.76 | +9.2% |
| `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -35.7% | -48.1% | 39.0% | -2.93 | -3.12 | -2.55 | -11.9% | 364 | 28.0% | 0.67 | +9.2% |
| `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo` | NASDAQ | 4h | long_only | -10.0% | -14.5% | 12.4% | -1.35 | -1.45 | -1.14 | -2.8% | 29 | 48.3% | 0.53 | +9.4% |
| `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 1h | long_short | -23.9% | -33.3% | 29.9% | -1.96 | -1.63 | -2.63 | -11.7% | 247 | 54.2% | 0.73 | +9.2% |
| `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +6.6% | +10.0% | 1.9% | 1.80 | 2.28 | 0.40 | +0.3% | 16 | 50.0% | 2.44 | +9.4% |
| `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo` | NASDAQ | 30m | long_only | -1.8% | -2.7% | 9.9% | -0.13 | 0.60 | -1.76 | -5.1% | 138 | 33.3% | 0.97 | +9.2% |
| `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 1h | long_short | -58.2% | -72.6% | 58.5% | -8.30 | -7.21 | -10.67 | -32.2% | 665 | 31.6% | 0.42 | +9.2% |
| `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 1d | long_short | -3.3% | -4.8% | 14.6% | -0.18 | 1.75 | -1.59 | -10.1% | 4 | 50.0% | 0.72 | +9.5% |
| `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 1h | long_only | -3.6% | -5.3% | 12.2% | -0.27 | 0.10 | -0.93 | -3.8% | 92 | 50.0% | 0.94 | +9.2% |
| `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +1.3% | +1.9% | 8.0% | 0.21 | 0.94 | -1.18 | -4.0% | 53 | 45.3% | 1.07 | +9.4% |
| `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo` | NASDAQ | 1d | long_only | -9.4% | -13.6% | 13.5% | -1.61 | -1.29 | -2.30 | -4.4% | 2 | 0.0% | 0.00 | +9.5% |
| `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo` | NASDAQ | 4h | long_only | -13.9% | -20.0% | 15.4% | -2.03 | -1.80 | -2.55 | -5.5% | 94 | 39.4% | 0.57 | +9.4% |
| `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1h | long_short | -17.3% | -24.5% | 18.1% | -2.44 | -2.42 | -2.56 | -7.1% | 162 | 42.6% | 0.61 | +9.2% |
| `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -2.4% | -3.6% | 13.1% | -0.11 | -0.09 | -0.14 | -1.0% | 131 | 35.9% | 0.97 | +9.2% |
| `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.4% | +0.6% | 10.8% | 0.11 | 0.31 | -0.04 | -0.6% | 3 | 66.7% | 1.20 | +9.5% |
| `alpha_1578_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -29.9% | -41.0% | 35.6% | -3.56 | -5.73 | 0.30 | +0.7% | 370 | 32.7% | 0.64 | +9.2% |
| `alpha_1773_xauusd_1d_comp_asymmetric_donchian_b_filter_lo` | XAUUSD | 1d | long_only | +79.8% | +10.3% | 11.7% | 0.89 | 0.79 | 1.10 | +35.0% | 20 | 50.0% | 5.22 | +104.7% |
| `alpha_1590_xauusd_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | XAUUSD | 4h | long_short | +24.0% | +4.4% | 20.2% | 0.36 | 0.16 | 0.67 | +19.1% | 205 | 36.6% | 1.21 | +109.3% |
| `alpha_1583_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +21.2% | +3.3% | 11.7% | 0.43 | 0.53 | 0.40 | +7.7% | 32 | 65.6% | 1.98 | +102.2% |
| `alpha_1774_xauusd_4h_asymmetric_semivariance_24_0_32_momentum_ls` | XAUUSD | 4h | long_short | -9.8% | -2.1% | 31.9% | -0.05 | -0.40 | 0.43 | +11.3% | 377 | 39.0% | 0.98 | +112.0% |
| `alpha_1597_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 30m | long_only | -22.4% | -8.1% | 32.1% | -0.73 | -0.95 | -0.22 | -2.7% | 824 | 25.6% | 0.83 | +85.5% |
| `alpha_1775_xauusd_1h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | XAUUSD | 1h | long_short | -21.5% | -5.9% | 41.8% | -0.23 | -0.87 | 0.66 | +17.5% | 694 | 33.4% | 0.93 | +111.5% |
| `alpha_1776_xauusd_1d_hurst_variance_regime_4_48_0_2_2_0_lo` | XAUUSD | 1d | long_only | +14.6% | +2.3% | 10.8% | 0.38 | 0.14 | 0.74 | +11.8% | 69 | 49.3% | 1.40 | +104.7% |
| `alpha_1777_xauusd_4h_comp_asymmetric_impulse_ef_agree_lo` | XAUUSD | 4h | long_only | +0.2% | +0.0% | 16.5% | 0.05 | -0.23 | 0.47 | +7.8% | 177 | 52.0% | 1.02 | +112.0% |
| `alpha_1778_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 1h | long_only | -67.9% | -24.8% | 69.6% | -2.44 | -3.02 | -1.16 | -15.9% | 1,856 | 27.1% | 0.61 | +111.5% |
| `alpha_1596_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 15m | long_short | -91.8% | -63.8% | 91.8% | -7.82 | -9.45 | -3.50 | -23.5% | 4,458 | 25.5% | 0.46 | +61.0% |
| `alpha_1585_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_ls` | XAUUSD | 1d | long_short | +52.8% | +7.3% | 19.7% | 0.53 | 0.46 | 0.67 | +25.1% | 56 | 48.2% | 1.79 | +102.2% |
| `alpha_1779_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_lo` | XAUUSD | 4h | long_only | +17.3% | +3.3% | 19.4% | 0.34 | 0.58 | 0.02 | -1.2% | 193 | 56.0% | 1.17 | +112.0% |
| `alpha_1603_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 30m | long_only | -17.0% | -6.0% | 30.1% | -0.51 | 0.31 | -1.55 | -20.7% | 867 | 66.4% | 0.89 | +85.5% |
| `alpha_1780_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 5m | long_only | -67.3% | -53.1% | 67.5% | -7.08 | -6.64 | -8.25 | -30.4% | 2,911 | 17.7% | 0.54 | +8.9% |
| `alpha_1781_xauusd_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls` | XAUUSD | 1d | long_short | +48.9% | +6.9% | 25.8% | 0.49 | -0.05 | 1.24 | +58.1% | 37 | 48.6% | 1.75 | +104.7% |
| `alpha_1782_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 4h | long_only | +38.3% | +6.7% | 7.8% | 0.93 | 0.77 | 1.22 | +18.9% | 196 | 54.6% | 1.62 | +112.0% |
| `alpha_1783_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 15m | long_short | -99.5% | -88.2% | 99.5% | -14.61 | -16.02 | -12.15 | -77.9% | 10,512 | 19.7% | 0.46 | +61.2% |
| `alpha_1784_xauusd_1h_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 1h | long_short | -34.0% | -9.9% | 44.1% | -0.64 | -1.27 | 0.31 | +5.1% | 841 | 39.4% | 0.84 | +111.5% |
| `alpha_1652_ethusdt_4h_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | +157.5% | +20.9% | 23.0% | 0.89 | 1.07 | 0.48 | +13.7% | 159 | 47.2% | 1.58 | -64.4% |
| `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +38.2% | +5.5% | 80.3% | 0.39 | -0.03 | 1.64 | +241.8% | 28 | 39.3% | 1.53 | +162.3% |
| `alpha_1785_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 4h | long_short | +317.2% | +33.1% | 43.7% | 0.80 | 0.85 | 0.67 | +36.1% | 155 | 38.7% | 1.50 | -67.2% |
| `alpha_1646_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +86.2% | +10.9% | 30.6% | 0.58 | 0.48 | 0.92 | +30.3% | 18 | 72.2% | 2.50 | +162.3% |
| `alpha_1786_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -53.2% | -17.3% | 65.7% | -0.18 | -0.14 | -0.25 | -26.8% | 631 | 34.1% | 0.96 | +12.1% |
| `alpha_1787_ethusdt_30m_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 30m | long_only | +29.0% | +8.8% | 42.3% | 0.41 | 0.38 | 0.48 | +10.6% | 524 | 33.6% | 1.10 | -34.9% |
| `alpha_1624_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo` | ETHUSDT | 4h | long_only | -68.0% | -20.4% | 73.1% | -0.43 | -0.34 | -0.64 | -37.2% | 133 | 57.9% | 0.77 | -64.4% |
| `alpha_1788_ethusdt_1h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 1h | long_short | -29.9% | -8.5% | 61.3% | 0.08 | -0.15 | 0.58 | +22.7% | 795 | 35.9% | 1.02 | +12.1% |
| `alpha_1653_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -75.5% | -20.9% | 79.8% | -0.56 | -0.38 | -0.90 | -51.7% | 62 | 33.9% | 0.51 | +162.3% |
| `alpha_1789_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1h | long_only | -40.2% | -12.1% | 53.8% | -0.37 | -0.02 | -1.22 | -33.7% | 918 | 40.4% | 0.93 | +12.1% |
| `alpha_1790_ethusdt_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -33.7% | -12.8% | 50.2% | -0.01 | -0.14 | 0.31 | +3.5% | 936 | 30.8% | 1.00 | -34.9% |
| `alpha_1791_ethusdt_15m_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 15m | long_short | -26.3% | -11.7% | 33.9% | -0.70 | -1.02 | 0.47 | +3.4% | 250 | 38.4% | 0.82 | -59.1% |
| `alpha_1792_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +19.9% | +3.7% | 35.5% | 0.27 | 0.23 | 0.34 | +9.3% | 195 | 40.5% | 1.12 | -67.2% |
| `alpha_1622_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 1d | long_short | -96.7% | -43.3% | 97.1% | -0.18 | 0.04 | -0.75 | -83.6% | 56 | 48.2% | 0.54 | +162.3% |
| `alpha_1793_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_lo` | ETHUSDT | 1h | long_only | -44.0% | -13.5% | 58.0% | -0.36 | -0.08 | -0.87 | -34.4% | 610 | 53.0% | 0.92 | +12.1% |
| `alpha_1633_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -84.1% | -30.8% | 86.2% | -0.83 | -0.64 | -1.25 | -56.4% | 681 | 40.2% | 0.79 | -64.4% |
| `alpha_1638_ethusdt_4h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +285.9% | +31.1% | 47.7% | 0.80 | 0.88 | 0.59 | +28.1% | 155 | 36.8% | 1.52 | -64.4% |
| `alpha_1794_ethusdt_1h_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -41.2% | -12.5% | 55.4% | -0.17 | 0.23 | -1.08 | -44.4% | 1,065 | 38.4% | 0.97 | +12.1% |
| `alpha_1795_ethusdt_1h_hurst_variance_regime_3_48_0_2_2_0_lo` | ETHUSDT | 1h | long_only | -89.8% | -43.5% | 89.8% | -2.16 | -1.61 | -3.26 | -68.1% | 1,276 | 38.4% | 0.64 | +12.1% |
| `alpha_1635_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | -59.5% | -14.0% | 80.6% | -0.05 | -0.35 | 0.87 | +62.8% | 206 | 55.3% | 0.97 | +162.3% |
| `alpha_1668_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +84.6% | +10.8% | 15.1% | 0.81 | 0.95 | 0.50 | +11.6% | 12 | 75.0% | 5.19 | +162.3% |
| `alpha_1796_ethusdt_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 30m | long_short | -27.8% | -10.3% | 60.5% | 0.12 | -0.25 | 1.08 | +49.8% | 1,291 | 30.9% | 1.02 | -34.9% |
| `alpha_1797_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 4h | long_short | +275.3% | +30.3% | 51.3% | 0.77 | 0.80 | 0.71 | +39.0% | 122 | 41.8% | 1.55 | -67.2% |
| `alpha_1643_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 4h | long_only | -72.5% | -22.8% | 79.5% | -0.45 | -0.30 | -0.81 | -44.4% | 120 | 58.3% | 0.76 | -64.4% |
| `alpha_1798_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 15m | long_only | -12.6% | -5.3% | 36.2% | -0.24 | -0.99 | 2.23 | +22.6% | 297 | 49.5% | 0.94 | -59.1% |
| `alpha_1685_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -58.5% | -13.7% | 69.8% | -0.48 | -0.37 | -0.71 | -33.7% | 38 | 44.7% | 0.53 | +162.3% |
| `alpha_1799_ethusdt_1h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 1h | long_short | -45.2% | -14.0% | 53.5% | -0.08 | -0.01 | -0.24 | -24.5% | 655 | 33.4% | 0.99 | +12.1% |
| `alpha_1800_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +95.4% | +14.4% | 21.1% | 0.74 | 0.50 | 1.25 | +47.1% | 150 | 46.0% | 1.47 | -67.2% |
| `alpha_1801_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 30m | long_short | -69.6% | -32.6% | 74.2% | -0.77 | -0.82 | -0.65 | -23.2% | 1,681 | 38.2% | 0.90 | -34.9% |
| `alpha_1802_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_lo` | ETHUSDT | 1h | long_only | -56.0% | -18.6% | 72.0% | -0.40 | 0.25 | -1.59 | -59.3% | 527 | 52.6% | 0.89 | +12.1% |
| `alpha_1650_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -20.1% | -3.7% | 84.3% | 0.22 | -0.19 | 1.45 | +178.6% | 26 | 38.5% | 1.26 | +162.3% |
| `alpha_1661_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -52.9% | 100.0% | 0.27 | 0.42 | -0.92 | -90.2% | 51 | 52.9% | 0.41 | +162.3% |
| `alpha_1677_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -73.7% | -23.5% | 76.8% | -0.68 | -0.61 | -0.85 | -40.4% | 571 | 38.5% | 0.81 | -64.4% |
| `alpha_1803_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1h | long_short | -78.3% | -31.8% | 83.5% | -0.81 | -0.90 | -0.61 | -31.9% | 1,824 | 38.6% | 0.90 | +12.1% |
| `alpha_1804_ethusdt_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls` | ETHUSDT | 30m | long_short | -46.7% | -18.9% | 60.8% | -0.08 | -0.26 | 0.40 | +7.2% | 1,142 | 30.6% | 0.99 | -34.9% |
| `alpha_1805_ethusdt_4h_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 4h | long_only | +168.8% | +21.9% | 35.7% | 0.76 | 0.76 | 0.75 | +32.1% | 102 | 35.3% | 1.62 | -67.2% |
| `alpha_1806_ethusdt_1h_hurst_variance_regime_3_72_0_12_1_6_lo` | ETHUSDT | 1h | long_only | -98.0% | -62.2% | 98.0% | -3.17 | -2.91 | -3.75 | -77.3% | 1,883 | 38.2% | 0.60 | +12.1% |
| `alpha_1807_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -71.7% | -27.1% | 83.0% | -0.31 | -0.13 | -0.70 | -49.6% | 888 | 30.4% | 0.94 | +12.1% |
| `alpha_1808_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +38.9% | +5.6% | 19.9% | 0.39 | 0.39 | 0.39 | +9.3% | 12 | 75.0% | 2.17 | +149.7% |
| `alpha_1809_ethusdt_15m_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 15m | long_short | -37.2% | -17.2% | 48.9% | -0.65 | -1.11 | 0.95 | +11.5% | 576 | 46.5% | 0.89 | -59.1% |
| `alpha_1810_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_ls` | NASDAQ | 4h | long_short | +4.1% | +6.2% | 12.3% | 0.40 | -0.10 | 1.15 | +5.6% | 15 | 53.3% | 1.35 | +12.1% |
| `alpha_1719_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +10.2% |
| `alpha_1770_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls` | NASDAQ | 1d | long_short | +14.9% | +22.8% | 6.1% | 1.38 | 0.57 | 2.44 | +12.1% | 10 | 80.0% | 3.65 | +10.2% |
| `alpha_1728_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -6.7% | -9.7% | 17.7% | -0.44 | 0.47 | -1.72 | -9.3% | 35 | 37.1% | 0.83 | +10.1% |
| `alpha_1811_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_lo` | NASDAQ | 1h | long_only | -11.7% | -17.0% | 16.7% | -1.69 | -1.79 | -1.75 | -5.4% | 109 | 41.3% | 0.66 | +11.9% |
| `alpha_1812_nasdaq_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 30m | long_short | -22.6% | -31.8% | 26.3% | -1.60 | -1.00 | -2.74 | -13.8% | 290 | 28.6% | 0.79 | +11.9% |
| `alpha_1813_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +11.2% | +17.1% | 2.4% | 2.36 | 2.52 | 1.94 | +2.3% | 16 | 68.8% | 3.78 | +12.1% |
| `alpha_1814_nasdaq_1h_asymmetric_semivariance_36_0_22_momentum_ls` | NASDAQ | 1h | long_short | -19.0% | -26.9% | 22.6% | -1.38 | -1.53 | -1.05 | -5.0% | 174 | 32.2% | 0.74 | +11.9% |
| `alpha_1815_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_lo` | NASDAQ | 15m | long_only | -33.6% | -45.7% | 35.3% | -6.93 | -7.54 | -5.90 | -11.4% | 411 | 26.3% | 0.40 | +12.1% |
| `alpha_1725_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 4h | long_only | -12.3% | -17.7% | 14.1% | -1.49 | -1.23 | -1.98 | -6.1% | 23 | 43.5% | 0.34 | +10.1% |
| `alpha_1816_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 1h | long_short | -4.5% | -6.6% | 16.4% | -0.23 | 0.27 | -1.32 | -6.0% | 147 | 37.4% | 0.95 | +11.9% |
| `alpha_1702_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 1d | long_short | -5.2% | -7.6% | 10.8% | -0.42 | 1.70 | -0.95 | -6.2% | 2 | 50.0% | 0.06 | +10.2% |
| `alpha_1707_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 4h | long_only | -9.2% | -13.3% | 10.6% | -1.71 | -1.49 | -2.18 | -3.9% | 72 | 36.1% | 0.62 | +10.1% |
| `alpha_1817_nasdaq_30m_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -26.5% | -36.8% | 32.3% | -2.24 | -2.71 | -1.29 | -5.8% | 260 | 28.9% | 0.70 | +11.9% |
| `alpha_1818_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_only | -19.3% | -27.4% | 25.7% | -2.87 | -3.25 | -1.96 | -4.2% | 174 | 31.0% | 0.61 | +11.9% |
| `alpha_1722_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +0.3% | +0.4% | 10.8% | 0.11 | 1.08 | -0.66 | -4.1% | 5 | 60.0% | 1.09 | +10.2% |
| `alpha_1704_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 4h | long_short | -18.6% | -26.3% | 29.9% | -1.24 | -0.73 | -2.04 | -12.7% | 42 | 33.3% | 0.61 | +10.1% |
| `alpha_1819_nasdaq_1h_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -27.0% | -37.4% | 30.9% | -3.17 | -3.40 | -2.72 | -8.5% | 189 | 33.9% | 0.58 | +11.9% |
| `alpha_1767_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +10.2% |
| `alpha_1820_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_lo` | NASDAQ | 1h | long_only | -28.6% | -39.4% | 29.7% | -5.72 | -5.68 | -5.81 | -10.2% | 241 | 28.2% | 0.39 | +11.9% |
| `alpha_1821_nasdaq_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 30m | long_short | -16.0% | -22.9% | 20.0% | -1.11 | -0.86 | -1.60 | -8.2% | 261 | 29.9% | 0.83 | +11.9% |
| `alpha_1769_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 4h | long_only | -13.6% | -19.4% | 19.1% | -1.18 | -0.39 | -2.29 | -11.2% | 20 | 55.0% | 0.43 | +10.1% |
| `alpha_1717_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 1d | long_short | -0.7% | -1.0% | 10.8% | -0.01 | 0.00 | -0.01 | -0.7% | 2 | 50.0% | 0.07 | +10.2% |
| `alpha_1822_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 15m | long_short | -8.6% | -12.5% | 9.4% | -3.31 | -2.29 | -7.03 | -4.1% | 53 | 24.5% | 0.35 | +12.1% |
| `alpha_1823_nasdaq_1h_liquidity_sweep_reversal_24_0_38_10_lo` | NASDAQ | 1h | long_only | -8.9% | -13.0% | 16.8% | -1.01 | -0.58 | -1.75 | -5.8% | 96 | 47.9% | 0.77 | +11.9% |
| `alpha_1824_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_ls` | NASDAQ | 4h | long_short | -4.9% | -7.2% | 15.0% | -0.29 | -0.59 | 0.05 | -0.4% | 12 | 41.7% | 0.78 | +12.1% |
| `alpha_1825_nasdaq_30m_comp_asymmetric_vwap_volum_filter_lo` | NASDAQ | 30m | long_only | -12.1% | -17.5% | 20.2% | -2.19 | -3.09 | -0.49 | -1.1% | 197 | 33.0% | 0.71 | +11.9% |
| `alpha_1826_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +6.9% | +10.5% | 5.1% | 1.35 | 2.99 | -3.29 | -4.2% | 28 | 46.4% | 1.71 | +12.1% |
| `alpha_1827_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 1h | long_short | -0.0% | -0.0% | 16.6% | 0.10 | 0.84 | -1.39 | -6.5% | 131 | 41.2% | 1.02 | +11.9% |
| `alpha_1746_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +2.6% | +3.9% | 10.8% | 0.35 | 0.22 | 0.54 | +1.9% | 4 | 75.0% | 10.44 | +10.2% |
| `alpha_1828_nasdaq_1h_asymmetric_semivariance_36_0_32_momentum_ls` | NASDAQ | 1h | long_short | -25.6% | -35.7% | 28.8% | -1.95 | -2.33 | -1.30 | -6.9% | 157 | 29.9% | 0.62 | +11.9% |
| `alpha_1829_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_only | -0.4% | -0.5% | 1.6% | -0.18 | -0.42 | 0.01 | -0.0% | 2 | 0.0% | 0.00 | +12.2% |
| `alpha_1830_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_ls` | NASDAQ | 4h | long_short | -31.0% | -42.5% | 31.6% | -4.35 | -5.41 | -1.88 | -4.7% | 165 | 32.1% | 0.43 | +12.1% |
| `alpha_1831_nasdaq_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 30m | long_short | -12.7% | -18.3% | 18.1% | -0.87 | -0.82 | -0.99 | -5.1% | 234 | 29.1% | 0.86 | +11.9% |
| `alpha_1832_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 15m | long_only | -4.8% | -7.0% | 6.5% | -2.10 | -1.55 | -5.47 | -2.0% | 39 | 28.2% | 0.48 | +12.1% |
| `alpha_1833_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_only | -19.3% | -27.4% | 24.2% | -2.69 | -2.11 | -4.09 | -9.1% | 156 | 32.7% | 0.62 | +11.9% |
| `alpha_1741_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 4h | long_short | -11.6% | -16.7% | 23.1% | -0.69 | -1.94 | 1.11 | +5.9% | 63 | 55.6% | 0.81 | +10.1% |
| `alpha_1718_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 4h | long_short | -11.1% | -15.9% | 22.5% | -0.70 | 0.29 | -2.08 | -12.5% | 36 | 36.1% | 0.72 | +10.1% |
| `alpha_1834_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_lo` | NASDAQ | 1h | long_only | -30.6% | -42.0% | 33.5% | -4.36 | -3.86 | -5.37 | -15.2% | 338 | 34.0% | 0.51 | +11.9% |
| `alpha_1737_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo` | NASDAQ | 1d | long_only | -1.5% | -2.3% | 4.4% | -0.43 | -0.97 | 0.57 | +0.6% | 2 | 50.0% | 0.08 | +10.2% |
| `alpha_1835_nasdaq_30m_comp_asymmetric_vwap_volum_dip_in_ls` | NASDAQ | 30m | long_short | -2.1% | -3.1% | 4.7% | -0.64 | -1.12 | 0.23 | +0.2% | 49 | 38.8% | 0.81 | +11.9% |
| `alpha_1836_nasdaq_1h_liquidity_sweep_reversal_24_0_38_16_lo` | NASDAQ | 1h | long_only | -3.5% | -5.2% | 14.2% | -0.29 | -0.47 | -0.01 | -0.4% | 86 | 51.2% | 0.93 | +11.9% |
| `alpha_1759_nasdaq_4h_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +8.3% | +12.5% | 5.6% | 1.09 | 1.26 | 0.82 | +2.1% | 56 | 55.4% | 1.38 | +10.1% |
| `alpha_1837_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | -0.42 | 1.88 | +1.3% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1838_nasdaq_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 30m | long_short | -19.6% | -27.7% | 27.2% | -1.68 | -1.28 | -2.58 | -9.7% | 214 | 29.4% | 0.76 | +11.9% |
| `alpha_1839_nasdaq_1h_asymmetric_semivariance_36_0_42_momentum_ls` | NASDAQ | 1h | long_short | -19.1% | -27.1% | 22.3% | -1.47 | -1.10 | -2.13 | -10.7% | 129 | 34.1% | 0.66 | +11.9% |
| `alpha_1840_nasdaq_1d_hurst_variance_regime_8_72_0_2_2_0_lo` | NASDAQ | 1d | long_only | +2.6% | +4.0% | 10.8% | 0.35 | 0.31 | 0.47 | +1.6% | 2 | 100.0% | 999.00 | +12.2% |
| `alpha_1841_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 15m | long_short | -9.3% | -13.5% | 11.1% | -2.27 | -2.18 | -2.48 | -3.6% | 151 | 42.4% | 0.65 | +12.1% |
| `alpha_1842_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +4.2% | +6.3% | 8.1% | 0.70 | 2.69 | -4.18 | -7.2% | 24 | 50.0% | 1.31 | +12.1% |
| `alpha_1843_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 4h | long_short | -13.4% | -19.3% | 20.0% | -0.79 | -1.30 | 0.03 | -0.6% | 54 | 57.4% | 0.69 | +12.1% |
| `alpha_1844_nasdaq_1h_comp_asymmetric_donchian_b_filter_lo` | NASDAQ | 1h | long_only | -4.6% | -6.8% | 10.0% | -0.51 | 0.17 | -2.14 | -5.2% | 73 | 31.5% | 0.86 | +11.9% |
| `alpha_1845_nasdaq_4h_liquidity_sweep_reversal_24_0_38_6_lo` | NASDAQ | 4h | long_only | -10.4% | -15.1% | 12.8% | -1.44 | -1.53 | -1.23 | -2.9% | 25 | 44.0% | 0.50 | +12.1% |
| `alpha_1846_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 1h | long_short | -3.6% | -5.3% | 18.2% | -0.19 | 0.81 | -2.21 | -9.3% | 119 | 36.1% | 0.95 | +11.9% |
| `alpha_1733_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 4h | long_only | -12.0% | -17.2% | 12.0% | -2.71 | -2.20 | -4.13 | -5.0% | 56 | 35.7% | 0.39 | +10.1% |
| `alpha_1847_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_short | -32.6% | -44.4% | 35.1% | -3.58 | -4.35 | -2.00 | -7.0% | 304 | 31.6% | 0.62 | +11.9% |
| `alpha_1756_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo` | NASDAQ | 1d | long_only | -0.5% | -0.8% | 2.0% | -0.22 | -1.68 | 0.57 | +0.6% | 1 | 0.0% | 0.00 | +10.2% |
| `alpha_1848_nasdaq_30m_comp_hurst_vari_donchian_b_filter_ls` | NASDAQ | 30m | long_short | -30.8% | -42.2% | 31.5% | -5.55 | -4.05 | -8.63 | -17.7% | 317 | 24.6% | 0.47 | +11.9% |
| `alpha_1849_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_lo` | NASDAQ | 1h | long_only | -14.9% | -21.4% | 19.3% | -2.36 | -3.14 | -1.57 | -4.5% | 84 | 42.9% | 0.51 | +11.9% |
| `alpha_1747_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 4h | long_short | -8.7% | -12.7% | 21.6% | -0.65 | -0.25 | -1.33 | -6.5% | 35 | 37.1% | 0.73 | +10.1% |
| `alpha_1850_nasdaq_1d_hurst_variance_regime_8_96_0_12_1_6_lo` | NASDAQ | 1d | long_only | +4.1% | +6.2% | 5.3% | 0.62 | 0.93 | 0.33 | +0.8% | 6 | 83.3% | 2.88 | +12.2% |
| `alpha_1851_nasdaq_30m_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 30m | long_short | -20.2% | -28.6% | 25.2% | -1.89 | -1.07 | -3.58 | -12.8% | 178 | 27.5% | 0.71 | +11.9% |
| `alpha_1852_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 1h | long_only | -18.0% | -25.6% | 22.1% | -2.61 | -2.86 | -2.22 | -5.9% | 254 | 35.8% | 0.63 | +11.9% |
| `alpha_1742_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -0.0% | -0.0% | 1.1% | -0.02 | -0.63 | 1.27 | +0.5% | 1 | 0.0% | 0.00 | +10.2% |
| `alpha_1853_nasdaq_4h_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -2.2% | -3.3% | 15.8% | -0.10 | -0.07 | -0.14 | -1.3% | 34 | 41.2% | 0.95 | +12.1% |
| `alpha_1854_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_lo` | NASDAQ | 1d | long_only | +0.5% | +0.8% | 1.6% | 0.31 | 0.00 | 0.56 | +0.5% | 1 | 100.0% | 999.00 | +12.2% |
| `alpha_1855_nasdaq_4h_liquidity_sweep_reversal_24_0_38_10_lo` | NASDAQ | 4h | long_only | -8.9% | -13.0% | 11.6% | -1.11 | -1.11 | -1.11 | -3.2% | 22 | 45.5% | 0.44 | +12.1% |
| `alpha_1856_nasdaq_1h_asymmetric_semivariance_60_0_22_momentum_ls` | NASDAQ | 1h | long_short | -9.6% | -14.0% | 15.7% | -0.60 | -1.12 | 0.48 | +1.7% | 98 | 32.6% | 0.83 | +11.9% |
| `alpha_1857_nasdaq_30m_comp_kalman_eff_donchian_b_filter_lo` | NASDAQ | 30m | long_only | -12.2% | -17.7% | 20.2% | -1.46 | -0.94 | -2.81 | -6.7% | 145 | 30.3% | 0.73 | +11.9% |
| `alpha_1858_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +1.4% | +2.1% | 8.2% | 0.23 | -0.05 | 0.66 | +1.9% | 57 | 47.4% | 1.07 | +12.1% |
| `alpha_1859_nasdaq_30m_kalman_efficiency_trend_18_3_0_55_3_30_ls` | NASDAQ | 30m | long_short | -8.0% | -11.7% | 15.4% | -0.71 | -0.28 | -1.58 | -5.6% | 138 | 31.9% | 0.86 | +11.9% |
| `alpha_1860_nasdaq_1h_liquidity_sweep_reversal_40_0_28_10_lo` | NASDAQ | 1h | long_only | -14.9% | -21.4% | 19.1% | -2.16 | -2.47 | -1.94 | -5.9% | 75 | 42.7% | 0.54 | +11.9% |
| `alpha_1754_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | NASDAQ | 4h | long_only | -12.0% | -17.3% | 14.8% | -1.90 | -1.00 | -4.17 | -7.6% | 83 | 38.5% | 0.58 | +10.1% |
| `alpha_1861_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1h | long_short | -35.4% | -47.9% | 38.1% | -3.59 | -3.68 | -3.43 | -13.3% | 279 | 32.3% | 0.60 | +11.9% |
| `alpha_1862_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_lo` | NASDAQ | 1d | long_only | +9.2% | +14.0% | 4.1% | 1.50 | 1.06 | 2.23 | +5.5% | 5 | 80.0% | 5.13 | +12.2% |
| `alpha_1863_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 4h | long_short | -11.7% | -17.0% | 16.9% | -0.70 | -0.76 | -0.61 | -4.2% | 46 | 60.9% | 0.71 | +12.1% |
| `alpha_1864_nasdaq_1h_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -1.4% | -2.1% | 18.7% | -0.01 | 0.48 | -1.00 | -4.7% | 119 | 42.9% | 1.00 | +11.9% |
| `alpha_1764_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 4h | long_short | -13.7% | -19.6% | 23.0% | -1.27 | 0.06 | -3.59 | -13.7% | 28 | 39.3% | 0.58 | +10.1% |
| `alpha_1865_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.2% |
| `alpha_1866_nasdaq_1h_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 1h | long_only | -18.0% | -25.7% | 19.6% | -3.48 | -3.52 | -3.39 | -5.0% | 184 | 33.7% | 0.50 | +11.9% |
| `alpha_1867_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 1h | long_short | -10.1% | -14.6% | 22.0% | -0.71 | -0.39 | -1.34 | -6.3% | 114 | 35.1% | 0.83 | +11.9% |
| `alpha_1868_xauusd_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo` | XAUUSD | 1d | long_only | +51.3% | +7.1% | 20.5% | 0.56 | 0.30 | 0.95 | +35.1% | 23 | 47.8% | 2.41 | +103.4% |
| `alpha_1869_xauusd_4h_asymmetric_semivariance_24_0_42_momentum_ls` | XAUUSD | 4h | long_short | -14.8% | -3.2% | 23.4% | -0.14 | -0.39 | 0.21 | +3.4% | 331 | 40.5% | 0.94 | +110.7% |
| `alpha_1606_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +31.5% | +4.7% | 14.8% | 0.53 | 0.83 | 0.25 | +4.6% | 30 | 50.0% | 2.03 | +102.2% |
| `alpha_1870_xauusd_4h_comp_asymmetric_vwap_volum_filter_lo` | XAUUSD | 4h | long_only | +11.9% | +2.3% | 13.1% | 0.29 | 0.04 | 0.66 | +11.9% | 200 | 51.5% | 1.16 | +110.7% |
| `alpha_1871_xauusd_30m_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 30m | long_only | -19.2% | -6.8% | 31.7% | -0.65 | -1.13 | 0.46 | +3.9% | 716 | 27.5% | 0.83 | +80.7% |
| `alpha_1872_xauusd_1h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 1h | long_short | -21.9% | -6.0% | 38.8% | -0.27 | -0.63 | 0.18 | +1.7% | 544 | 33.6% | 0.91 | +110.2% |
| `alpha_1873_xauusd_1d_hurst_variance_regime_4_72_0_12_1_6_lo` | XAUUSD | 1d | long_only | -16.7% | -3.0% | 21.9% | -0.31 | -0.34 | -0.30 | -7.7% | 76 | 46.0% | 0.78 | +103.4% |
| `alpha_1874_xauusd_1h_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1h | long_only | -28.8% | -8.1% | 35.0% | -0.91 | -0.51 | -1.50 | -21.2% | 843 | 47.6% | 0.81 | +110.2% |
| `alpha_1594_xauusd_1d_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | +22.8% | +3.5% | 15.8% | 0.33 | 0.08 | 0.67 | +21.0% | 67 | 44.8% | 1.39 | +102.2% |
| `alpha_1599_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 15m | long_only | -93.4% | -66.9% | 93.4% | -10.79 | -13.13 | -7.23 | -48.7% | 5,453 | 20.1% | 0.45 | +61.0% |
| `alpha_1875_xauusd_4h_fluid_reynolds_breakout_8_28_20_0_35_ls` | XAUUSD | 4h | long_short | +1.6% | +0.3% | 22.7% | 0.08 | -0.62 | 0.91 | +22.3% | 363 | 31.1% | 1.03 | +110.7% |
| `alpha_1876_xauusd_30m_thermo_entropy_regime_30_1_25_0_15_lo` | XAUUSD | 30m | long_only | -58.4% | -25.2% | 60.4% | -3.28 | -4.68 | 0.38 | +2.4% | 1,702 | 30.1% | 0.61 | +80.7% |
| `alpha_1598_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 5m | long_short | -95.5% | -87.8% | 95.6% | -12.82 | -12.32 | -14.10 | -62.6% | 8,224 | 45.2% | 0.50 | +9.3% |
| `alpha_1609_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_ls` | XAUUSD | 1d | long_short | +99.3% | +12.2% | 21.9% | 0.76 | 0.59 | 1.05 | +49.9% | 53 | 45.3% | 2.41 | +102.2% |
| `alpha_1877_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 4h | long_only | +45.8% | +7.8% | 9.0% | 0.92 | 0.62 | 1.44 | +25.8% | 179 | 48.6% | 1.59 | +110.7% |
| `alpha_1878_xauusd_1h_comp_asymmetric_vwap_volum_filter_ls` | XAUUSD | 1h | long_short | -32.2% | -9.2% | 44.2% | -0.82 | -2.08 | 0.54 | +9.2% | 1,026 | 38.2% | 0.86 | +110.2% |
| `alpha_1684_ethusdt_4h_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 4h | long_short | +326.5% | +33.7% | 40.9% | 0.82 | 0.64 | 1.27 | +113.4% | 208 | 38.5% | 1.45 | -64.4% |
| `alpha_1879_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +226.4% | +21.8% | 23.8% | 0.93 | 0.73 | 1.49 | +71.6% | 38 | 60.5% | 2.67 | +151.6% |
| `alpha_1880_ethusdt_4h_asymmetric_semivariance_60_0_42_momentum_l` | ETHUSDT | 4h | long_short | +384.0% | +37.1% | 51.1% | 0.91 | 0.75 | 1.34 | +104.4% | 93 | 45.2% | 1.76 | -66.9% |
| `alpha_1881_ethusdt_30m_kalman_efficiency_trend_12_3_0_25_3_30_lo` | ETHUSDT | 30m | long_only | -1.7% | -0.6% | 45.0% | 0.18 | 0.17 | 0.20 | +1.0% | 613 | 28.9% | 1.05 | -34.4% |
| `alpha_1882_ethusdt_1h_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 1h | long_only | +9.4% | +2.3% | 37.0% | 0.21 | 0.37 | -0.18 | -8.1% | 521 | 39.0% | 1.06 | +13.0% |
| `alpha_1673_ethusdt_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -16.9% | -3.0% | 78.8% | 0.22 | -0.11 | 1.13 | +114.6% | 23 | 43.5% | 1.27 | +162.3% |
| `alpha_1883_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +88.6% | +13.5% | 27.5% | 0.64 | 0.52 | 0.90 | +34.9% | 134 | 46.3% | 1.39 | -66.9% |
| `alpha_1884_ethusdt_30m_asymmetric_semivariance_24_0_22_momentum` | ETHUSDT | 30m | long_short | -22.6% | -8.2% | 55.4% | 0.16 | 0.33 | -0.29 | -24.3% | 2,111 | 33.5% | 1.02 | -34.4% |
| `alpha_1885_ethusdt_1d_hurst_variance_regime_8_36_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -35.9% | -7.2% | 83.3% | 0.06 | 0.51 | -0.91 | -62.2% | 87 | 50.6% | 1.11 | +151.6% |
| `alpha_1689_ethusdt_4h_liquidity_sweep_reversal_40_0_38_6_lo` | ETHUSDT | 4h | long_only | -64.3% | -18.6% | 71.4% | -0.59 | -0.70 | -0.36 | -19.7% | 145 | 51.0% | 0.71 | -64.4% |
| `alpha_1886_ethusdt_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -71.9% | -27.2% | 82.3% | -0.36 | -0.11 | -0.86 | -54.3% | 773 | 32.5% | 0.93 | +13.0% |
| `alpha_1887_ethusdt_15m_comp_kalman_eff_vwap_volum_dip_in_lo` | ETHUSDT | 15m | long_only | -14.3% | -6.1% | 20.9% | -0.58 | -1.07 | 0.97 | +5.5% | 140 | 42.1% | 0.83 | -58.8% |
| `alpha_1888_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus` | ETHUSDT | 30m | long_only | -67.0% | -30.8% | 69.4% | -1.19 | -1.16 | -1.31 | -26.5% | 1,335 | 37.5% | 0.84 | -34.4% |
| `alpha_1681_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 1d | long_short | -98.8% | -51.9% | 98.9% | 0.19 | 0.41 | -1.02 | -91.3% | 42 | 45.2% | 0.32 | +162.3% |
| `alpha_1889_ethusdt_30m_liquidity_sweep_reversal_16_0_28_6_ls` | ETHUSDT | 30m | long_short | -98.6% | -75.7% | 98.7% | -2.94 | -2.89 | -3.07 | -70.9% | 2,811 | 50.3% | 0.74 | -34.4% |
| `alpha_1890_ethusdt_4h_hurst_variance_regime_4_36_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -74.7% | -24.1% | 77.7% | -0.85 | -0.47 | -1.73 | -54.0% | 474 | 36.3% | 0.76 | -66.9% |
| `alpha_1665_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +17.2% | +3.2% | 64.7% | 0.34 | 0.49 | -0.04 | -22.5% | 233 | 31.3% | 1.17 | -64.4% |
| `alpha_1891_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_lo` | ETHUSDT | 30m | long_only | -50.7% | -20.9% | 55.9% | -0.75 | -0.74 | -0.80 | -17.1% | 843 | 38.9% | 0.87 | -34.4% |
| `alpha_1676_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | -47.1% | -10.1% | 56.9% | -0.17 | -0.23 | 0.01 | -4.8% | 102 | 50.0% | 0.85 | +162.3% |
| `alpha_1892_ethusdt_30m_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 30m | long_short | -100.0% | -94.2% | 100.0% | -5.90 | -5.49 | -7.06 | -93.5% | 7,044 | 39.4% | 0.67 | -34.4% |
| `alpha_1893_ethusdt_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -57.3% | -19.2% | 72.0% | -0.19 | -0.04 | -0.49 | -40.0% | 688 | 32.6% | 0.96 | +13.0% |
| `alpha_1894_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +106.4% | +12.8% | 48.5% | 0.54 | 0.38 | 1.05 | +54.1% | 32 | 59.4% | 1.83 | +151.6% |
| `alpha_1895_ethusdt_4h_asymmetric_semivariance_24_0_22_contrarian` | ETHUSDT | 4h | long_short | -96.2% | -48.0% | 97.2% | -0.66 | -0.59 | -0.82 | -65.5% | 434 | 63.4% | 0.79 | -66.9% |
| `alpha_1896_ethusdt_4h_liquidity_sweep_reversal_40_0_38_10_lo` | ETHUSDT | 4h | long_only | -63.6% | -18.3% | 73.2% | -0.41 | -0.42 | -0.39 | -26.0% | 122 | 57.4% | 0.78 | -66.9% |
| `alpha_1897_ethusdt_1h_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 1h | long_short | -35.5% | -10.4% | 68.0% | 0.00 | -0.03 | 0.08 | -10.1% | 708 | 34.5% | 1.00 | +13.0% |
| `alpha_1898_ethusdt_1d_hurst_variance_regime_8_36_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -30.4% | -5.9% | 82.4% | 0.07 | 0.47 | -0.81 | -55.9% | 78 | 48.7% | 1.13 | +151.6% |
| `alpha_1899_ethusdt_30m_asymmetric_semivariance_24_0_32_momentum` | ETHUSDT | 30m | long_short | -8.4% | -2.9% | 55.3% | 0.23 | 0.32 | 0.01 | -11.2% | 1,782 | 35.1% | 1.03 | -34.4% |
| `alpha_1900_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +31.3% | +5.6% | 17.5% | 0.42 | 0.36 | 0.59 | +11.4% | 88 | 45.5% | 1.31 | -66.9% |
| `alpha_1901_ethusdt_30m_liquidity_sweep_reversal_16_0_28_10_ls` | ETHUSDT | 30m | long_short | -99.1% | -79.2% | 99.2% | -2.75 | -2.77 | -2.74 | -71.6% | 2,425 | 52.1% | 0.73 | -34.4% |
| `alpha_1902_ethusdt_1d_kalman_efficiency_trend_40_3_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +97.3% | +12.0% | 55.9% | 0.49 | 0.42 | 0.73 | +37.0% | 13 | 38.5% | 2.65 | +151.6% |
| `alpha_1903_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian` | ETHUSDT | 1d | long_short | -96.2% | -42.1% | 97.6% | 0.26 | 0.48 | -0.95 | -88.4% | 34 | 41.2% | 0.32 | +151.6% |
| `alpha_1904_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus` | ETHUSDT | 30m | long_only | -42.1% | -16.6% | 52.0% | -0.43 | -0.14 | -1.23 | -29.0% | 1,196 | 36.2% | 0.94 | -34.4% |
| `alpha_1905_ethusdt_4h_comp_asymmetric_vwap_volum_dip_in_ls` | ETHUSDT | 4h | long_short | +4.4% | +0.9% | 26.0% | 0.14 | 0.30 | -0.37 | -8.7% | 62 | 43.5% | 1.11 | -66.9% |
| `alpha_1906_ethusdt_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -66.0% | -23.7% | 77.6% | -0.32 | -0.20 | -0.57 | -40.3% | 645 | 31.8% | 0.93 | +13.0% |
| `alpha_1907_ethusdt_4h_hurst_variance_regime_4_48_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -54.2% | -14.5% | 62.8% | -0.28 | -0.21 | -0.43 | -28.9% | 632 | 39.6% | 0.92 | -66.9% |
| `alpha_1908_ethusdt_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls` | ETHUSDT | 30m | long_short | -46.3% | -18.7% | 57.5% | -0.09 | -0.29 | 0.43 | +8.8% | 1,011 | 31.6% | 0.99 | -34.4% |
| `alpha_1909_ethusdt_1h_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 1h | long_only | +15.2% | +3.6% | 44.3% | 0.27 | 0.41 | -0.07 | -8.7% | 357 | 32.2% | 1.10 | +13.0% |
| `alpha_1910_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +180.3% | +18.8% | 21.6% | 1.03 | 0.76 | 1.84 | +62.2% | 17 | 70.6% | 7.36 | +151.6% |
| `alpha_1911_ethusdt_30m_hurst_variance_regime_3_36_0_16_1_8_ls` | ETHUSDT | 30m | long_short | -99.9% | -90.2% | 99.9% | -5.54 | -5.11 | -6.68 | -90.3% | 5,717 | 38.3% | 0.67 | -34.4% |
| `alpha_1912_ethusdt_4h_liquidity_sweep_reversal_40_0_38_16_lo` | ETHUSDT | 4h | long_only | -69.8% | -21.3% | 80.6% | -0.46 | -0.42 | -0.55 | -33.1% | 114 | 57.0% | 0.75 | -66.9% |
| `alpha_1913_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -43.6% | 100.0% | 0.35 | 0.44 | 0.51 | -100.0% | 35 | 48.6% | 0.51 | +151.6% |
| `alpha_1691_ethusdt_4h_kalman_efficiency_trend_18_8_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +92.8% | +14.0% | 54.8% | 0.51 | 0.67 | 0.12 | -9.5% | 194 | 36.1% | 1.28 | -64.4% |
| `alpha_1914_ethusdt_30m_comp_kalman_eff_donchian_b_filter_lo` | ETHUSDT | 30m | long_only | -23.1% | -8.3% | 47.1% | -0.04 | 0.27 | -0.88 | -27.9% | 519 | 32.6% | 0.99 | -34.4% |
| `alpha_1915_ethusdt_1d_hurst_variance_regime_8_36_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -21.2% | -3.9% | 79.4% | 0.10 | 0.46 | -0.66 | -48.6% | 62 | 48.4% | 1.17 | +151.6% |
| `alpha_1916_ethusdt_30m_liquidity_sweep_reversal_16_0_28_16_ls` | ETHUSDT | 30m | long_short | -99.2% | -79.8% | 99.3% | -2.40 | -2.38 | -2.44 | -73.0% | 2,080 | 55.1% | 0.74 | -34.4% |
| `alpha_1917_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +48.0% | +8.2% | 19.5% | 0.52 | 0.51 | 0.55 | +12.7% | 83 | 45.8% | 1.38 | -66.9% |
| `alpha_1918_ethusdt_30m_asymmetric_semivariance_24_0_42_momentum` | ETHUSDT | 30m | long_short | +12.8% | +4.1% | 43.9% | 0.34 | 0.38 | 0.23 | -0.5% | 1,527 | 36.7% | 1.05 | -34.4% |
| `alpha_1919_ethusdt_1h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -9.7% | -2.5% | 51.2% | 0.15 | 0.55 | -0.67 | -39.7% | 489 | 36.2% | 1.04 | +13.0% |
| `alpha_1920_ethusdt_4h_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 4h | long_only | -9.3% | -1.9% | 57.5% | 0.19 | 0.07 | 0.50 | +20.8% | 162 | 34.0% | 1.12 | -66.9% |
| `alpha_1921_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | +20.5% | +4.8% | 32.0% | 0.30 | 0.82 | -0.90 | -27.9% | 457 | 40.5% | 1.10 | +13.0% |
| `alpha_1922_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +63.1% | +8.5% | 53.7% | 0.46 | 0.17 | 1.69 | +58.5% | 15 | 66.7% | 2.38 | +151.6% |
| `alpha_1658_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -91.2% | -38.5% | 92.9% | -1.20 | -1.02 | -1.61 | -62.5% | 995 | 40.0% | 0.75 | -64.4% |
| `alpha_1923_ethusdt_1d_kalman_efficiency_trend_40_3_0_4_3_30_lo` | ETHUSDT | 1d | long_only | -9.0% | -1.6% | 73.4% | 0.14 | -0.02 | 0.61 | +27.9% | 12 | 33.3% | 1.22 | +151.6% |
| `alpha_1924_ethusdt_30m_liquidity_sweep_reversal_16_0_38_6_ls` | ETHUSDT | 30m | long_short | -96.8% | -68.2% | 97.1% | -2.53 | -2.52 | -2.58 | -62.7% | 2,556 | 50.1% | 0.76 | -34.4% |
| `alpha_1925_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus` | ETHUSDT | 30m | long_short | -85.1% | -46.9% | 87.7% | -1.30 | -1.18 | -1.64 | -45.3% | 2,702 | 38.5% | 0.88 | -34.4% |
| `alpha_1926_ethusdt_4h_comp_asymmetric_vwap_volum_dip_in_lo` | ETHUSDT | 4h | long_only | +1.8% | +0.4% | 23.4% | 0.09 | 0.09 | 0.10 | +0.6% | 35 | 45.7% | 1.09 | -66.9% |
| `alpha_1927_ethusdt_1d_hurst_variance_regime_6_48_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -93.2% | -36.1% | 95.8% | -0.50 | -0.08 | -1.39 | -84.2% | 183 | 45.9% | 0.76 | +151.6% |
| `alpha_1928_ethusdt_4h_liquidity_sweep_reversal_60_0_28_6_lo` | ETHUSDT | 4h | long_only | -43.5% | -10.8% | 52.7% | -0.26 | -0.23 | -0.34 | -17.3% | 120 | 55.0% | 0.84 | -66.9% |
| `alpha_1929_ethusdt_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls` | ETHUSDT | 30m | long_short | -47.7% | -19.4% | 58.3% | -0.14 | -0.28 | 0.21 | -1.1% | 926 | 28.7% | 0.98 | -34.4% |
| `alpha_1640_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1d | long_only | +121.6% | +14.2% | 57.3% | 0.52 | 0.51 | 0.55 | +29.1% | 28 | 50.0% | 1.79 | +162.3% |
| `alpha_1623_ethusdt_1h_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -60.2% | -20.6% | 66.3% | -0.43 | 0.17 | -1.79 | -59.6% | 1,133 | 37.5% | 0.92 | +12.7% |
| `alpha_1930_ethusdt_30m_hurst_variance_regime_3_36_0_12_1_6_lo` | ETHUSDT | 30m | long_only | -99.0% | -78.2% | 99.0% | -4.34 | -3.95 | -5.22 | -81.6% | 3,562 | 39.1% | 0.65 | -34.4% |
| `alpha_1931_ethusdt_4h_kalman_efficiency_trend_18_8_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +242.2% | +27.9% | 51.0% | 0.73 | 0.86 | 0.42 | +13.9% | 166 | 38.0% | 1.44 | -66.9% |
| `alpha_1932_ethusdt_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +40.9% | +7.1% | 29.0% | 0.39 | 0.28 | 0.64 | +22.3% | 194 | 42.3% | 1.19 | -66.9% |
| `alpha_1933_nasdaq_1d_hurst_variance_regime_6_96_0_16_1_8_ls` | NASDAQ | 1d | long_short | +8.3% | +12.6% | 4.3% | 1.13 | 1.22 | 1.09 | +3.0% | 8 | 87.5% | 48.92 | +9.5% |
| `alpha_1934_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.5% |
| `alpha_1935_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_ls` | NASDAQ | 4h | long_short | +0.1% | +0.1% | 3.8% | 0.04 | 1.70 | -2.45 | -3.0% | 6 | 50.0% | 1.03 | +9.4% |
| `alpha_1936_nasdaq_1h_asymmetric_semivariance_60_0_32_momentum_ls` | NASDAQ | 1h | long_short | -8.4% | -12.3% | 15.9% | -0.58 | -1.39 | 1.09 | +4.2% | 88 | 33.0% | 0.82 | +9.2% |
| `alpha_1937_nasdaq_4h_liquidity_sweep_reversal_24_0_38_16_lo` | NASDAQ | 4h | long_only | -13.1% | -18.8% | 17.7% | -1.18 | -0.33 | -2.36 | -11.1% | 19 | 47.4% | 0.42 | +9.4% |
| `alpha_1938_nasdaq_30m_kalman_efficiency_trend_18_5_0_25_3_30_ls` | NASDAQ | 30m | long_short | -14.6% | -20.9% | 22.7% | -1.08 | -0.84 | -1.60 | -7.0% | 227 | 31.3% | 0.84 | +9.2% |
| `alpha_1939_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +0.6% | +0.9% | 5.4% | 0.23 | 0.27 | 0.10 | +0.1% | 18 | 38.9% | 1.12 | +9.4% |
| `alpha_1940_nasdaq_15m_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 15m | long_short | -48.4% | -62.6% | 49.6% | -6.27 | -7.75 | -3.82 | -13.5% | 591 | 29.6% | 0.49 | +9.4% |
| `alpha_1941_nasdaq_1h_liquidity_sweep_reversal_40_0_28_16_lo` | NASDAQ | 1h | long_only | -13.8% | -19.8% | 19.2% | -1.62 | -2.33 | -0.62 | -2.4% | 65 | 38.5% | 0.60 | +9.2% |
| `alpha_1942_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 4h | long_short | -16.2% | -23.1% | 17.8% | -1.07 | -1.34 | -0.69 | -4.6% | 44 | 54.5% | 0.57 | +9.4% |
| `alpha_1943_nasdaq_1h_hurst_variance_regime_3_96_0_12_1_6_lo` | NASDAQ | 1h | long_only | -22.3% | -31.3% | 26.4% | -3.13 | -3.03 | -3.39 | -9.5% | 304 | 38.2% | 0.63 | +9.2% |
| `alpha_1944_nasdaq_30m_comp_heiken_ma_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -35.0% | -47.2% | 39.5% | -3.67 | -4.58 | -1.43 | -4.8% | 433 | 31.9% | 0.64 | +9.2% |
| `alpha_1945_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 1d | long_only | -8.9% | -12.9% | 14.5% | -0.73 | 0.06 | -1.44 | -8.9% | 2 | 50.0% | 0.01 | +9.5% |
| `alpha_1946_nasdaq_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | NASDAQ | 4h | long_short | -12.7% | -18.3% | 20.6% | -1.33 | -0.26 | -3.20 | -11.1% | 24 | 37.5% | 0.54 | +9.4% |
| `alpha_1947_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1h | long_only | -14.1% | -20.2% | 17.0% | -3.22 | -2.62 | -5.02 | -5.8% | 91 | 30.8% | 0.47 | +9.2% |
| `alpha_1948_nasdaq_30m_liquidity_sweep_reversal_16_0_38_6_lo` | NASDAQ | 30m | long_only | -14.9% | -21.3% | 19.4% | -2.05 | -1.32 | -3.27 | -9.5% | 257 | 44.0% | 0.72 | +9.2% |
| `alpha_1949_nasdaq_1d_hurst_variance_regime_6_96_0_2_2_0_ls` | NASDAQ | 1d | long_short | +11.7% | +17.9% | 2.3% | 2.16 | 1.54 | 3.19 | +7.4% | 5 | 60.0% | 28.60 | +9.5% |
| `alpha_1950_nasdaq_1h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 1h | long_short | -13.9% | -19.9% | 23.3% | -1.15 | -1.03 | -1.39 | -5.6% | 97 | 36.1% | 0.72 | +9.2% |
| `alpha_1951_nasdaq_4h_hurst_variance_regime_3_96_0_16_1_8_lo` | NASDAQ | 4h | long_only | -8.5% | -12.3% | 9.8% | -1.47 | -1.28 | -1.91 | -3.5% | 56 | 35.7% | 0.61 | +9.4% |
| `alpha_1952_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.5% |
| `alpha_1953_nasdaq_1h_comp_asymmetric_vwap_volum_dip_in_ls` | NASDAQ | 1h | long_short | -12.5% | -17.9% | 13.2% | -2.73 | -3.70 | -1.81 | -3.7% | 32 | 21.9% | 0.19 | +9.2% |
| `alpha_1954_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 15m | long_short | -55.9% | -70.4% | 56.5% | -8.58 | -9.88 | -6.92 | -22.4% | 744 | 26.9% | 0.45 | +9.4% |
| `alpha_1955_nasdaq_30m_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 30m | long_only | -12.8% | -18.4% | 25.6% | -1.42 | -0.96 | -2.28 | -7.4% | 212 | 46.2% | 0.76 | +9.2% |
| `alpha_1956_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 4h | long_short | -9.1% | -13.2% | 16.0% | -0.49 | -0.64 | -0.30 | -2.7% | 39 | 56.4% | 0.75 | +9.4% |
| `alpha_1957_nasdaq_30m_kalman_efficiency_trend_18_5_0_4_3_30_ls` | NASDAQ | 30m | long_short | -12.5% | -18.0% | 22.8% | -0.99 | -0.70 | -1.63 | -6.5% | 194 | 31.4% | 0.85 | +9.2% |
| `alpha_1958_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 1d | long_only | -11.2% | -16.2% | 14.6% | -1.03 | 0.00 | -1.89 | -11.2% | 1 | 0.0% | 0.00 | +9.5% |
| `alpha_1959_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 4h | long_only | -3.5% | -5.1% | 9.0% | -0.80 | -0.12 | -2.15 | -3.1% | 17 | 41.2% | 0.68 | +9.4% |
| `alpha_1960_nasdaq_1h_liquidity_sweep_reversal_40_0_38_6_lo` | NASDAQ | 1h | long_only | -13.8% | -19.8% | 17.2% | -2.24 | -3.16 | -1.37 | -3.9% | 79 | 43.0% | 0.51 | +9.2% |
| `alpha_1961_nasdaq_1d_hurst_variance_regime_8_36_0_12_1_6_ls` | NASDAQ | 1d | long_short | -5.8% | -8.5% | 16.7% | -0.37 | 0.27 | -1.17 | -7.0% | 14 | 35.7% | 0.65 | +9.5% |
| `alpha_1962_nasdaq_30m_comp_asymmetric_liquidity_dip_in_ls` | NASDAQ | 30m | long_short | -8.7% | -12.6% | 15.4% | -1.20 | -0.50 | -2.96 | -6.0% | 147 | 42.2% | 0.75 | +9.2% |
| `alpha_1963_nasdaq_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | NASDAQ | 4h | long_short | -0.1% | -0.1% | 17.3% | 0.09 | 0.46 | -0.43 | -3.0% | 35 | 40.0% | 1.02 | +9.4% |
| `alpha_1964_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1h | long_only | -12.5% | -18.0% | 15.6% | -2.53 | -1.72 | -5.28 | -6.2% | 87 | 34.5% | 0.57 | +9.2% |
| `alpha_1965_nasdaq_1h_asymmetric_semivariance_60_0_42_momentum_ls` | NASDAQ | 1h | long_short | -11.5% | -16.6% | 20.4% | -0.94 | -1.99 | 1.36 | +4.8% | 73 | 37.0% | 0.71 | +9.2% |
| `alpha_1966_nasdaq_4h_liquidity_sweep_reversal_40_0_28_6_lo` | NASDAQ | 4h | long_only | -13.7% | -19.7% | 16.4% | -2.03 | -1.83 | -2.45 | -5.5% | 22 | 36.4% | 0.35 | +9.4% |
| `alpha_1967_nasdaq_15m_comp_kalman_eff_impulse_ef_agree_lo` | NASDAQ | 15m | long_only | -30.2% | -41.4% | 32.5% | -5.70 | -6.07 | -4.80 | -8.4% | 322 | 27.6% | 0.44 | +9.4% |
| `alpha_1968_nasdaq_4h_hurst_variance_regime_3_96_0_2_2_0_lo` | NASDAQ | 4h | long_only | -9.2% | -13.4% | 9.3% | -2.00 | -1.06 | -4.21 | -5.8% | 38 | 34.2% | 0.43 | +9.4% |
| `alpha_1969_nasdaq_1h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | NASDAQ | 1h | long_short | -5.1% | -7.5% | 14.2% | -0.42 | 0.07 | -1.47 | -5.1% | 75 | 33.3% | 0.86 | +9.2% |
| `alpha_1970_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.5% |
| `alpha_1971_nasdaq_30m_kalman_efficiency_trend_18_5_0_55_3_30_ls` | NASDAQ | 30m | long_short | -7.9% | -11.5% | 18.9% | -0.60 | 0.10 | -2.00 | -8.1% | 165 | 33.3% | 0.89 | +9.2% |
| `alpha_1972_nasdaq_1h_hurst_variance_regime_3_96_0_16_1_8_lo` | NASDAQ | 1h | long_only | -9.5% | -13.7% | 12.5% | -1.54 | -1.31 | -2.03 | -4.0% | 219 | 38.4% | 0.76 | +9.2% |
| `alpha_1973_nasdaq_4h_comp_rsi_regime_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +10.4% | +15.9% | 5.9% | 1.04 | 1.60 | -0.15 | -0.7% | 73 | 52.0% | 1.32 | +9.4% |
| `alpha_1974_nasdaq_30m_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 30m | long_only | -10.3% | -14.9% | 22.3% | -0.95 | -0.76 | -1.32 | -5.0% | 188 | 50.5% | 0.83 | +9.2% |
| `alpha_1975_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 1d | long_only | -4.4% | -6.4% | 14.6% | -0.29 | 1.53 | -1.50 | -9.5% | 2 | 50.0% | 0.59 | +9.5% |
| `alpha_1976_nasdaq_1h_comp_rsi_regime_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -2.1% | -3.1% | 10.0% | -0.07 | 0.23 | -0.64 | -3.2% | 169 | 35.5% | 0.98 | +9.2% |
| `alpha_1977_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_ls` | NASDAQ | 1d | long_short | -4.7% | -7.0% | 14.8% | -0.31 | 0.39 | -1.06 | -6.4% | 10 | 20.0% | 0.57 | +9.5% |
| `alpha_1978_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +1.1% | +1.7% | 1.5% | 0.76 | 0.95 | -3.10 | -0.1% | 11 | 45.5% | 1.64 | +9.4% |
| `alpha_1979_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 4h | long_short | -10.6% | -15.3% | 15.3% | -0.63 | -0.89 | -0.30 | -2.7% | 31 | 54.8% | 0.67 | +9.4% |
| `alpha_1980_nasdaq_15m_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 15m | long_short | -42.4% | -55.9% | 43.4% | -3.73 | -3.73 | -3.87 | -19.1% | 515 | 28.2% | 0.64 | +9.4% |
| `alpha_1981_nasdaq_1h_liquidity_sweep_reversal_40_0_38_10_lo` | NASDAQ | 1h | long_only | -16.3% | -23.3% | 19.3% | -2.37 | -2.73 | -2.04 | -6.1% | 69 | 42.0% | 0.49 | +9.2% |
| `alpha_1982_nasdaq_30m_kalman_efficiency_trend_18_8_0_25_3_30_ls` | NASDAQ | 30m | long_short | -12.3% | -17.7% | 19.1% | -0.83 | -0.34 | -1.83 | -8.5% | 224 | 31.7% | 0.87 | +9.2% |
| `alpha_1983_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | +1.0% | +1.5% | 1.5% | 0.62 | -0.63 | 2.13 | +1.5% | 1 | 100.0% | 999.00 | +9.5% |
| `alpha_1984_nasdaq_4h_liquidity_sweep_reversal_40_0_28_10_lo` | NASDAQ | 4h | long_only | -12.5% | -18.0% | 14.7% | -1.66 | -1.09 | -2.77 | -7.3% | 18 | 44.4% | 0.33 | +9.4% |
| `alpha_1985_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_lo` | NASDAQ | 1h | long_only | -24.0% | -33.4% | 31.2% | -1.92 | -0.16 | -4.70 | -22.5% | 101 | 40.6% | 0.58 | +9.2% |
| `alpha_1986_nasdaq_30m_comp_asymmetric_vwap_volum_dip_in_lo` | NASDAQ | 30m | long_only | +0.2% | +0.3% | 2.4% | 0.09 | -0.24 | 0.46 | +0.5% | 24 | 45.8% | 1.05 | +9.2% |
| `alpha_1987_nasdaq_4h_hurst_variance_regime_3_48_0_12_1_6_ls` | NASDAQ | 4h | long_short | -30.7% | -42.0% | 37.0% | -3.23 | -5.38 | 0.74 | +2.4% | 234 | 36.3% | 0.59 | +9.4% |
| `alpha_1988_nasdaq_1h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | NASDAQ | 1h | long_short | -6.7% | -9.8% | 19.7% | -0.42 | -0.20 | -0.86 | -4.2% | 119 | 37.8% | 0.90 | +9.2% |
| `alpha_1989_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1h | long_only | -4.7% | -6.9% | 8.2% | -1.45 | -1.23 | -2.11 | -1.8% | 50 | 38.0% | 0.66 | +9.2% |
| `alpha_1990_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 1d | long_only | -6.1% | -8.9% | 10.8% | -0.53 | 0.00 | -0.97 | -6.1% | 1 | 0.0% | 0.00 | +9.5% |
| `alpha_1991_nasdaq_30m_liquidity_sweep_reversal_16_0_38_6_ls` | NASDAQ | 30m | long_short | -39.7% | -52.8% | 40.0% | -4.66 | -4.40 | -5.22 | -16.4% | 552 | 37.1% | 0.58 | +9.2% |
| `alpha_1992_nasdaq_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | NASDAQ | 4h | long_short | -6.3% | -9.1% | 19.1% | -0.40 | 0.33 | -1.49 | -8.0% | 30 | 36.7% | 0.79 | +9.4% |
| `alpha_1993_nasdaq_1h_hurst_variance_regime_3_96_0_2_2_0_lo` | NASDAQ | 1h | long_only | -10.5% | -15.2% | 11.4% | -2.26 | -2.02 | -2.87 | -3.9% | 144 | 36.8% | 0.62 | +9.2% |
| `alpha_1994_nasdaq_15m_comp_kalman_eff_donchian_b_filter_lo` | NASDAQ | 15m | long_only | -23.1% | -32.3% | 27.6% | -2.80 | -1.07 | -6.89 | -17.3% | 277 | 31.8% | 0.65 | +9.4% |
| `alpha_1995_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_ls` | NASDAQ | 1d | long_short | +0.4% | +0.7% | 10.8% | 0.12 | -0.24 | 0.47 | +1.6% | 9 | 55.6% | 1.11 | +9.5% |
| `alpha_1996_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -7.4% | -10.8% | 11.5% | -0.74 | -1.28 | -0.26 | -1.5% | 7 | 28.6% | 0.32 | +9.5% |
| `alpha_1997_nasdaq_4h_comp_asymmetric_vwap_volum_filter_lo` | NASDAQ | 4h | long_only | -4.9% | -7.1% | 10.2% | -0.98 | -0.28 | -2.64 | -3.8% | 29 | 37.9% | 0.72 | +9.4% |
| `alpha_1998_nasdaq_30m_kalman_efficiency_trend_18_8_0_4_3_30_ls` | NASDAQ | 30m | long_short | -12.1% | -17.4% | 19.7% | -0.90 | -0.56 | -1.66 | -6.8% | 199 | 32.2% | 0.86 | +9.2% |
| `alpha_1999_nasdaq_4h_asymmetric_semivariance_24_0_32_momentum_lo` | NASDAQ | 4h | long_only | +2.0% | +3.0% | 15.4% | 0.25 | 1.33 | -1.28 | -6.6% | 24 | 41.7% | 1.13 | +9.4% |
| `alpha_2000_nasdaq_1h_liquidity_sweep_reversal_40_0_38_16_lo` | NASDAQ | 1h | long_only | -13.6% | -19.5% | 18.8% | -1.62 | -2.52 | -0.38 | -1.6% | 62 | 38.7% | 0.61 | +9.2% |
| `alpha_2001_nasdaq_30m_comp_heiken_ma_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -37.1% | -49.7% | 41.8% | -3.95 | -6.15 | -0.31 | -1.7% | 493 | 32.0% | 0.65 | +9.2% |
| `alpha_2002_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +1.7% | +2.5% | 3.4% | 0.61 | 1.04 | -2.61 | -0.7% | 11 | 54.5% | 1.42 | +9.4% |
| `alpha_2003_nasdaq_30m_liquidity_sweep_reversal_16_0_38_10_ls` | NASDAQ | 30m | long_short | -38.0% | -50.8% | 39.8% | -4.14 | -4.16 | -4.10 | -13.2% | 468 | 40.0% | 0.61 | +9.2% |
| `alpha_2004_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 1d | long_only | -0.6% | -0.9% | 10.8% | -0.00 | 0.00 | -0.00 | -0.6% | 1 | 0.0% | 0.00 | +9.5% |
| `alpha_2005_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_ls` | NASDAQ | 1h | long_short | -50.4% | -64.7% | 50.7% | -7.39 | -6.62 | -9.07 | -27.1% | 551 | 29.9% | 0.42 | +9.2% |
| `alpha_2006_nasdaq_4h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | NASDAQ | 4h | long_short | -9.8% | -14.2% | 19.8% | -0.75 | 0.06 | -1.95 | -9.8% | 27 | 29.6% | 0.67 | +9.4% |
| `alpha_2007_nasdaq_15m_comp_hurst_vari_donchian_b_filter_lo` | NASDAQ | 15m | long_only | -29.7% | -40.8% | 31.7% | -5.51 | -5.11 | -6.38 | -13.6% | 377 | 23.6% | 0.45 | +9.4% |
| `alpha_2008_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1h | long_only | -3.8% | -5.6% | 6.8% | -1.02 | -0.56 | -2.32 | -2.3% | 50 | 46.0% | 0.74 | +9.2% |
| `alpha_2009_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_ls` | NASDAQ | 4h | long_short | -9.7% | -14.1% | 19.6% | -0.85 | -2.65 | 1.97 | +8.1% | 83 | 41.0% | 0.80 | +9.4% |
| `alpha_2010_nasdaq_1d_hurst_variance_regime_8_96_0_2_2_0_lo` | NASDAQ | 1d | long_only | +13.8% | +21.1% | 2.3% | 2.57 | 2.03 | 3.58 | +8.2% | 4 | 100.0% | 999.00 | +9.5% |
| `alpha_2011_nasdaq_1h_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 1h | long_short | -20.6% | -28.9% | 24.8% | -1.63 | -0.40 | -4.24 | -16.9% | 220 | 52.7% | 0.75 | +9.2% |
| `alpha_2012_nasdaq_1h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | NASDAQ | 1h | long_short | -4.3% | -6.3% | 17.6% | -0.25 | -0.25 | -0.27 | -1.6% | 102 | 39.2% | 0.92 | +9.2% |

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

- `alpha_1499_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1519_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2010_nasdaq_1d_hurst_variance_regime_8_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1949_nasdaq_1d_hurst_variance_regime_6_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1770_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1862_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1983_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1813_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1837_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1910_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1922_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1650_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1880_ethusdt_4h_asymmetric_semivariance_60_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1742_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1810_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1673_ethusdt_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1773_xauusd_1d_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1933_nasdaq_1d_hurst_variance_regime_6_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1796_ethusdt_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1868_xauusd_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1646_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1635_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1902_ethusdt_1d_kalman_efficiency_trend_40_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1797_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1923_ethusdt_1d_kalman_efficiency_trend_40_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1788_ethusdt_1h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1756_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1737_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1854_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1640_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1746_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1913_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1920_ethusdt_4h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1668_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1995_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1840_nasdaq_1d_hurst_variance_regime_8_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1986_nasdaq_30m_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1908_ethusdt_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1931_ethusdt_4h_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1804_ethusdt_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1808_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1876_xauusd_30m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1850_nasdaq_1d_hurst_variance_regime_8_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1790_ethusdt_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1918_ethusdt_30m_asymmetric_semivariance_24_0_42_momentum`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1929_ethusdt_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1691_ethusdt_4h_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1939_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1897_ethusdt_1h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1824_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1843_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1779_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1899_ethusdt_30m_asymmetric_semivariance_24_0_32_momentum`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1829_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1676_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1719_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1767_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1865_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1934_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1952_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1970_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2004_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1717_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1836_nasdaq_1h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1665_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1909_ethusdt_1h_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1853_nasdaq_4h_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1973_nasdaq_4h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1882_ethusdt_1h_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1597_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1799_ethusdt_1h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1786_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1996_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2012_nasdaq_1h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1884_ethusdt_30m_asymmetric_semivariance_24_0_22_momentum`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1979_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1873_xauusd_1d_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1956_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2001_nasdaq_30m_comp_heiken_ma_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1928_ethusdt_4h_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1689_ethusdt_4h_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1905_ethusdt_4h_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2000_nasdaq_1h_liquidity_sweep_reversal_40_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1896_ethusdt_4h_liquidity_sweep_reversal_40_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1963_nasdaq_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1907_ethusdt_4h_hurst_variance_regime_4_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1893_ethusdt_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1825_nasdaq_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1912_ethusdt_4h_liquidity_sweep_reversal_40_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1906_ethusdt_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1863_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1803_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1941_nasdaq_1h_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1624_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1976_nasdaq_1h_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1801_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1915_ethusdt_1d_hurst_variance_regime_8_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1722_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1919_ethusdt_1h_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1942_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1807_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1685_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1622_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1891_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1643_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1898_ethusdt_1d_hurst_variance_regime_8_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1895_ethusdt_4h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1677_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1988_nasdaq_1h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1886_ethusdt_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1793_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1914_ethusdt_30m_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1921_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1653_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1885_ethusdt_1d_hurst_variance_regime_8_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1661_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1903_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1702_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1990_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1831_nasdaq_30m_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1864_nasdaq_1h_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1681_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1814_nasdaq_1h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1977_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1794_ethusdt_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1855_nasdaq_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1778_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1961_nasdaq_1d_hurst_variance_regime_8_36_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1789_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1845_nasdaq_4h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1904_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1633_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1999_nasdaq_4h_asymmetric_semivariance_24_0_32_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1817_nasdaq_30m_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1828_nasdaq_1h_asymmetric_semivariance_36_0_32_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1888_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1816_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1974_nasdaq_30m_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1747_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1867_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1960_nasdaq_1h_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1927_ethusdt_1d_hurst_variance_regime_6_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1827_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1950_nasdaq_1h_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1944_nasdaq_30m_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1945_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1969_nasdaq_1h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1992_nasdaq_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1975_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1874_xauusd_1h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1603_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1849_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1859_nasdaq_30m_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1802_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1938_nasdaq_30m_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1821_nasdaq_30m_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1658_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1957_nasdaq_30m_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1925_ethusdt_30m_vwap_volume_dislocation_20_1_6_1_25_thrus`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1998_nasdaq_30m_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1728_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1890_ethusdt_4h_hurst_variance_regime_4_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1823_nasdaq_1h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1811_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1623_ethusdt_1h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1953_nasdaq_1h_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1982_nasdaq_30m_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1830_nasdaq_4h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1958_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1951_nasdaq_4h_hurst_variance_regime_3_96_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1860_nasdaq_1h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2006_nasdaq_4h_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1818_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1725_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1847_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1971_nasdaq_30m_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1972_nasdaq_1h_hurst_variance_regime_3_96_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1704_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1981_nasdaq_1h_liquidity_sweep_reversal_40_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1718_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1989_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1839_nasdaq_1h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1844_nasdaq_1h_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1959_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1707_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1846_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1852_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1955_nasdaq_30m_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1769_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2008_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1937_nasdaq_4h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1916_ethusdt_30m_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1935_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1966_nasdaq_4h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1841_nasdaq_15m_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1838_nasdaq_30m_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1924_ethusdt_30m_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2002_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1997_nasdaq_4h_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1819_nasdaq_1h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1901_ethusdt_30m_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1812_nasdaq_30m_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1984_nasdaq_4h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1857_nasdaq_30m_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1993_nasdaq_1h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1962_nasdaq_30m_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1889_ethusdt_30m_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1978_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1946_nasdaq_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1795_ethusdt_1h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1948_nasdaq_30m_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1826_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1866_nasdaq_1h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1943_nasdaq_1h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1861_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1596_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1851_nasdaq_30m_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1764_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1806_ethusdt_1h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1940_nasdaq_15m_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1980_nasdaq_15m_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1833_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2003_nasdaq_30m_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1733_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1754_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1842_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1968_nasdaq_4h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2011_nasdaq_1h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1985_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1967_nasdaq_15m_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1947_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1991_nasdaq_30m_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1930_ethusdt_30m_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1964_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1834_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1832_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1820_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1815_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2007_nasdaq_15m_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1911_ethusdt_30m_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1994_nasdaq_15m_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1954_nasdaq_15m_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1822_nasdaq_15m_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1892_ethusdt_30m_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1599_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1780_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1848_nasdaq_30m_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2005_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1783_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1598_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
