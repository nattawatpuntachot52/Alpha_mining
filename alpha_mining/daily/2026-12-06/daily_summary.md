# Alpha_mining — Alpha Mining Daily Summary (2026-12-06)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `190` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 30) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-06 — 190 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_1040_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | XAUUSD | 1d | long_only | +2.9% | +0.5% | 7.6% | 0.15 | -0.02 | 0.39 | +3.4% | 19 | 63.2% | 1.23 | +99.8% |
| `alpha_1041_xauusd_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo` | XAUUSD | 1d | long_only | +41.3% | +5.9% | 19.8% | 0.50 | 0.40 | 0.69 | +21.2% | 25 | 48.0% | 2.23 | +99.8% |
| `alpha_1042_xauusd_1d_liquidity_sweep_reversal_40_0_28_6_lo` | XAUUSD | 1d | long_only | -0.5% | -0.1% | 8.7% | 0.01 | 0.05 | -0.04 | -1.0% | 28 | 42.9% | 1.00 | +99.8% |
| `alpha_1043_xauusd_1d_comp_asymmetric_liquidity_dip_in_lo` | XAUUSD | 1d | long_only | +19.9% | +3.1% | 11.4% | 0.49 | 0.46 | 0.65 | +12.2% | 15 | 53.3% | 2.59 | +99.8% |
| `alpha_1044_xauusd_4h_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 4h | long_short | -13.0% | -2.8% | 38.1% | -0.19 | -0.86 | 0.63 | +14.0% | 1,053 | 34.8% | 0.96 | +110.7% |
| `alpha_1045_xauusd_1d_hurst_variance_regime_4_36_0_12_1_6_ls` | XAUUSD | 1d | long_short | -44.4% | -9.3% | 47.9% | -0.69 | -0.98 | -0.29 | -10.6% | 237 | 40.5% | 0.71 | +99.8% |
| `alpha_1046_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | XAUUSD | 1d | long_short | -9.5% | -1.7% | 23.2% | -0.13 | -0.58 | 0.38 | +8.0% | 54 | 44.4% | 0.88 | +99.8% |
| `alpha_1047_xauusd_1d_kalman_efficiency_trend_18_5_0_25_3_30_ls` | XAUUSD | 1d | long_short | +39.9% | +5.8% | 26.5% | 0.43 | 0.10 | 0.93 | +37.0% | 43 | 46.5% | 1.68 | +99.8% |
| `alpha_1048_xauusd_1d_liquidity_sweep_reversal_40_0_28_6_ls` | XAUUSD | 1d | long_short | -36.7% | -7.4% | 45.4% | -0.63 | -0.62 | -0.73 | -21.1% | 72 | 43.1% | 0.44 | +99.8% |
| `alpha_1049_xauusd_1d_comp_asymmetric_liquidity_dip_in_ls` | XAUUSD | 1d | long_short | +17.9% | +2.8% | 11.4% | 0.39 | 0.19 | 0.66 | +13.4% | 30 | 50.0% | 1.65 | +99.8% |
| `alpha_1050_xauusd_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 4h | long_short | -34.0% | -8.0% | 46.2% | -0.54 | -0.39 | -0.77 | -22.7% | 375 | 59.7% | 0.81 | +110.7% |
| `alpha_1051_xauusd_1d_hurst_variance_regime_4_36_0_16_1_8_lo` | XAUUSD | 1d | long_only | +24.0% | +3.7% | 13.7% | 0.45 | -0.09 | 1.18 | +28.4% | 106 | 49.1% | 1.40 | +99.8% |
| `alpha_1052_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | XAUUSD | 1d | long_only | +10.0% | +1.6% | 8.1% | 0.32 | 0.53 | 0.10 | +0.9% | 17 | 64.7% | 1.78 | +99.8% |
| `alpha_1053_xauusd_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo` | XAUUSD | 1d | long_only | +43.1% | +6.2% | 18.4% | 0.54 | 0.34 | 0.85 | +26.4% | 20 | 50.0% | 2.46 | +99.8% |
| `alpha_1054_xauusd_1d_liquidity_sweep_reversal_40_0_28_10_lo` | XAUUSD | 1d | long_only | -4.5% | -0.8% | 14.7% | -0.09 | -0.07 | -0.11 | -2.3% | 23 | 52.2% | 0.87 | +99.8% |
| `alpha_1055_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_lo` | XAUUSD | 1d | long_only | +12.4% | +2.0% | 2.5% | 0.72 | 0.00 | 1.31 | +12.4% | 2 | 100.0% | 999.00 | +99.8% |
| `alpha_1056_xauusd_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 4h | long_short | -46.2% | -11.7% | 52.2% | -0.81 | -0.64 | -1.12 | -31.1% | 306 | 57.8% | 0.69 | +110.7% |
| `alpha_1057_xauusd_1d_hurst_variance_regime_4_36_0_16_1_8_ls` | XAUUSD | 1d | long_short | -26.0% | -4.9% | 35.3% | -0.36 | -0.70 | 0.12 | +1.3% | 208 | 44.2% | 0.83 | +99.8% |
| `alpha_1058_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | XAUUSD | 1d | long_short | -16.9% | -3.0% | 34.8% | -0.20 | -0.21 | -0.23 | -9.7% | 45 | 46.7% | 0.74 | +99.8% |
| `alpha_1059_xauusd_1d_kalman_efficiency_trend_18_5_0_4_3_30_ls` | XAUUSD | 1d | long_short | +20.2% | +3.1% | 25.2% | 0.28 | -0.11 | 0.81 | +30.3% | 36 | 38.9% | 1.43 | +99.8% |
| `alpha_1060_xauusd_1d_liquidity_sweep_reversal_40_0_28_10_ls` | XAUUSD | 1d | long_short | -50.0% | -10.9% | 56.4% | -0.77 | -0.67 | -0.98 | -32.6% | 57 | 42.1% | 0.39 | +99.8% |
| `alpha_1061_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_ls` | XAUUSD | 1d | long_short | +10.0% | +1.6% | 4.3% | 0.48 | -0.29 | 1.38 | +13.2% | 7 | 57.1% | 2.58 | +99.8% |
| `alpha_1062_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 4h | long_short | -28.3% | -6.4% | 32.4% | -0.46 | -0.49 | -0.40 | -9.9% | 827 | 40.1% | 0.87 | +110.7% |
| `alpha_1063_xauusd_1d_hurst_variance_regime_4_36_0_2_2_0_lo` | XAUUSD | 1d | long_only | +18.5% | +2.9% | 10.4% | 0.41 | -0.20 | 1.21 | +25.4% | 79 | 53.2% | 1.40 | +99.8% |
| `alpha_1064_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | XAUUSD | 1d | long_only | +7.5% | +1.2% | 2.7% | 0.49 | 0.68 | 0.16 | +0.8% | 10 | 70.0% | 2.61 | +99.8% |
| `alpha_1065_xauusd_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo` | XAUUSD | 1d | long_only | +49.7% | +7.0% | 14.2% | 0.62 | 0.56 | 0.75 | +22.5% | 16 | 62.5% | 3.48 | +99.8% |
| `alpha_1066_xauusd_1d_liquidity_sweep_reversal_40_0_28_16_lo` | XAUUSD | 1d | long_only | -5.1% | -0.9% | 21.3% | -0.08 | 0.19 | -0.51 | -9.0% | 19 | 52.6% | 0.89 | +99.8% |
| `alpha_1067_xauusd_1d_comp_asymmetric_vwap_volum_filter_lo` | XAUUSD | 1d | long_only | +30.8% | +4.6% | 11.7% | 0.51 | 0.72 | 0.34 | +7.3% | 40 | 57.5% | 1.76 | +99.8% |
| `alpha_1068_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_ls` | XAUUSD | 4h | long_short | -25.9% | -5.8% | 34.1% | -0.56 | -0.34 | -1.02 | -15.8% | 454 | 42.3% | 0.80 | +110.7% |
| `alpha_1069_xauusd_1d_hurst_variance_regime_4_36_0_2_2_0_ls` | XAUUSD | 1d | long_short | -16.3% | -2.9% | 32.5% | -0.25 | -0.69 | 0.39 | +7.8% | 157 | 47.8% | 0.87 | +99.8% |
| `alpha_1070_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 1h | long_short | -99.7% | -76.7% | 99.8% | -3.23 | -3.44 | -2.81 | -80.4% | 6,014 | 25.9% | 0.75 | +11.5% |
| `alpha_1071_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 1h | long_short | -96.7% | -57.5% | 97.5% | -2.05 | -2.49 | -1.05 | -44.3% | 3,608 | 26.6% | 0.79 | +11.5% |
| `alpha_1072_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 1h | long_short | -93.7% | -49.9% | 94.8% | -1.26 | -1.21 | -1.39 | -60.3% | 1,204 | 66.0% | 0.79 | +11.5% |
| `alpha_1073_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 1h | long_short | -94.0% | -50.5% | 94.9% | -1.27 | -1.25 | -1.32 | -60.6% | 991 | 66.9% | 0.76 | +11.5% |
| `alpha_1074_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 1h | long_short | -90.2% | -44.1% | 92.6% | -1.42 | -1.32 | -1.64 | -56.1% | 2,206 | 33.7% | 0.80 | +11.5% |
| `alpha_1075_ethusdt_1h_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 1h | long_short | -50.7% | -16.2% | 50.9% | -0.54 | -0.10 | -1.64 | -41.2% | 866 | 35.9% | 0.88 | +11.5% |
| `alpha_1076_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 1h | long_short | -10.9% | -2.8% | 42.9% | 0.07 | 0.48 | -0.80 | -33.2% | 1,089 | 29.1% | 1.02 | +11.5% |
| `alpha_1077_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 1h | long_short | +42.2% | +9.2% | 35.7% | 0.43 | 0.90 | -0.57 | -24.8% | 920 | 30.5% | 1.11 | +11.5% |
| `alpha_1078_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 1h | long_only | -93.2% | -49.0% | 93.6% | -2.20 | -2.17 | -2.28 | -55.2% | 3,056 | 26.0% | 0.77 | +11.5% |
| `alpha_1079_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 1h | long_only | -70.7% | -26.5% | 75.5% | -1.07 | -1.13 | -0.92 | -26.6% | 1,787 | 27.5% | 0.84 | +11.5% |
| `alpha_1080_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -73.4% | -19.8% | 78.2% | -0.84 | -0.66 | -1.18 | -46.1% | 50 | 34.0% | 0.33 | +138.9% |
| `alpha_1081_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp` | ETHUSDT | 1d | long_only | -44.5% | -9.4% | 52.5% | -0.53 | 0.07 | -1.33 | -44.8% | 12 | 33.3% | 0.29 | +138.9% |
| `alpha_1082_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_lo` | ETHUSDT | 1d | long_only | -0.6% | -0.1% | 55.5% | 0.17 | 0.17 | 0.19 | +3.1% | 13 | 30.8% | 1.44 | +138.9% |
| `alpha_1083_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_lo` | ETHUSDT | 1d | long_only | -51.0% | -11.2% | 68.8% | -0.19 | 0.36 | -1.15 | -62.7% | 15 | 26.7% | 0.54 | +138.9% |
| `alpha_1084_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +74.7% | +9.8% | 40.5% | 0.47 | 0.58 | 0.16 | +1.4% | 35 | 51.4% | 1.64 | +138.9% |
| `alpha_1085_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 1h | long_only | -72.3% | -27.5% | 79.6% | -0.88 | -0.37 | -1.92 | -57.5% | 584 | 64.0% | 0.79 | +11.5% |
| `alpha_1086_ethusdt_1d_hurst_variance_regime_4_96_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -95.6% | -40.6% | 96.3% | -0.90 | -1.06 | -0.48 | -40.8% | 176 | 39.8% | 0.57 | +138.9% |
| `alpha_1087_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp` | ETHUSDT | 1d | long_short | -68.1% | -17.3% | 69.4% | -0.49 | -0.13 | -1.17 | -56.2% | 24 | 25.0% | 0.33 | +138.9% |
| `alpha_1088_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +75.0% | +9.8% | 72.5% | 0.45 | 0.13 | 1.39 | +180.0% | 32 | 50.0% | 1.68 | +138.9% |
| `alpha_1089_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_ls` | ETHUSDT | 1d | long_short | -82.7% | -25.3% | 83.6% | -0.62 | -0.20 | -1.45 | -70.5% | 53 | 41.5% | 0.46 | +138.9% |
| `alpha_1090_ethusdt_1d_comp_rsi_regime_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +198.6% | +20.0% | 70.3% | 0.60 | 0.70 | 0.35 | +9.4% | 56 | 41.1% | 1.68 | +138.9% |
| `alpha_1091_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 1h | long_only | -71.2% | -26.8% | 80.1% | -0.81 | -0.36 | -1.64 | -56.5% | 476 | 65.8% | 0.78 | +11.5% |
| `alpha_1092_ethusdt_1d_hurst_variance_regime_4_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -82.3% | -25.1% | 84.4% | -0.76 | -0.53 | -1.24 | -57.1% | 86 | 37.2% | 0.47 | +138.9% |
| `alpha_1093_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp` | ETHUSDT | 1d | long_only | -39.9% | -8.1% | 54.0% | -0.34 | 0.29 | -1.13 | -47.3% | 12 | 33.3% | 0.35 | +138.9% |
| `alpha_1094_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +132.5% | +15.1% | 65.2% | 0.54 | 0.46 | 0.84 | +51.7% | 18 | 55.6% | 2.77 | +138.9% |
| `alpha_1095_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_lo` | ETHUSDT | 1d | long_only | -65.6% | -16.3% | 71.0% | -0.52 | 0.08 | -1.44 | -64.9% | 18 | 27.8% | 0.19 | +138.9% |
| `alpha_1096_ethusdt_1d_comp_rsi_regime_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +288.1% | +25.4% | 46.6% | 0.72 | 1.03 | -0.30 | -24.6% | 31 | 48.4% | 2.44 | +138.9% |
| `alpha_1097_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 1h | long_only | -67.6% | -24.6% | 73.1% | -0.94 | -0.89 | -1.05 | -31.1% | 1,151 | 35.0% | 0.81 | +11.5% |
| `alpha_1098_ethusdt_1d_hurst_variance_regime_4_96_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -87.7% | -29.5% | 90.0% | -0.96 | -1.15 | -0.63 | -40.4% | 107 | 38.3% | 0.53 | +138.9% |
| `alpha_1099_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt` | ETHUSDT | 1d | long_short | -31.0% | -6.0% | 33.9% | -0.18 | 0.01 | -0.63 | -25.1% | 15 | 46.7% | 0.49 | +138.9% |
| `alpha_1100_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +17.6% | +2.7% | 80.2% | 0.33 | -0.01 | 1.24 | +146.8% | 29 | 37.9% | 1.45 | +138.9% |
| `alpha_1101_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_ls` | ETHUSDT | 1d | long_short | -68.9% | -17.7% | 79.0% | 0.00 | 0.32 | -1.20 | -68.3% | 46 | 39.1% | 0.63 | +138.9% |
| `alpha_1102_ethusdt_1d_comp_rsi_regime_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | +86.5% | +11.0% | 52.7% | 0.46 | 0.27 | 1.00 | +73.2% | 173 | 61.3% | 1.26 | +138.9% |
| `alpha_1103_ethusdt_1h_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 1h | long_only | -30.1% | -8.6% | 30.4% | -0.35 | -0.13 | -0.95 | -19.7% | 453 | 36.2% | 0.89 | +11.5% |
| `alpha_1104_ethusdt_1d_hurst_variance_regime_4_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -69.8% | -18.1% | 75.8% | -0.69 | -0.59 | -0.89 | -43.0% | 57 | 38.6% | 0.51 | +138.9% |
| `alpha_1105_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt` | ETHUSDT | 1d | long_only | -24.5% | -4.6% | 35.3% | -0.22 | 0.07 | -0.63 | -25.1% | 9 | 44.4% | 0.45 | +138.9% |
| `alpha_1106_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +100.0% | +12.3% | 60.2% | 0.49 | 0.41 | 0.76 | +43.9% | 16 | 43.8% | 2.72 | +138.9% |
| `alpha_1107_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_lo` | ETHUSDT | 1d | long_only | -59.3% | -13.9% | 67.1% | -0.36 | 0.21 | -1.29 | -63.0% | 17 | 29.4% | 0.34 | +138.9% |
| `alpha_1108_ethusdt_1d_comp_rsi_regime_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | -27.2% | -5.2% | 55.7% | -0.05 | -0.09 | 0.09 | -0.8% | 80 | 57.5% | 0.95 | +138.9% |
| `alpha_1109_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 1h | long_only | +28.7% | +6.5% | 33.8% | 0.37 | 0.76 | -0.55 | -18.1% | 559 | 29.2% | 1.12 | +11.5% |
| `alpha_1110_ethusdt_1d_hurst_variance_regime_4_96_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -76.1% | -21.3% | 78.6% | -0.99 | -1.13 | -0.78 | -36.0% | 57 | 29.8% | 0.38 | +138.9% |
| `alpha_1111_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt` | ETHUSDT | 1d | long_short | -46.4% | -9.9% | 52.2% | -0.30 | -0.06 | -0.87 | -35.3% | 15 | 33.3% | 0.40 | +138.9% |
| `alpha_1112_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -16.9% | -3.0% | 58.3% | 0.19 | 0.05 | 0.53 | +29.2% | 26 | 42.3% | 1.20 | +138.9% |
| `alpha_1113_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_ls` | ETHUSDT | 1d | long_short | -70.6% | -18.5% | 97.7% | 0.43 | 0.59 | -1.21 | -74.3% | 35 | 40.0% | 0.62 | +138.9% |
| `alpha_1114_ethusdt_1d_comp_rsi_regime_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +249.3% | +23.2% | 54.1% | 0.67 | 0.42 | 1.35 | +144.6% | 88 | 44.3% | 1.58 | +138.9% |
| `alpha_1115_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 1h | long_only | +57.3% | +12.0% | 31.7% | 0.59 | 0.92 | -0.21 | -8.7% | 475 | 30.9% | 1.22 | +11.5% |
| `alpha_1116_ethusdt_1d_hurst_variance_regime_4_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -54.6% | -12.3% | 55.6% | -0.70 | -1.01 | -0.36 | -18.0% | 29 | 24.1% | 0.39 | +138.9% |
| `alpha_1117_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt` | ETHUSDT | 1d | long_only | -28.0% | -5.3% | 43.4% | -0.22 | 0.25 | -0.87 | -35.3% | 9 | 33.3% | 0.42 | +138.9% |
| `alpha_1118_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_lo` | ETHUSDT | 1d | long_only | -4.1% | -0.7% | 58.4% | 0.18 | 0.19 | 0.17 | +1.3% | 15 | 33.3% | 1.33 | +138.9% |
| `alpha_1119_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_lo` | ETHUSDT | 1d | long_only | -54.4% | -12.3% | 69.2% | -0.23 | 0.32 | -1.17 | -63.2% | 14 | 21.4% | 0.48 | +138.9% |
| `alpha_1120_ethusdt_1d_comp_rsi_regime_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +472.5% | +33.8% | 27.5% | 1.07 | 1.22 | 0.66 | +29.4% | 37 | 56.8% | 3.06 | +138.9% |
| `alpha_1121_ethusdt_1d_hurst_variance_regime_6_36_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -66.3% | -16.6% | 83.6% | 0.05 | 0.55 | -1.25 | -81.6% | 202 | 50.5% | 0.96 | +138.9% |
| `alpha_1122_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +182.2% | +18.9% | 38.3% | 0.63 | 0.69 | 0.48 | +22.8% | 99 | 47.5% | 1.51 | +138.9% |
| `alpha_1123_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +357.0% | +28.9% | 70.1% | 0.72 | 0.43 | 1.65 | +245.4% | 31 | 51.6% | 2.33 | +138.9% |
| `alpha_1124_ethusdt_1d_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 1d | long_short | +1173.0% | +52.9% | 67.1% | 0.97 | 0.63 | 2.04 | +474.2% | 77 | 49.4% | 2.15 | +138.9% |
| `alpha_1125_ethusdt_1d_comp_heiken_ma_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -37.3% | -7.5% | 52.6% | -0.32 | -0.39 | -0.04 | -1.3% | 23 | 43.5% | 0.59 | +138.9% |
| `alpha_1126_ethusdt_1d_hurst_variance_regime_6_36_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -8.2% | -1.4% | 61.9% | 0.19 | 0.66 | -0.89 | -59.2% | 113 | 53.1% | 1.12 | +138.9% |
| `alpha_1127_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +349.0% | +28.5% | 37.2% | 1.13 | 1.42 | 0.41 | +13.0% | 45 | 60.0% | 2.71 | +138.9% |
| `alpha_1128_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +384.2% | +30.1% | 61.4% | 0.78 | 0.71 | 1.08 | +77.3% | 16 | 56.2% | 4.94 | +138.9% |
| `alpha_1129_ethusdt_1d_asymmetric_semivariance_24_0_22_momentum_l` | ETHUSDT | 1d | long_only | +38.1% | +5.5% | 81.7% | 0.41 | 0.40 | 0.43 | +18.4% | 38 | 52.6% | 1.69 | +138.9% |
| `alpha_1130_ethusdt_1d_comp_heiken_ma_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | +4.5% | +0.7% | 33.7% | 0.12 | 0.15 | 0.03 | +0.0% | 12 | 50.0% | 1.28 | +138.9% |
| `alpha_1131_ethusdt_1d_hurst_variance_regime_6_36_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -84.5% | -26.7% | 86.3% | -0.23 | 0.29 | -1.49 | -84.3% | 183 | 45.9% | 0.81 | +138.9% |
| `alpha_1132_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +115.5% | +13.7% | 53.8% | 0.50 | 0.45 | 0.66 | +42.1% | 88 | 47.7% | 1.42 | +138.9% |
| `alpha_1133_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +91.0% | +11.4% | 79.1% | 0.48 | 0.17 | 1.42 | +189.8% | 29 | 48.3% | 1.75 | +138.9% |
| `alpha_1134_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -100.0% | 100.0% | 0.10 | 0.12 | 0.00 | +0.0% | 77 | 49.4% | 0.45 | +138.9% |
| `alpha_1135_ethusdt_1d_comp_heiken_ma_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | -19.2% | -3.5% | 28.6% | -0.27 | -0.24 | -0.52 | -5.4% | 6 | 16.7% | 0.14 | +138.9% |
| `alpha_1136_ethusdt_1d_hurst_variance_regime_6_36_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -32.3% | -6.3% | 64.3% | 0.05 | 0.54 | -1.08 | -61.8% | 101 | 47.5% | 1.01 | +138.9% |
| `alpha_1137_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1d | long_only | +345.9% | +28.3% | 36.4% | 0.93 | 1.09 | 0.44 | +15.1% | 38 | 60.5% | 2.63 | +138.9% |
| `alpha_1138_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +203.4% | +20.3% | 66.3% | 0.62 | 0.56 | 0.90 | +56.9% | 15 | 46.7% | 3.28 | +138.9% |
| `alpha_1139_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian` | ETHUSDT | 1d | long_only | -89.2% | -31.1% | 93.1% | -0.43 | 0.05 | -1.60 | -82.5% | 31 | 45.2% | 0.61 | +138.9% |
| `alpha_1140_ethusdt_1d_comp_heiken_ma_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | -0.5% | -0.1% | 12.2% | 0.03 | 0.11 | -1.02 | -3.0% | 4 | 25.0% | 0.89 | +138.9% |
| `alpha_1141_ethusdt_1d_hurst_variance_regime_6_36_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -77.4% | -22.0% | 79.0% | -0.19 | 0.24 | -1.27 | -75.6% | 144 | 45.8% | 0.81 | +138.9% |
| `alpha_1142_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +76.9% | +10.0% | 43.5% | 0.44 | 0.42 | 0.51 | +23.1% | 61 | 47.5% | 1.50 | +138.9% |
| `alpha_1143_ethusdt_1d_kalman_efficiency_trend_28_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +109.5% | +13.1% | 77.4% | 0.50 | 0.22 | 1.33 | +167.7% | 27 | 48.1% | 1.92 | +138.9% |
| `alpha_1144_ethusdt_1d_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 1d | long_short | +650.1% | +40.0% | 68.2% | 0.85 | 0.53 | 1.77 | +334.3% | 66 | 48.5% | 2.07 | +138.9% |
| `alpha_1145_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +37.9% | +5.5% | 59.4% | 0.34 | 0.08 | 0.91 | +72.9% | 74 | 47.3% | 1.26 | +138.9% |
| `alpha_1146_ethusdt_1d_hurst_variance_regime_6_36_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -12.1% | -2.1% | 58.0% | 0.12 | 0.52 | -0.89 | -48.1% | 76 | 48.7% | 1.09 | +138.9% |
| `alpha_1147_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +204.2% | +20.4% | 27.1% | 0.99 | 1.11 | 0.68 | +22.9% | 26 | 57.7% | 3.29 | +138.9% |
| `alpha_1148_ethusdt_1d_kalman_efficiency_trend_28_8_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +280.7% | +25.0% | 52.6% | 0.71 | 0.69 | 0.82 | +49.1% | 14 | 50.0% | 4.94 | +138.9% |
| `alpha_1149_ethusdt_1d_asymmetric_semivariance_24_0_32_momentum_l` | ETHUSDT | 1d | long_only | +65.8% | +8.8% | 84.8% | 0.44 | 0.33 | 0.90 | +69.0% | 31 | 51.6% | 1.85 | +138.9% |
| `alpha_1150_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_ls` | NASDAQ | 1d | long_short | +3.7% | +5.7% | 10.6% | 0.41 | 0.78 | 0.05 | -0.4% | 16 | 50.0% | 1.54 | +10.7% |
| `alpha_1151_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -1.8% | -2.7% | 9.8% | -0.06 | -0.12 | 0.03 | -0.5% | 13 | 53.9% | 0.91 | +10.7% |
| `alpha_1152_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_ls` | NASDAQ | 1d | long_short | -6.6% | -9.7% | 20.2% | -0.46 | -1.77 | 0.85 | +4.0% | 4 | 25.0% | 0.56 | +10.7% |
| `alpha_1153_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 1d | long_short | -3.4% | -5.0% | 15.1% | -0.10 | 0.60 | -1.14 | -7.7% | 10 | 70.0% | 0.86 | +10.7% |
| `alpha_1154_nasdaq_1d_comp_heiken_ma_vwap_volum_dip_in_ls` | NASDAQ | 1d | long_short | -2.3% | -3.5% | 2.3% | -1.25 | 0.00 | -2.30 | -2.3% | 1 | 0.0% | 0.00 | +10.7% |
| `alpha_1155_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_lo` | NASDAQ | 1d | long_only | +11.6% | +18.0% | 5.9% | 1.59 | -0.42 | 4.44 | +13.6% | 7 | 57.1% | 5.86 | +10.7% |
| `alpha_1156_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +1.4% | +2.1% | 1.8% | 0.54 | 1.01 | -1.13 | -0.7% | 2 | 50.0% | 44.28 | +10.7% |
| `alpha_1157_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_lo` | NASDAQ | 1d | long_only | -5.4% | -8.0% | 12.0% | -0.78 | -0.42 | -1.61 | -3.3% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1158_nasdaq_1d_asymmetric_semivariance_24_0_32_momentum_lo` | NASDAQ | 1d | long_only | -1.8% | -2.7% | 18.7% | -0.03 | 1.68 | -2.07 | -12.3% | 3 | 66.7% | 0.96 | +10.7% |
| `alpha_1159_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_lo` | NASDAQ | 1d | long_only | -1.7% | -2.6% | 3.7% | -0.42 | -0.03 | -2.20 | -1.5% | 2 | 50.0% | 0.56 | +10.7% |
| `alpha_1160_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_ls` | NASDAQ | 1d | long_short | +9.7% | +15.0% | 5.9% | 1.25 | -0.59 | 3.77 | +12.7% | 13 | 53.9% | 2.53 | +10.7% |
| `alpha_1161_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1d | long_short | +5.8% | +8.8% | 4.7% | 0.69 | 0.29 | 1.21 | +4.8% | 7 | 42.9% | 5.52 | +10.7% |
| `alpha_1162_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_ls` | NASDAQ | 1d | long_short | +0.6% | +0.9% | 12.0% | 0.14 | -0.42 | 0.64 | +2.8% | 3 | 33.3% | 1.16 | +10.7% |
| `alpha_1163_nasdaq_1d_asymmetric_semivariance_24_0_32_momentum_ls` | NASDAQ | 1d | long_short | +4.1% | +6.2% | 15.0% | 0.40 | -0.13 | 1.23 | +5.9% | 8 | 37.5% | 1.49 | +10.7% |
| `alpha_1164_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_ls` | NASDAQ | 1d | long_short | -9.4% | -13.7% | 11.4% | -0.82 | -1.45 | -0.17 | -1.3% | 10 | 40.0% | 0.36 | +10.7% |
| `alpha_1165_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 30m | long_only | -16.3% | -23.4% | 20.9% | -2.85 | -1.82 | -7.41 | -8.5% | 243 | 21.0% | 0.60 | +10.4% |
| `alpha_1166_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_lo` | NASDAQ | 1d | long_only | +11.1% | +17.1% | 6.3% | 1.28 | 1.01 | 1.76 | +6.2% | 9 | 66.7% | 3.63 | +10.7% |
| `alpha_1167_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1d | long_only | +2.7% | +4.1% | 2.6% | 0.77 | 0.89 | 0.43 | +0.3% | 2 | 100.0% | 999.00 | +10.7% |
| `alpha_1168_nasdaq_1d_kalman_efficiency_trend_40_3_0_25_3_30_lo` | NASDAQ | 1d | long_only | -8.7% | -12.7% | 10.9% | -1.66 | -0.86 | -3.21 | -5.8% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1169_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 1d | long_only | -4.2% | -6.3% | 16.2% | -0.25 | 1.06 | -1.63 | -9.5% | 5 | 60.0% | 0.63 | +10.7% |
| `alpha_1170_nasdaq_1d_comp_heiken_ma_donchian_b_filter_lo` | NASDAQ | 1d | long_only | -3.1% | -4.7% | 3.9% | -1.04 | -1.54 | -0.50 | -0.7% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1171_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 30m | long_only | -16.1% | -23.2% | 18.6% | -3.09 | -2.25 | -6.21 | -7.4% | 228 | 21.5% | 0.56 | +10.4% |
| `alpha_1172_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_ls` | NASDAQ | 1d | long_short | +19.1% | +30.1% | 6.3% | 1.83 | 1.79 | 1.98 | +7.4% | 14 | 71.4% | 4.37 | +10.7% |
| `alpha_1173_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 1d | long_short | +4.7% | +7.1% | 7.3% | 0.53 | 1.47 | -0.06 | -0.9% | 6 | 66.7% | 3.15 | +10.7% |
| `alpha_1174_nasdaq_1d_kalman_efficiency_trend_40_3_0_25_3_30_ls` | NASDAQ | 1d | long_short | -11.6% | -16.9% | 18.9% | -0.96 | -2.22 | -0.07 | -1.1% | 4 | 25.0% | 0.30 | +10.7% |
| `alpha_1175_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 1d | long_short | -6.9% | -10.2% | 15.1% | -0.37 | 0.07 | -1.03 | -6.8% | 8 | 62.5% | 0.58 | +10.7% |
| `alpha_1176_nasdaq_1d_comp_heiken_ma_donchian_b_filter_ls` | NASDAQ | 1d | long_short | +1.0% | +1.6% | 9.8% | 0.18 | -0.88 | 1.04 | +4.9% | 4 | 25.0% | 1.28 | +10.7% |
| `alpha_1177_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 30m | long_short | -90.3% | -97.0% | 90.6% | -19.26 | -22.99 | -13.82 | -46.0% | 2,214 | 17.2% | 0.33 | +10.4% |
| `alpha_1178_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_lo` | NASDAQ | 1d | long_only | +8.2% | +12.5% | 6.3% | 0.99 | 0.45 | 1.76 | +6.2% | 7 | 57.1% | 2.97 | +10.7% |
| `alpha_1179_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | -0.0% | -0.0% | 1.1% | -0.02 | 1.47 | -1.13 | -0.7% | 1 | 0.0% | 0.00 | +10.7% |
| `alpha_1180_nasdaq_1d_kalman_efficiency_trend_40_3_0_4_3_30_lo` | NASDAQ | 1d | long_only | -3.0% | -4.5% | 6.1% | -0.70 | -0.84 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +10.7% |
| `alpha_1181_nasdaq_1d_asymmetric_semivariance_24_0_42_momentum_lo` | NASDAQ | 1d | long_only | -8.0% | -11.8% | 22.5% | -0.52 | 0.79 | -2.07 | -12.3% | 3 | 33.3% | 0.51 | +10.7% |
| `alpha_1182_nasdaq_1d_comp_heiken_ma_ibs_revers_dip_in_lo` | NASDAQ | 1d | long_only | -7.3% | -10.7% | 8.6% | -1.49 | -0.71 | -3.17 | -4.9% | 9 | 44.4% | 0.32 | +10.7% |
| `alpha_1183_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 30m | long_short | -81.2% | -91.9% | 81.6% | -16.11 | -18.12 | -12.46 | -35.3% | 1,491 | 17.4% | 0.34 | +10.4% |
| `alpha_1184_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_ls` | NASDAQ | 1d | long_short | +10.6% | +16.3% | 6.3% | 1.19 | 0.58 | 2.10 | +7.8% | 10 | 60.0% | 3.19 | +10.7% |
| `alpha_1185_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | +0.7% | +1.0% | 6.4% | 0.15 | 1.47 | 0.11 | +0.1% | 4 | 25.0% | 1.24 | +10.7% |
| `alpha_1186_nasdaq_1d_kalman_efficiency_trend_40_3_0_4_3_30_ls` | NASDAQ | 1d | long_short | -3.7% | -5.5% | 12.4% | -0.31 | -0.84 | -0.02 | -0.7% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1187_nasdaq_1d_asymmetric_semivariance_24_0_42_momentum_ls` | NASDAQ | 1d | long_short | -0.6% | -0.9% | 18.8% | 0.05 | -0.81 | 1.22 | +5.9% | 7 | 28.6% | 1.01 | +10.7% |
| `alpha_1188_nasdaq_1d_comp_heiken_ma_ibs_revers_dip_in_ls` | NASDAQ | 1d | long_short | -9.8% | -14.4% | 14.8% | -0.93 | -0.87 | -1.08 | -4.4% | 28 | 46.4% | 0.68 | +10.7% |
| `alpha_1189_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5` | NASDAQ | 30m | long_short | -37.7% | -50.9% | 39.4% | -3.77 | -2.78 | -5.75 | -21.6% | 535 | 54.8% | 0.61 | +10.4% |
| `alpha_1190_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_lo` | NASDAQ | 1d | long_only | +12.2% | +18.9% | 5.9% | 1.67 | -0.35 | 4.56 | +13.9% | 4 | 75.0% | 8.93 | +10.7% |
| `alpha_1191_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 1.5% | 0.62 | 1.47 | 0.43 | +0.3% | 1 | 100.0% | 999.00 | +10.7% |
| `alpha_1192_nasdaq_1d_kalman_efficiency_trend_40_3_0_55_3_30_lo` | NASDAQ | 1d | long_only | -4.8% | -7.2% | 6.1% | -1.21 | -1.44 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +10.7% |
| `alpha_1193_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 1d | long_only | -3.4% | -5.0% | 14.8% | -0.21 | 1.61 | -1.63 | -9.5% | 4 | 75.0% | 0.70 | +10.7% |
| `alpha_1194_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_lo` | NASDAQ | 1d | long_only | +3.3% | +5.0% | 3.7% | 0.77 | 0.93 | 0.21 | +0.2% | 3 | 66.7% | 2.49 | +10.7% |
| `alpha_1195_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8` | NASDAQ | 30m | long_short | -31.7% | -43.7% | 33.6% | -3.00 | -2.31 | -4.43 | -16.7% | 436 | 56.9% | 0.64 | +10.4% |
| `alpha_1196_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_ls` | NASDAQ | 1d | long_short | +14.1% | +21.9% | 5.9% | 1.84 | -0.29 | 4.83 | +15.6% | 7 | 71.4% | 7.46 | +10.7% |
| `alpha_1197_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -4.6% | -6.9% | 11.4% | -0.50 | 1.47 | -1.05 | -5.2% | 4 | 50.0% | 0.30 | +10.7% |
| `alpha_1198_nasdaq_1d_kalman_efficiency_trend_40_3_0_55_3_30_ls` | NASDAQ | 1d | long_short | -3.8% | -5.6% | 10.5% | -0.34 | -1.44 | 0.36 | +1.1% | 2 | 50.0% | 0.24 | +10.7% |
| `alpha_1199_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 1d | long_short | -2.4% | -3.5% | 15.1% | -0.06 | 0.70 | -1.04 | -6.8% | 7 | 71.4% | 0.89 | +10.7% |
| `alpha_1200_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_ls` | NASDAQ | 1d | long_short | -11.7% | -17.0% | 11.7% | -1.03 | -0.90 | -1.30 | -6.2% | 8 | 37.5% | 0.39 | +10.7% |
| `alpha_1201_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 30m | long_short | -42.7% | -56.7% | 43.7% | -6.87 | -6.47 | -7.88 | -16.7% | 521 | 24.2% | 0.43 | +10.4% |
| `alpha_1202_nasdaq_1d_hurst_variance_regime_6_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +10.3% | +15.8% | 5.9% | 1.24 | 0.29 | 2.60 | +9.1% | 5 | 80.0% | 7.67 | +10.7% |
| `alpha_1203_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +1.7% | +2.6% | 2.2% | 0.46 | 0.83 | -0.98 | -0.7% | 4 | 50.0% | 2.01 | +10.7% |
| `alpha_1204_nasdaq_1d_kalman_efficiency_trend_40_5_0_25_3_30_lo` | NASDAQ | 1d | long_only | -8.5% | -12.5% | 10.8% | -1.63 | -0.80 | -3.24 | -5.8% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1205_nasdaq_1d_asymmetric_semivariance_36_0_22_momentum_lo` | NASDAQ | 1d | long_only | -7.1% | -10.5% | 18.7% | -0.44 | 1.14 | -2.14 | -13.2% | 2 | 50.0% | 0.22 | +10.7% |
| `alpha_1206_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 30m | long_short | -13.2% | -19.2% | 15.7% | -2.68 | -2.66 | -2.82 | -5.5% | 216 | 30.6% | 0.64 | +10.4% |
| `alpha_1207_nasdaq_1d_hurst_variance_regime_6_72_0_12_1_6_ls` | NASDAQ | 1d | long_short | +6.8% | +10.4% | 5.9% | 0.80 | -0.32 | 2.50 | +8.9% | 8 | 62.5% | 2.29 | +10.7% |
| `alpha_1208_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -3.6% | -5.3% | 8.6% | -0.25 | -0.66 | 0.22 | +0.5% | 11 | 36.4% | 0.64 | +10.7% |
| `alpha_1209_nasdaq_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls` | NASDAQ | 1d | long_short | -8.6% | -12.7% | 16.6% | -0.69 | -1.85 | 0.24 | +0.6% | 4 | 25.0% | 0.45 | +10.7% |
| `alpha_1210_nasdaq_1d_asymmetric_semivariance_36_0_22_momentum_ls` | NASDAQ | 1d | long_short | -4.3% | -6.4% | 18.2% | -0.22 | -1.06 | 0.88 | +4.3% | 8 | 37.5% | 0.74 | +10.7% |
| `alpha_1211_nasdaq_4h_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 4h | long_short | +3.3% | +5.0% | 4.7% | 0.48 | 0.31 | 0.74 | +2.3% | 7 | 57.1% | 2.39 | +10.6% |
| `alpha_1212_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 30m | long_short | -30.2% | -41.7% | 33.1% | -3.79 | -4.11 | -3.13 | -9.0% | 421 | 20.7% | 0.60 | +10.4% |
| `alpha_1213_nasdaq_1d_hurst_variance_regime_6_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +10.3% | +15.8% | 5.9% | 1.26 | 0.29 | 2.60 | +9.1% | 5 | 80.0% | 7.68 | +10.7% |
| `alpha_1214_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | long_only | -0.5% | -0.8% | 6.0% | -0.07 | 0.10 | -0.98 | -0.7% | 4 | 50.0% | 0.91 | +10.7% |
| `alpha_1215_nasdaq_1d_kalman_efficiency_trend_40_5_0_4_3_30_lo` | NASDAQ | 1d | long_only | -9.1% | -13.3% | 11.4% | -1.75 | -0.78 | -3.66 | -6.4% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1216_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 1d | long_only | -7.3% | -10.8% | 18.7% | -0.49 | 1.30 | -2.14 | -13.2% | 4 | 50.0% | 0.39 | +10.7% |
| `alpha_1217_nasdaq_4h_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 4h | long_only | +1.5% | +2.3% | 0.2% | 1.69 | 2.02 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +10.6% |
| `alpha_1218_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 30m | long_short | -30.1% | -41.7% | 31.7% | -4.08 | -4.59 | -2.98 | -7.9% | 390 | 20.8% | 0.56 | +10.4% |
| `alpha_1219_nasdaq_1d_hurst_variance_regime_6_72_0_16_1_8_ls` | NASDAQ | 1d | long_short | +10.2% | +15.8% | 5.9% | 1.21 | 0.28 | 2.58 | +9.1% | 7 | 71.4% | 5.38 | +10.7% |
| `alpha_1220_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -8.1% | -11.9% | 10.0% | -0.64 | -0.80 | -0.49 | -2.9% | 10 | 40.0% | 0.40 | +10.7% |
| `alpha_1221_nasdaq_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls` | NASDAQ | 1d | long_short | -4.2% | -6.3% | 12.2% | -0.32 | -0.78 | -0.13 | -1.5% | 3 | 33.3% | 0.57 | +10.7% |
| `alpha_1222_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 1d | long_short | +1.6% | +2.4% | 14.6% | 0.22 | 1.01 | -0.73 | -5.3% | 8 | 62.5% | 1.20 | +10.7% |
| `alpha_1223_nasdaq_4h_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 4h | long_short | +0.4% | +0.6% | 2.0% | 0.29 | 2.02 | -1.99 | -1.1% | 3 | 66.7% | 1.29 | +10.6% |
| `alpha_1224_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_lo` | NASDAQ | 1d | long_only | +12.0% | +18.6% | 5.9% | 1.65 | -0.35 | 4.50 | +13.7% | 3 | 66.7% | 8.81 | +10.7% |
| `alpha_1225_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | long_only | -0.0% | -0.0% | 1.1% | -0.02 | 1.47 | -1.13 | -0.7% | 1 | 0.0% | 0.00 | +10.7% |
| `alpha_1226_nasdaq_1d_kalman_efficiency_trend_40_5_0_55_3_30_lo` | NASDAQ | 1d | long_only | -9.4% | -13.8% | 11.7% | -1.83 | -0.79 | -3.87 | -6.8% | 2 | 0.0% | 0.00 | +10.7% |
| `alpha_1227_nasdaq_1d_asymmetric_semivariance_36_0_32_momentum_lo` | NASDAQ | 1d | long_only | -7.1% | -10.5% | 18.7% | -0.48 | 1.41 | -2.14 | -13.2% | 2 | 50.0% | 0.16 | +10.7% |
| `alpha_1228_nasdaq_4h_comp_kalman_eff_vwap_volum_filter_lo` | NASDAQ | 4h | long_only | +3.2% | +4.9% | 6.2% | 0.60 | 1.11 | -1.16 | -1.5% | 33 | 54.5% | 1.23 | +10.6% |
| `alpha_1229_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 15m | long_only | -81.8% | -92.3% | 82.3% | -21.27 | -24.47 | -16.36 | -37.7% | 1,617 | 13.4% | 0.22 | +10.6% |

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

