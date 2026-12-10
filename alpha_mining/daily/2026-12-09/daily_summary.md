# Alpha_mining — Alpha Mining Daily Summary (2026-12-09)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `170` (`ETHUSDT`: 71, `NASDAQ`: 80, `XAUUSD`: 19) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-09 — 170 โมเดล)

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
- `alpha_1501_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1562_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1536_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1429_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1510_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1548_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1450_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1475_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1442_ethusdt_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1490_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1455_ethusdt_4h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1431_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1459_ethusdt_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1495_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1434_ethusdt_4h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1504_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1482_ethusdt_1d_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1469_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1491_ethusdt_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1493_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1567_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1531_nasdaq_1d_hurst_variance_regime_8_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1464_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1446_ethusdt_1d_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1461_ethusdt_1h_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1521_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1545_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1458_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1479_ethusdt_1h_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1452_ethusdt_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1478_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1502_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1409_xauusd_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1453_ethusdt_4h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1544_nasdaq_1d_hurst_variance_regime_8_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1560_nasdaq_1d_hurst_variance_regime_8_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1577_nasdaq_1d_hurst_variance_regime_8_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1497_ethusdt_1h_asymmetric_semivariance_36_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1481_ethusdt_4h_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1444_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1505_nasdaq_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1576_nasdaq_1h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1430_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1467_ethusdt_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1460_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1496_ethusdt_30m_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1485_ethusdt_1d_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1428_ethusdt_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1488_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1440_ethusdt_30m_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1542_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1561_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1525_nasdaq_4h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1441_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1484_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1473_ethusdt_4h_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1422_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1515_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1539_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1443_ethusdt_1h_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1451_ethusdt_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1448_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1506_nasdaq_1h_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1449_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1511_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1436_ethusdt_1d_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1424_xauusd_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1538_nasdaq_30m_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1474_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1438_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1487_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1425_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1492_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1432_ethusdt_1h_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1471_ethusdt_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1527_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1571_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1523_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1447_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1456_ethusdt_1d_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1457_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1517_nasdaq_30m_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1554_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1518_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1565_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1494_ethusdt_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1516_nasdaq_1d_hurst_variance_regime_8_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1572_nasdaq_4h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1543_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1480_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1476_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1522_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1528_nasdaq_1d_kalman_efficiency_trend_40_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1463_ethusdt_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1534_nasdaq_1h_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1470_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1420_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1508_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1418_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1570_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1535_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1559_nasdaq_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1547_nasdaq_4h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1553_nasdaq_30m_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1568_nasdaq_30m_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1529_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1520_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1507_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1550_nasdaq_1d_kalman_efficiency_trend_40_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1503_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1557_nasdaq_30m_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1540_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1514_nasdaq_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1573_nasdaq_1d_kalman_efficiency_trend_40_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1564_nasdaq_30m_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1574_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1556_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1575_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1563_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1566_nasdaq_1h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1462_ethusdt_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1445_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1532_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1533_nasdaq_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1486_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1439_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1541_nasdaq_30m_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1509_nasdaq_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1552_nasdaq_1h_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1512_nasdaq_1h_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1558_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1414_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1526_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1437_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1421_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1513_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1435_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1569_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1549_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1423_xauusd_15m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
