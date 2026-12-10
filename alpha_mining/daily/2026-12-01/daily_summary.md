# Alpha_mining — Alpha Mining Daily Summary (2026-12-01)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `107` (`ETHUSDT`: 40, `NASDAQ`: 27, `XAUUSD`: 40) | **Rounds:** `[1, 2, 3, 4, 5, 6, 7]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-01 — 107 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_181_xauusd_1d_hurst_variance_regime_3_36_0_16_1_8_ls` | XAUUSD | 1d | long_short | -43.9% | -9.3% | 45.6% | -0.86 | -1.12 | -0.56 | -14.8% | 209 | 40.2% | 0.64 | +111.5% |
| `alpha_182_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 1d | long_short | +2.0% | +0.3% | 13.2% | 0.08 | 0.21 | -0.11 | -3.4% | 56 | 51.8% | 1.07 | +111.5% |
| `alpha_183_xauusd_1d_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 1d | long_short | +9.9% | +1.6% | 22.3% | 0.18 | 0.05 | 0.38 | +10.1% | 47 | 38.3% | 1.22 | +111.5% |
| `alpha_184_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_ls` | XAUUSD | 1d | long_short | -30.3% | -5.9% | 39.4% | -0.30 | -0.14 | -0.54 | -22.9% | 102 | 50.0% | 0.78 | +111.5% |
| `alpha_185_xauusd_1d_comp_kalman_eff_vwap_volum_dip_in_ls` | XAUUSD | 1d | long_short | +4.5% | +0.7% | 8.4% | 0.24 | -0.76 | 1.32 | +12.4% | 4 | 50.0% | 1.69 | +111.5% |
| `alpha_186_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -82.3% | -25.4% | 86.6% | -0.69 | -0.78 | -0.46 | -27.5% | 140 | 40.7% | 0.66 | +277.7% |
| `alpha_187_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -59.9% | -14.3% | 61.8% | -0.38 | -0.37 | -0.41 | -25.9% | 29 | 44.8% | 0.50 | +277.7% |
| `alpha_188_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +226.3% | +22.1% | 51.6% | 0.66 | 0.59 | 0.85 | +62.4% | 31 | 61.3% | 2.07 | +277.7% |
| `alpha_189_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_ls` | ETHUSDT | 1d | long_short | -88.1% | -30.2% | 95.7% | 0.24 | 0.43 | -0.10 | -84.3% | 81 | 55.6% | 0.87 | +277.7% |
| `alpha_190_ethusdt_1d_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +140.6% | +16.0% | 64.3% | 0.56 | 0.28 | 1.29 | +116.5% | 62 | 50.0% | 1.62 | +277.7% |
| `alpha_191_xauusd_1d_hurst_variance_regime_3_36_0_2_2_0_lo` | XAUUSD | 1d | long_only | -2.9% | -0.5% | 12.8% | -0.07 | -0.57 | 0.70 | +8.4% | 74 | 46.0% | 0.94 | +111.5% |
| `alpha_192_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 1d | long_only | +3.0% | +0.5% | 4.4% | 0.20 | 0.41 | -0.16 | -1.0% | 11 | 63.6% | 1.44 | +111.5% |
| `alpha_193_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo` | XAUUSD | 1d | long_only | +31.0% | +4.7% | 14.7% | 0.45 | 0.16 | 0.87 | +25.4% | 21 | 61.9% | 2.30 | +111.5% |
| `alpha_194_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_lo` | XAUUSD | 1d | long_only | +3.2% | +0.5% | 26.5% | 0.10 | 0.49 | -0.37 | -11.9% | 38 | 50.0% | 1.11 | +111.5% |
| `alpha_195_xauusd_1d_comp_kalman_eff_vwap_volum_filter_lo` | XAUUSD | 1d | long_only | +16.1% | +2.6% | 16.3% | 0.30 | 0.34 | 0.30 | +6.3% | 43 | 51.2% | 1.41 | +111.5% |
| `alpha_196_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -49.6% | -10.9% | 56.1% | -0.33 | -0.27 | -0.50 | -20.8% | 73 | 41.1% | 0.75 | +277.7% |
| `alpha_197_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -13.7% | -2.5% | 32.9% | -0.00 | 0.29 | -0.49 | -26.3% | 15 | 46.7% | 0.82 | +277.7% |
| `alpha_198_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +205.0% | +20.7% | 44.8% | 0.71 | 0.81 | 0.43 | +16.0% | 17 | 64.7% | 2.98 | +277.7% |
| `alpha_199_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_lo` | ETHUSDT | 1d | long_only | +28.5% | +4.3% | 55.6% | 0.33 | 0.61 | -0.38 | -39.0% | 42 | 50.0% | 1.36 | +277.7% |
| `alpha_200_ethusdt_1d_comp_kalman_eff_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +115.7% | +13.9% | 34.8% | 0.59 | 0.68 | 0.33 | +10.0% | 31 | 54.8% | 2.05 | +277.7% |
| `alpha_201_xauusd_1d_hurst_variance_regime_3_36_0_2_2_0_ls` | XAUUSD | 1d | long_short | -35.1% | -7.1% | 36.3% | -0.93 | -1.05 | -0.78 | -13.0% | 152 | 40.1% | 0.59 | +111.5% |
| `alpha_202_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 1d | long_short | +4.7% | +0.8% | 4.9% | 0.20 | 0.28 | 0.03 | +0.1% | 23 | 52.2% | 1.38 | +111.5% |
| `alpha_203_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls` | XAUUSD | 1d | long_short | +18.5% | +2.9% | 20.4% | 0.28 | -0.18 | 0.90 | +30.8% | 36 | 47.2% | 1.49 | +111.5% |
| `alpha_204_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_ls` | XAUUSD | 1d | long_short | -49.9% | -11.0% | 51.3% | -0.56 | -0.27 | -0.98 | -38.7% | 85 | 50.6% | 0.61 | +111.5% |
| `alpha_205_xauusd_1d_comp_kalman_eff_vwap_volum_filter_ls` | XAUUSD | 1d | long_short | +5.9% | +1.0% | 26.0% | 0.14 | -0.12 | 0.46 | +12.1% | 69 | 49.3% | 1.12 | +111.5% |
| `alpha_206_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -73.4% | -20.1% | 74.9% | -0.23 | -0.14 | -0.47 | -41.3% | 214 | 43.5% | 0.84 | +277.7% |
| `alpha_207_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -87.1% | -29.3% | 88.6% | -0.72 | -0.69 | -0.80 | -44.3% | 27 | 40.7% | 0.43 | +277.7% |
| `alpha_208_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +174.9% | +18.6% | 79.2% | 0.59 | 0.52 | 0.81 | +67.0% | 55 | 41.8% | 1.69 | +277.7% |
| `alpha_209_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_ls` | ETHUSDT | 1d | long_short | -90.8% | -33.2% | 92.8% | -0.61 | -0.55 | -0.77 | -54.7% | 104 | 48.1% | 0.61 | +277.7% |
| `alpha_210_ethusdt_1d_comp_kalman_eff_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +286.0% | +25.7% | 72.4% | 0.69 | 0.66 | 0.77 | +57.1% | 45 | 46.7% | 2.04 | +277.7% |
| `alpha_211_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_ls` | XAUUSD | 4h | long_short | -63.5% | -18.6% | 66.7% | -1.55 | -1.64 | -1.52 | -32.8% | 1,426 | 41.3% | 0.75 | +119.2% |
| `alpha_212_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 4h | long_short | -25.9% | -5.9% | 36.1% | -0.61 | -0.91 | -0.34 | -7.8% | 339 | 49.6% | 0.78 | +119.2% |
| `alpha_213_xauusd_4h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | XAUUSD | 4h | long_short | +23.5% | +4.4% | 19.3% | 0.36 | -0.02 | 0.95 | +28.0% | 261 | 35.6% | 1.17 | +119.2% |
| `alpha_214_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_ls` | XAUUSD | 4h | long_short | -44.0% | -11.1% | 51.1% | -0.94 | -0.84 | -1.15 | -23.0% | 580 | 47.9% | 0.76 | +119.2% |
| `alpha_215_xauusd_4h_comp_kalman_eff_liquidity_dip_in_ls` | XAUUSD | 4h | long_short | -6.0% | -1.3% | 15.3% | -0.20 | 0.26 | -0.90 | -9.5% | 66 | 48.5% | 0.86 | +119.2% |
| `alpha_216_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -50.7% | -11.3% | 61.8% | -0.13 | -0.11 | -0.19 | -17.0% | 108 | 43.5% | 0.85 | +277.7% |
| `alpha_217_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -10.1% | -1.8% | 49.1% | 0.06 | 0.55 | -0.81 | -41.2% | 15 | 46.7% | 0.99 | +277.7% |
| `alpha_218_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +422.6% | +32.3% | 50.5% | 0.81 | 0.88 | 0.64 | +36.2% | 27 | 51.9% | 3.02 | +277.7% |
| `alpha_219_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_lo` | ETHUSDT | 1d | long_only | -71.1% | -19.0% | 78.0% | -0.48 | -0.28 | -0.87 | -49.9% | 46 | 43.5% | 0.51 | +277.7% |
| `alpha_220_ethusdt_1d_comp_kalman_eff_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +363.4% | +29.6% | 33.8% | 0.80 | 1.02 | 0.05 | -6.2% | 24 | 58.3% | 3.56 | +277.7% |
| `alpha_221_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 1d | long_only | -10.7% | -1.9% | 24.0% | -0.12 | -0.44 | 0.21 | +3.6% | 215 | 39.5% | 0.91 | +111.5% |
| `alpha_222_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 1d | long_only | -13.6% | -2.4% | 20.2% | -0.20 | -0.43 | 0.03 | -1.1% | 145 | 34.5% | 0.84 | +111.5% |
| `alpha_223_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1d | long_only | -16.9% | -3.1% | 18.9% | -0.39 | -0.32 | -0.52 | -9.9% | 24 | 45.8% | 0.41 | +111.5% |
| `alpha_224_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 1d | long_only | -11.8% | -2.1% | 13.9% | -0.26 | 0.01 | -0.62 | -11.4% | 20 | 55.0% | 0.57 | +111.5% |
| `alpha_225_xauusd_1d_thermo_entropy_regime_30_1_25_0_15_lo` | XAUUSD | 1d | long_only | +27.0% | +4.1% | 15.9% | 0.41 | 0.42 | 0.43 | +10.5% | 67 | 46.3% | 1.70 | +111.5% |
| `alpha_226_xauusd_1d_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 1d | long_only | -5.9% | -1.0% | 19.9% | -0.06 | -0.53 | 0.37 | +8.2% | 51 | 41.2% | 0.83 | +111.5% |
| `alpha_227_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 1d | long_only | +42.4% | +6.2% | 14.2% | 0.62 | 0.17 | 1.20 | +37.0% | 41 | 36.6% | 2.79 | +111.5% |
| `alpha_228_xauusd_1d_hurst_variance_regime_3_48_0_12_1_6_lo` | XAUUSD | 1d | long_only | +17.4% | +2.8% | 18.1% | 0.36 | 0.15 | 0.65 | +13.8% | 115 | 47.0% | 1.29 | +111.5% |
| `alpha_229_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 1d | long_only | +9.5% | +1.5% | 5.2% | 0.42 | 0.48 | 0.36 | +3.0% | 11 | 72.7% | 3.35 | +111.5% |
| `alpha_230_xauusd_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo` | XAUUSD | 1d | long_only | +31.7% | +4.8% | 17.7% | 0.41 | 0.27 | 0.65 | +19.9% | 34 | 35.3% | 1.81 | +111.5% |
| `alpha_231_ethusdt_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 1d | long_short | +11.3% | +1.8% | 63.2% | 0.28 | 0.41 | -0.06 | -20.0% | 382 | 35.6% | 1.12 | +277.7% |
| `alpha_232_ethusdt_1d_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 1d | long_short | +147.2% | +16.5% | 41.2% | 0.57 | 0.59 | 0.51 | +24.2% | 249 | 36.1% | 1.34 | +277.7% |
| `alpha_233_ethusdt_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | ETHUSDT | 1d | long_short | -93.6% | -37.2% | 93.8% | -0.08 | -0.05 | -0.24 | -39.7% | 81 | 59.3% | 0.66 | +277.7% |
| `alpha_234_ethusdt_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | ETHUSDT | 1d | long_short | -87.5% | -29.7% | 91.7% | -0.13 | -0.04 | -0.44 | -52.7% | 74 | 62.2% | 0.73 | +277.7% |
| `alpha_235_ethusdt_1d_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 1d | long_short | +8.0% | +1.3% | 50.5% | 0.21 | 0.42 | -0.35 | -24.3% | 74 | 43.2% | 1.16 | +277.7% |
| `alpha_236_ethusdt_1d_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 1d | long_short | -49.5% | -10.9% | 62.4% | -0.31 | -0.42 | 0.28 | +4.4% | 22 | 50.0% | 0.44 | +277.7% |
| `alpha_237_ethusdt_1d_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 1d | long_short | +347.0% | +28.8% | 32.0% | 0.81 | 1.04 | 0.19 | +0.4% | 73 | 42.5% | 2.28 | +277.7% |
| `alpha_238_ethusdt_1d_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 1d | long_short | +158.6% | +17.4% | 39.1% | 0.61 | 0.55 | 0.77 | +46.2% | 65 | 41.5% | 1.86 | +277.7% |
| `alpha_239_ethusdt_1d_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 1d | long_only | +67.8% | +9.2% | 50.7% | 0.42 | 0.63 | -0.19 | -15.5% | 200 | 37.0% | 1.26 | +277.7% |
| `alpha_240_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -79.6% | -23.6% | 80.9% | -0.45 | -0.52 | -0.29 | -28.3% | 139 | 47.5% | 0.73 | +277.7% |
| `alpha_241_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_lo` | XAUUSD | 1d | long_only | +42.2% | +6.1% | 8.7% | 0.85 | 0.58 | 1.27 | +27.5% | 45 | 60.0% | 2.51 | +111.5% |
| `alpha_242_xauusd_1d_comp_kalman_eff_donchian_b_filter_lo` | XAUUSD | 1d | long_only | +20.7% | +3.2% | 24.3% | 0.31 | 0.04 | 0.66 | +21.2% | 25 | 32.0% | 1.51 | +111.5% |
| `alpha_243_xauusd_1d_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 1d | long_only | +33.1% | +5.0% | 13.9% | 0.53 | -0.08 | 1.20 | +36.9% | 37 | 32.4% | 2.41 | +111.5% |
| `alpha_244_xauusd_1d_hurst_variance_regime_3_48_0_12_1_6_ls` | XAUUSD | 1d | long_short | -40.8% | -8.5% | 46.9% | -0.67 | -0.67 | -0.72 | -21.2% | 241 | 41.5% | 0.73 | +111.5% |
| `alpha_245_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 1d | long_short | +5.1% | +0.8% | 12.3% | 0.18 | 0.26 | 0.00 | -0.3% | 23 | 65.2% | 1.29 | +111.5% |
| `alpha_246_xauusd_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls` | XAUUSD | 1d | long_short | +41.5% | +6.0% | 19.4% | 0.45 | 0.18 | 0.85 | +32.9% | 57 | 38.6% | 1.64 | +111.5% |
| `alpha_247_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_ls` | XAUUSD | 1d | long_short | +1.5% | +0.3% | 27.0% | 0.08 | -0.07 | 0.29 | +6.8% | 113 | 52.2% | 1.05 | +111.5% |
| `alpha_248_xauusd_1d_comp_kalman_eff_donchian_b_filter_ls` | XAUUSD | 1d | long_short | +26.4% | +4.0% | 33.1% | 0.34 | -0.18 | 1.03 | +41.4% | 41 | 36.6% | 1.44 | +111.5% |
| `alpha_249_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 1d | long_short | -35.2% | -7.1% | 41.2% | -0.50 | -0.65 | -0.40 | -15.4% | 384 | 36.7% | 0.78 | +111.5% |
| `alpha_250_xauusd_1d_hurst_variance_regime_3_48_0_16_1_8_lo` | XAUUSD | 1d | long_only | +11.9% | +1.9% | 13.2% | 0.32 | 0.10 | 0.64 | +10.2% | 87 | 50.6% | 1.30 | +111.5% |
| `alpha_251_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -35.0% | -7.0% | 42.4% | -0.45 | -0.55 | -0.42 | -17.7% | 11 | 27.3% | 0.31 | +277.7% |
| `alpha_252_ethusdt_1d_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +81.6% | +10.6% | 81.7% | 0.48 | 0.46 | 0.54 | +29.9% | 48 | 43.8% | 1.52 | +277.7% |
| `alpha_253_ethusdt_1d_liquidity_sweep_reversal_16_0_38_10_ls` | ETHUSDT | 1d | long_short | -93.5% | -37.0% | 94.7% | -0.23 | -0.01 | -1.00 | -73.7% | 89 | 44.9% | 0.64 | +277.7% |
| `alpha_254_ethusdt_1d_comp_kalman_eff_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | -76.5% | -21.7% | 87.6% | -0.26 | -0.47 | 0.33 | +9.2% | 146 | 58.9% | 0.86 | +277.7% |
| `alpha_255_ethusdt_1d_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 1d | long_only | +341.6% | +28.6% | 31.7% | 0.98 | 1.13 | 0.56 | +20.7% | 135 | 39.3% | 1.92 | +277.7% |
| `alpha_256_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -63.7% | -15.8% | 67.2% | -0.35 | -0.40 | -0.22 | -15.0% | 72 | 45.8% | 0.70 | +277.7% |
| `alpha_257_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -10.2% | -1.8% | 18.4% | -0.12 | -0.00 | -0.24 | -9.8% | 6 | 33.3% | 0.51 | +277.7% |
| `alpha_258_ethusdt_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +283.4% | +25.5% | 50.4% | 0.71 | 0.84 | 0.33 | +10.1% | 25 | 56.0% | 2.62 | +277.7% |
| `alpha_259_ethusdt_1d_liquidity_sweep_reversal_16_0_38_10_lo` | ETHUSDT | 1d | long_only | -40.5% | -8.4% | 69.1% | -0.04 | 0.16 | -0.47 | -37.8% | 42 | 45.2% | 0.86 | +277.7% |
| `alpha_260_ethusdt_1d_comp_kalman_eff_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | -9.3% | -1.6% | 53.2% | 0.11 | 0.14 | 0.01 | -3.5% | 77 | 59.7% | 1.09 | +277.7% |
| `alpha_364_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 30m | long_short | -26.5% | -41.6% | 27.4% | -5.69 | -5.26 | -7.86 | -8.3% | 262 | 39.3% | 0.43 | +18.0% |
| `alpha_365_nasdaq_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls` | NASDAQ | 30m | long_short | -26.0% | -41.0% | 30.6% | -2.65 | -2.19 | -3.98 | -11.2% | 257 | 27.6% | 0.67 | +18.0% |
| `alpha_366_nasdaq_30m_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 30m | long_short | -37.6% | -56.1% | 38.0% | -4.85 | -3.59 | -9.30 | -18.5% | 536 | 37.3% | 0.57 | +18.0% |
| `alpha_367_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 30m | long_short | +6.7% | +12.1% | 8.2% | 1.24 | 2.26 | -2.35 | -2.7% | 75 | 49.3% | 1.41 | +18.0% |
| `alpha_368_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 30m | long_only | -9.1% | -15.4% | 14.0% | -1.36 | 0.45 | -6.29 | -10.8% | 213 | 57.8% | 0.75 | +18.0% |
| `alpha_369_nasdaq_30m_hurst_variance_regime_3_36_0_16_1_8_lo` | NASDAQ | 30m | long_only | -42.1% | -61.5% | 42.1% | -11.00 | -9.54 | -15.40 | -18.0% | 545 | 25.7% | 0.34 | +18.0% |
| `alpha_370_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 30m | long_only | -12.2% | -20.4% | 14.7% | -2.71 | -1.92 | -4.82 | -6.1% | 112 | 52.7% | 0.53 | +18.0% |
| `alpha_371_nasdaq_30m_kalman_efficiency_trend_12_3_0_4_3_30_lo` | NASDAQ | 30m | long_only | -8.8% | -14.9% | 14.5% | -1.24 | -0.91 | -2.39 | -3.9% | 120 | 28.3% | 0.78 | +18.0% |
| `alpha_372_nasdaq_30m_liquidity_sweep_reversal_16_0_28_10_lo` | NASDAQ | 30m | long_only | -11.2% | -18.7% | 21.5% | -1.50 | -0.47 | -4.26 | -8.5% | 199 | 47.2% | 0.75 | +18.0% |
| `alpha_373_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 30m | long_only | +1.4% | +2.5% | 2.4% | 0.75 | 0.85 | 0.63 | +0.4% | 13 | 53.9% | 1.52 | +18.0% |
| `alpha_374_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 30m | long_only | -8.6% | -14.6% | 13.2% | -1.21 | 0.63 | -6.65 | -11.3% | 168 | 56.0% | 0.75 | +18.0% |
| `alpha_375_nasdaq_30m_hurst_variance_regime_3_36_0_16_1_8_ls` | NASDAQ | 30m | long_short | -67.4% | -85.9% | 67.4% | -16.34 | -15.08 | -19.95 | -31.0% | 1,085 | 24.6% | 0.32 | +18.0% |
| `alpha_376_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 30m | long_short | -28.4% | -44.3% | 29.7% | -5.46 | -4.81 | -7.51 | -10.9% | 250 | 46.4% | 0.45 | +18.0% |
| `alpha_377_nasdaq_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls` | NASDAQ | 30m | long_short | -23.5% | -37.4% | 27.9% | -2.56 | -2.93 | -1.48 | -3.6% | 215 | 25.6% | 0.66 | +18.0% |
| `alpha_378_nasdaq_30m_liquidity_sweep_reversal_16_0_28_10_ls` | NASDAQ | 30m | long_short | -34.5% | -52.2% | 36.9% | -3.87 | -3.14 | -6.43 | -14.9% | 448 | 43.3% | 0.61 | +18.0% |
| `alpha_379_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 30m | long_short | +0.9% | +1.5% | 4.4% | 0.29 | 0.35 | 0.11 | +0.1% | 24 | 45.8% | 1.19 | +18.0% |
| `alpha_380_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 30m | long_only | -22.3% | -35.6% | 22.4% | -5.69 | -5.02 | -8.16 | -8.0% | 258 | 24.8% | 0.40 | +18.0% |
| `alpha_381_nasdaq_30m_hurst_variance_regime_3_36_0_2_2_0_lo` | NASDAQ | 30m | long_only | -37.3% | -55.7% | 37.3% | -10.66 | -9.15 | -16.36 | -14.9% | 404 | 24.5% | 0.28 | +18.0% |
| `alpha_382_nasdaq_30m_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 30m | long_only | -3.3% | -5.7% | 4.6% | -2.06 | -0.73 | -4.31 | -2.6% | 41 | 48.8% | 0.53 | +18.0% |
| `alpha_383_nasdaq_30m_kalman_efficiency_trend_12_3_0_55_3_30_lo` | NASDAQ | 30m | long_only | -0.7% | -1.1% | 8.2% | -0.05 | 0.05 | -0.41 | -0.6% | 92 | 33.7% | 0.99 | +18.0% |
| `alpha_384_nasdaq_30m_liquidity_sweep_reversal_16_0_28_16_lo` | NASDAQ | 30m | long_only | -11.7% | -19.5% | 19.8% | -1.31 | -0.92 | -2.34 | -5.8% | 173 | 46.2% | 0.77 | +18.0% |
| `alpha_385_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_lo` | NASDAQ | 30m | long_only | -14.4% | -23.7% | 18.2% | -3.25 | -3.41 | -3.06 | -2.8% | 181 | 31.5% | 0.58 | +18.0% |
| `alpha_386_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 30m | long_only | -3.9% | -6.8% | 5.2% | -1.72 | -0.45 | -4.52 | -3.2% | 94 | 33.0% | 0.69 | +18.0% |
| `alpha_387_nasdaq_30m_hurst_variance_regime_3_36_0_2_2_0_ls` | NASDAQ | 30m | long_short | -59.9% | -79.8% | 59.9% | -15.05 | -13.69 | -19.71 | -25.3% | 821 | 24.4% | 0.29 | +18.0% |
| `alpha_388_nasdaq_30m_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 30m | long_short | -5.2% | -8.9% | 6.8% | -2.38 | -0.50 | -6.85 | -4.5% | 85 | 42.4% | 0.59 | +18.0% |
| `alpha_389_nasdaq_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls` | NASDAQ | 30m | long_short | -17.2% | -28.2% | 22.8% | -1.95 | -2.13 | -1.45 | -3.2% | 175 | 28.6% | 0.70 | +18.0% |
| `alpha_390_nasdaq_30m_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 30m | long_short | -32.7% | -50.0% | 34.3% | -3.50 | -2.75 | -5.74 | -15.1% | 390 | 46.7% | 0.64 | +18.0% |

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