- `alpha_1196_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1190_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1224_nasdaq_1d_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1155_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1160_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1202_nasdaq_1d_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1213_nasdaq_1d_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1219_nasdaq_1d_hurst_variance_regime_6_72_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1207_nasdaq_1d_hurst_variance_regime_6_72_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1184_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1124_ethusdt_1d_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1172_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1144_ethusdt_1d_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1166_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1178_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1123_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1133_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1088_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1061_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1114_ethusdt_1d_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1143_ethusdt_1d_kalman_efficiency_trend_28_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1055_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1100_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1163_nasdaq_1d_asymmetric_semivariance_24_0_32_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1187_nasdaq_1d_asymmetric_semivariance_24_0_42_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1161_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1128_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1176_nasdaq_1d_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1102_ethusdt_1d_comp_rsi_regime_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1145_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1149_ethusdt_1d_asymmetric_semivariance_24_0_32_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1138_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1210_nasdaq_1d_asymmetric_semivariance_36_0_22_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1053_xauusd_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1152_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1094_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1148_ethusdt_1d_kalman_efficiency_trend_28_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1106_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1065_xauusd_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1211_nasdaq_4h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1041_xauusd_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1147_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1132_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1043_xauusd_1d_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1162_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1112_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1129_ethusdt_1d_asymmetric_semivariance_24_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1191_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1167_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1040_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30`
- `alpha_1198_nasdaq_1d_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1090_ethusdt_1d_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1209_nasdaq_1d_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1208_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1194_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1082_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1118_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1064_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30`
- `alpha_1185_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1052_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30`
- `alpha_1108_ethusdt_1d_comp_rsi_regime_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1150_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1130_ethusdt_1d_comp_heiken_ma_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1151_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1217_nasdaq_4h_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1180_nasdaq_1d_kalman_efficiency_trend_40_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1192_nasdaq_1d_kalman_efficiency_trend_40_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1134_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `LIQUIDATED, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1186_nasdaq_1d_kalman_efficiency_trend_40_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1125_ethusdt_1d_comp_heiken_ma_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1042_xauusd_1d_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1173_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1174_nasdaq_1d_kalman_efficiency_trend_40_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1054_xauusd_1d_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1221_nasdaq_1d_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1164_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1115_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1058_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1045_xauusd_1d_hurst_variance_regime_4_36_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1096_ethusdt_1d_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1116_ethusdt_1d_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1062_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1086_ethusdt_1d_hurst_variance_regime_4_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1220_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1170_nasdaq_1d_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1066_xauusd_1d_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1135_ethusdt_1d_comp_heiken_ma_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1109_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1077_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1099_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1105_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1098_ethusdt_1d_hurst_variance_regime_4_96_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1048_xauusd_1d_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1222_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1050_xauusd_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1110_ethusdt_1d_hurst_variance_regime_4_96_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1076_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1117_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1111_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1104_ethusdt_1d_hurst_variance_regime_4_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1126_ethusdt_1d_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1146_ethusdt_1d_hurst_variance_regime_6_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1079_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1103_ethusdt_1h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1203_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1214_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1060_xauusd_1d_liquidity_sweep_reversal_40_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1140_ethusdt_1d_comp_heiken_ma_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1068_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1175_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1199_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1097_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1197_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1071_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1136_ethusdt_1d_hurst_variance_regime_6_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1188_nasdaq_1d_comp_heiken_ma_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1056_xauusd_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1093_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1179_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1225_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1156_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1153_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1083_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1228_nasdaq_4h_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1087_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1119_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1080_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1101_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1113_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1092_ethusdt_1d_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1121_ethusdt_1d_hurst_variance_regime_6_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1141_ethusdt_1d_hurst_variance_regime_6_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1107_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1200_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1073_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1081_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorp`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1072_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1095_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1089_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1131_ethusdt_1d_hurst_variance_regime_6_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1139_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1157_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1193_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1169_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1091_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1074_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1075_ethusdt_1h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1085_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1223_nasdaq_4h_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1158_nasdaq_1d_asymmetric_semivariance_24_0_32_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1181_nasdaq_1d_asymmetric_semivariance_24_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1205_nasdaq_1d_asymmetric_semivariance_36_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1216_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1227_nasdaq_1d_asymmetric_semivariance_36_0_32_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1159_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1078_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1154_nasdaq_1d_comp_heiken_ma_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1070_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1206_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1218_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1212_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1182_nasdaq_1d_comp_heiken_ma_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1168_nasdaq_1d_kalman_efficiency_trend_40_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1204_nasdaq_1d_kalman_efficiency_trend_40_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1215_nasdaq_1d_kalman_efficiency_trend_40_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1226_nasdaq_1d_kalman_efficiency_trend_40_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1195_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1189_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1171_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1165_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1201_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1183_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1177_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1229_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