- `alpha_185_xauusd_1d_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_190_ethusdt_1d_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_193_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_188_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_208_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_210_ethusdt_1d_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_242_xauusd_1d_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_218_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_373_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_252_ethusdt_1d_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_198_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_229_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_254_ethusdt_1d_comp_kalman_eff_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_258_ethusdt_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_236_ethusdt_1d_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_379_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_220_ethusdt_1d_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_222_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_202_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_260_ethusdt_1d_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_245_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_231_ethusdt_1d_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_189_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_182_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_192_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_239_ethusdt_1d_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_216_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_256_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_257_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_233_ethusdt_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_240_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_212_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_235_ethusdt_1d_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_194_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_199_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_249_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_187_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_383_nasdaq_30m_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_251_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_234_ethusdt_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_186_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_259_ethusdt_1d_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_206_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_197_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_196_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_223_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_184_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_181_xauusd_1d_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_224_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_244_xauusd_1d_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_209_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_201_xauusd_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_207_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_217_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_219_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_215_xauusd_4h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_204_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_253_ethusdt_1d_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_214_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_389_nasdaq_30m_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_377_nasdaq_30m_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_211_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_384_nasdaq_30m_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_367_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_371_nasdaq_30m_kalman_efficiency_trend_12_3_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_385_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_365_nasdaq_30m_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_372_nasdaq_30m_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_382_nasdaq_30m_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_386_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_370_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_390_nasdaq_30m_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_368_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_378_nasdaq_30m_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_374_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_388_nasdaq_30m_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_376_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_364_nasdaq_30m_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_380_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_366_nasdaq_30m_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_369_nasdaq_30m_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_381_nasdaq_30m_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_387_nasdaq_30m_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_375_nasdaq_30m_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
