# Alpha_mining — Alpha Mining Daily Summary (2026-12-11)

- **Generated (UTC):** `2026-12-11T12:35:52Z`
- **Models Tested Today:** `587` (`ETHUSDT`: 224, `NASDAQ`: 240, `XAUUSD`: 123) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `2976`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2976` trials = `1.017519`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-11 — 587 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_2390_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +42.9% | +6.1% | 11.7% | 0.62 | 0.66 | 0.64 | +16.4% | 42 | 54.8% | 2.02 | +105.2% |
| `alpha_2391_xauusd_4h_gp_min2_add_neg_vsurge_36_v_0_5_lo` | XAUUSD | 4h | long_only | +0.6% | +0.1% | 0.4% | 0.33 | 0.39 | 0.00 | +0.0% | 2 | 50.0% | 4.00 | +113.3% |
| `alpha_2392_xauusd_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls` | XAUUSD | 1d | long_short | -19.8% | -3.6% | 32.5% | -0.22 | -0.45 | -0.02 | -4.2% | 22 | 31.8% | 0.69 | +105.2% |
| `alpha_2393_xauusd_4h_comp_asymmetric_impulse_ef_agree_so` | XAUUSD | 4h | short_only | -24.1% | -5.4% | 34.4% | -0.64 | -1.16 | -0.11 | -2.9% | 151 | 35.8% | 0.70 | +113.3% |
| `alpha_2394_xauusd_1d_asymmetric_semivariance_60_0_32_momentum_ls` | XAUUSD | 1d | long_short | +12.8% | +2.0% | 34.1% | 0.21 | 0.37 | 0.07 | -1.9% | 27 | 48.1% | 1.30 | +105.2% |
| `alpha_2395_xauusd_1h_fluid_reynolds_breakout_10_36_20_0_45_ls` | XAUUSD | 1h | long_short | -25.9% | -7.2% | 34.8% | -0.53 | -1.21 | 0.49 | +8.3% | 869 | 28.8% | 0.85 | +111.4% |
| `alpha_2396_xauusd_4h_kalman_efficiency_trend_12_3_0_4_3_30_so` | XAUUSD | 4h | short_only | -0.6% | -0.1% | 20.0% | 0.03 | -0.57 | 0.78 | +14.6% | 96 | 34.4% | 1.02 | +113.3% |
| `alpha_2397_xauusd_30m_gp_add_mul_gt10_volr_8_32_s_0_5_lo` | XAUUSD | 30m | long_only | -77.5% | -39.1% | 78.8% | -4.84 | -6.61 | -2.64 | -28.0% | 4,182 | 37.2% | 0.63 | +89.3% |
| `alpha_2398_xauusd_1d_hurst_variance_regime_4_96_0_12_1_6_lo` | XAUUSD | 1d | long_only | -1.7% | -0.3% | 19.6% | -0.00 | -0.36 | 0.50 | +8.6% | 59 | 49.1% | 1.01 | +105.2% |
| `alpha_2399_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 1h | long_short | -86.2% | -39.1% | 87.0% | -3.49 | -4.63 | -1.70 | -30.6% | 3,389 | 27.0% | 0.63 | +111.4% |
| `alpha_2400_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_so` | XAUUSD | 4h | short_only | -22.3% | -4.9% | 28.5% | -0.66 | -0.94 | -0.14 | -2.3% | 378 | 38.4% | 0.77 | +113.3% |
| `alpha_2401_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 5m | long_only | -79.8% | -66.1% | 80.4% | -8.19 | -7.56 | -10.06 | -40.1% | 4,831 | 45.8% | 0.54 | +11.8% |
| `alpha_2402_xauusd_1d_comp_asymmetric_impulse_ef_agree_so` | XAUUSD | 1d | short_only | -7.8% | -1.3% | 20.7% | -0.13 | -0.69 | 0.39 | +7.5% | 30 | 33.3% | 0.75 | +105.2% |
| `alpha_2403_xauusd_4h_liquidity_sweep_reversal_24_0_28_6_lo` | XAUUSD | 4h | long_only | -8.2% | -1.7% | 18.1% | -0.20 | -0.23 | -0.16 | -2.7% | 206 | 47.6% | 0.91 | +113.3% |
| `alpha_2404_xauusd_15m_fluid_reynolds_breakout_10_36_20_0_45_ls` | XAUUSD | 15m | long_short | -63.2% | -33.4% | 65.1% | -3.32 | -3.46 | -3.12 | -28.3% | 2,322 | 22.1% | 0.67 | +64.1% |
| `alpha_2405_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_so` | XAUUSD | 30m | short_only | -94.8% | -62.5% | 94.8% | -8.30 | -11.35 | -4.61 | -48.4% | 4,700 | 21.0% | 0.46 | +89.3% |
| `alpha_2406_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_ls` | XAUUSD | 1h | long_short | -54.9% | -18.1% | 55.6% | -1.98 | -2.85 | -0.12 | -2.1% | 1,480 | 35.3% | 0.67 | +111.4% |
| `alpha_2407_xauusd_15m_damped_oscillator_reversion_36_14_1_0_1_8` | XAUUSD | 15m | short_only | -47.7% | -23.1% | 55.4% | -2.29 | -2.57 | -1.67 | -13.8% | 1,707 | 59.0% | 0.70 | +64.1% |
| `alpha_2408_xauusd_5m_gp_min2_eff_8_mul_ret_8_vsu_0_5_lo` | XAUUSD | 5m | long_only | -77.0% | -63.1% | 77.1% | -15.36 | -16.30 | -13.55 | -34.7% | 3,941 | 17.9% | 0.35 | +11.8% |
| `alpha_2409_xauusd_1d_liquidity_sweep_reversal_60_0_28_6_lo` | XAUUSD | 1d | long_only | +8.2% | +1.3% | 7.7% | 0.30 | 0.47 | 0.13 | +1.2% | 22 | 54.5% | 1.85 | +105.2% |
| `alpha_2410_xauusd_30m_fluid_reynolds_breakout_10_36_20_0_45_so` | XAUUSD | 30m | short_only | -17.9% | -6.4% | 26.4% | -0.80 | -1.64 | 0.25 | +1.9% | 532 | 26.7% | 0.80 | +89.3% |
| `alpha_2411_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | XAUUSD | 4h | long_short | -11.6% | -2.4% | 24.0% | -0.28 | 0.46 | -1.16 | -18.5% | 128 | 54.7% | 0.82 | +113.3% |
| `alpha_2412_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1h | long_short | -41.4% | -12.5% | 60.7% | -0.73 | 0.07 | -1.85 | -41.5% | 1,138 | 65.6% | 0.84 | +111.4% |
| `alpha_2413_xauusd_30m_thermo_entropy_regime_45_1_2_0_25_so` | XAUUSD | 30m | short_only | -42.0% | -16.5% | 43.6% | -2.67 | -4.20 | -0.24 | -2.1% | 764 | 31.5% | 0.52 | +89.3% |
| `alpha_2414_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_so` | XAUUSD | 1d | short_only | -22.5% | -4.2% | 30.8% | -0.52 | -0.50 | -0.63 | -12.9% | 171 | 33.9% | 0.71 | +105.2% |
| `alpha_2415_xauusd_15m_gp_max2_min2_neg_vsurge_36_0_3_ls` | XAUUSD | 15m | long_short | -82.7% | -51.0% | 83.2% | -7.40 | -7.53 | -7.43 | -47.3% | 4,907 | 36.5% | 0.54 | +64.1% |
| `alpha_2416_xauusd_4h_hurst_variance_regime_3_48_0_12_1_6_ls` | XAUUSD | 4h | long_short | -69.1% | -20.9% | 69.5% | -1.82 | -1.67 | -2.15 | -42.1% | 1,280 | 41.1% | 0.69 | +113.3% |
| `alpha_2417_xauusd_1d_asymmetric_semivariance_24_0_22_momentum_lo` | XAUUSD | 1d | long_only | +44.9% | +6.4% | 24.7% | 0.48 | 0.58 | 0.41 | +12.2% | 40 | 42.5% | 1.77 | +105.2% |
| `alpha_2418_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_so` | XAUUSD | 5m | short_only | -78.6% | -64.8% | 78.7% | -9.66 | -8.61 | -13.04 | -40.5% | 3,194 | 15.8% | 0.46 | +11.8% |
| `alpha_2419_xauusd_4h_kalman_efficiency_trend_12_5_0_4_3_30_lo` | XAUUSD | 4h | long_only | +35.3% | +6.2% | 21.2% | 0.54 | 0.42 | 0.75 | +18.0% | 128 | 44.5% | 1.42 | +113.3% |
| `alpha_2420_xauusd_1h_gp_min2_eff_32_mul_ltm05_re_0_3_ls` | XAUUSD | 1h | long_short | -25.3% | -7.0% | 34.4% | -0.66 | -1.78 | 0.24 | +3.1% | 639 | 28.3% | 0.82 | +111.4% |
| `alpha_2421_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_so` | XAUUSD | 15m | short_only | -55.7% | -28.1% | 55.9% | -5.25 | -6.54 | -1.95 | -7.8% | 950 | 22.5% | 0.35 | +64.1% |
| `alpha_2422_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +25.4% | +3.8% | 11.9% | 0.57 | 0.54 | 0.69 | +12.5% | 27 | 70.4% | 2.14 | +105.2% |
| `alpha_2423_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 30m | long_short | -55.0% | -23.3% | 62.5% | -1.66 | -1.33 | -2.25 | -35.3% | 1,835 | 64.0% | 0.78 | +89.3% |
| `alpha_2424_xauusd_5m_kinematic_jerk_momentum_8_5_14_0_12_so` | XAUUSD | 5m | short_only | -99.8% | -98.5% | 99.8% | -32.66 | -31.67 | -35.30 | -85.0% | 15,427 | 18.2% | 0.37 | +11.8% |
| `alpha_2425_xauusd_4h_comp_asymmetric_liquidity_dip_in_lo` | XAUUSD | 4h | long_only | +1.0% | +0.2% | 12.6% | 0.07 | 0.42 | -0.52 | -4.4% | 65 | 50.8% | 1.05 | +113.3% |
| `alpha_2426_xauusd_5m_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 5m | long_short | -81.1% | -67.7% | 81.2% | -11.22 | -10.04 | -14.59 | -44.2% | 3,961 | 18.9% | 0.39 | +11.8% |
| `alpha_2427_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_so` | XAUUSD | 1d | short_only | -11.2% | -2.0% | 15.5% | -0.30 | -0.51 | -0.16 | -3.3% | 32 | 40.6% | 0.52 | +105.2% |
| `alpha_2428_xauusd_4h_liquidity_sweep_reversal_24_0_28_10_lo` | XAUUSD | 4h | long_only | +8.6% | +1.7% | 16.2% | 0.24 | 0.21 | 0.28 | +3.7% | 193 | 52.9% | 1.12 | +113.3% |
| `alpha_2429_ethusdt_4h_gp_min2_min2_neg_vsurge_36_0_5_lo` | ETHUSDT | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -62.7% |
| `alpha_2430_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_so` | ETHUSDT | 1d | short_only | -11.7% | -2.1% | 17.6% | -0.13 | -0.20 | 0.21 | +1.5% | 4 | 50.0% | 0.33 | +165.6% |
| `alpha_2431_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +34.9% | +5.1% | 21.9% | 0.45 | 0.43 | 0.64 | +8.3% | 11 | 63.6% | 2.77 | +165.6% |
| `alpha_2432_ethusdt_4h_kalman_efficiency_trend_12_5_0_25_3_30_so` | ETHUSDT | 4h | short_only | +194.9% | +24.2% | 36.0% | 0.74 | 0.81 | 0.59 | +26.9% | 140 | 40.7% | 1.55 | -62.7% |
| `alpha_2433_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l` | ETHUSDT | 4h | long_only | +83.3% | +12.9% | 46.1% | 0.50 | 0.73 | -0.06 | -13.4% | 110 | 40.9% | 1.38 | -62.7% |
| `alpha_2434_ethusdt_1d_gp_min2_min2_neg_vsurge_36_0_3_ls` | ETHUSDT | 1d | long_short | -81.2% | -24.4% | 91.5% | -0.31 | -0.59 | 0.45 | +20.2% | 130 | 50.0% | 0.85 | +165.6% |
| `alpha_2435_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_so` | ETHUSDT | 1h | short_only | +24.9% | +5.7% | 39.8% | 0.33 | 0.01 | 0.89 | +35.9% | 239 | 36.8% | 1.14 | +20.4% |
| `alpha_2436_ethusdt_1h_comp_asymmetric_vwap_volum_filter_so` | ETHUSDT | 1h | short_only | -47.5% | -14.9% | 50.9% | -0.45 | -0.03 | -1.33 | -41.0% | 544 | 37.7% | 0.89 | +20.4% |
| `alpha_2437_ethusdt_30m_gp_min2_min2_neg_vsurge_12_0_5_lo` | ETHUSDT | 30m | long_only | -8.1% | -2.8% | 8.2% | -1.41 | -1.55 | -1.48 | -0.8% | 16 | 12.5% | 0.06 | -32.7% |
| `alpha_2438_ethusdt_4h_liquidity_sweep_reversal_40_0_38_16_ls` | ETHUSDT | 4h | long_short | -91.9% | -39.5% | 94.7% | -0.77 | -0.75 | -0.81 | -55.3% | 230 | 56.5% | 0.73 | -62.7% |
| `alpha_2439_ethusdt_1d_hurst_variance_regime_8_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -74.6% | -20.5% | 82.9% | -0.38 | -0.08 | -0.97 | -61.9% | 75 | 49.3% | 0.74 | +165.6% |
| `alpha_2440_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | short_only | +8.1% | +1.6% | 35.7% | 0.18 | 0.24 | 0.04 | -2.2% | 175 | 43.4% | 1.08 | -62.7% |
| `alpha_2441_ethusdt_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls` | ETHUSDT | 15m | long_short | -99.9% | -93.8% | 99.9% | -6.47 | -6.11 | -7.47 | -88.3% | 6,962 | 34.5% | 0.65 | -55.9% |
| `alpha_2442_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_s` | ETHUSDT | 1d | short_only | +3.4% | +0.6% | 86.3% | 0.26 | -0.07 | 1.29 | +115.1% | 27 | 51.9% | 1.34 | +165.6% |
| `alpha_2443_ethusdt_4h_comp_asymmetric_liquidity_dip_in_ls` | ETHUSDT | 4h | long_short | +50.4% | +8.5% | 36.5% | 0.44 | 0.41 | 0.53 | +14.9% | 137 | 54.0% | 1.26 | -62.7% |
| `alpha_2444_ethusdt_5m_gp_min2_min2_ltm05_vsurge_3_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -40.1% |
| `alpha_2445_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_so` | ETHUSDT | 1d | short_only | -0.6% | -0.1% | 72.6% | 0.20 | -0.21 | 1.36 | +105.5% | 17 | 41.2% | 1.25 | +165.6% |
| `alpha_2446_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_so` | ETHUSDT | 1d | short_only | -96.6% | -43.1% | 98.9% | 0.38 | 0.49 | -0.47 | -64.8% | 29 | 41.4% | 0.29 | +165.6% |
| `alpha_2447_ethusdt_4h_hurst_variance_regime_4_72_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -80.4% | -27.9% | 82.3% | -0.97 | -1.16 | -0.52 | -24.9% | 565 | 36.3% | 0.75 | -62.7% |
| `alpha_2448_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_t_0_3_ls` | ETHUSDT | 1h | long_short | -83.3% | -36.1% | 85.5% | -1.77 | -1.97 | -1.37 | -38.3% | 1,238 | 42.3% | 0.71 | +20.4% |
| `alpha_2449_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +4.3% | +0.7% | 33.5% | 0.12 | 0.01 | 0.65 | +9.4% | 9 | 55.6% | 1.23 | +165.6% |
| `alpha_2450_ethusdt_1h_comp_asymmetric_ibs_revers_dip_in_ls` | ETHUSDT | 1h | long_short | -86.2% | -39.1% | 87.6% | -1.17 | -0.93 | -1.69 | -58.8% | 2,815 | 53.9% | 0.86 | +20.4% |
| `alpha_2451_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l` | ETHUSDT | 4h | long_only | +71.7% | +11.4% | 55.8% | 0.47 | 0.92 | -0.60 | -34.8% | 93 | 39.8% | 1.38 | -62.7% |
| `alpha_2452_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_so` | ETHUSDT | 1h | short_only | -66.5% | -24.0% | 77.2% | -0.58 | -1.00 | 0.22 | +1.2% | 443 | 29.8% | 0.84 | +20.4% |
| `alpha_2453_ethusdt_15m_gp_min2_diff4_sub_vsurge_36_0_3_ls` | ETHUSDT | 15m | long_short | -99.8% | -92.4% | 99.8% | -5.92 | -5.03 | -9.15 | -89.1% | 6,922 | 42.8% | 0.71 | -55.9% |
| `alpha_2454_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | short_only | +40.1% | +7.0% | 46.2% | 0.37 | 0.45 | 0.20 | +2.4% | 168 | 38.7% | 1.19 | -62.7% |
| `alpha_2455_ethusdt_1d_hurst_variance_regime_8_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -65.0% | -16.1% | 77.9% | -0.33 | -0.15 | -0.65 | -47.7% | 65 | 47.7% | 0.74 | +165.6% |
| `alpha_2456_ethusdt_4h_liquidity_sweep_reversal_60_0_28_6_ls` | ETHUSDT | 4h | long_short | -69.8% | -21.3% | 75.3% | -0.50 | -0.29 | -1.01 | -45.3% | 263 | 52.5% | 0.81 | -62.7% |
| `alpha_2457_ethusdt_30m_gp_ema20_min2_eff_8_sub_ret_0_5_lo` | ETHUSDT | 30m | long_only | +8.1% | +2.6% | 1.0% | 0.65 | 0.78 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | -32.7% |
| `alpha_2458_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_s` | ETHUSDT | 1d | short_only | +99.5% | +12.2% | 72.9% | 0.48 | 0.38 | 0.82 | +59.0% | 24 | 45.8% | 1.86 | +165.6% |
| `alpha_2459_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | -11.7% | -2.5% | 62.1% | 0.18 | 0.13 | 0.28 | +3.9% | 495 | 41.0% | 1.05 | -62.7% |
| `alpha_2460_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_so` | ETHUSDT | 1d | short_only | -22.3% | -4.1% | 67.9% | 0.10 | -0.33 | 1.27 | +102.6% | 27 | 33.3% | 1.11 | +165.6% |
| `alpha_2461_ethusdt_5m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo` | ETHUSDT | 5m | long_only | +0.3% | +0.2% | 2.7% | 0.12 | -0.42 | 1.51 | +1.3% | 7 | 42.9% | 1.15 | -40.1% |
| `alpha_2462_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_so` | ETHUSDT | 1d | short_only | -76.0% | -21.2% | 85.4% | -0.56 | -0.74 | 0.01 | -4.5% | 50 | 48.0% | 0.55 | +165.6% |
| `alpha_2463_ethusdt_4h_kalman_efficiency_trend_28_8_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +104.3% | +15.4% | 54.8% | 0.53 | 0.47 | 0.70 | +41.2% | 161 | 39.1% | 1.32 | -62.7% |
| `alpha_2464_ethusdt_1h_comp_asymmetric_impulse_ef_agree_so` | ETHUSDT | 1h | short_only | -38.7% | -11.5% | 45.2% | -0.32 | -0.49 | 0.07 | -1.7% | 490 | 39.2% | 0.92 | +20.4% |
| `alpha_2465_ethusdt_4h_hurst_variance_regime_4_72_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -68.4% | -20.6% | 73.1% | -0.86 | -1.12 | -0.22 | -11.2% | 389 | 34.2% | 0.73 | -62.7% |
| `alpha_2466_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +96.8% | +12.0% | 37.3% | 0.55 | 0.45 | 0.74 | +39.0% | 31 | 54.8% | 1.90 | +165.6% |
| `alpha_2467_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_so` | ETHUSDT | 1h | short_only | -53.5% | -17.4% | 68.8% | -0.39 | -0.78 | 0.35 | +7.5% | 370 | 32.2% | 0.88 | +20.4% |
| `alpha_2468_ethusdt_30m_gp_mul_mul_gt05_vsurge_20_v_0_5_lo` | ETHUSDT | 30m | long_only | -80.0% | -41.4% | 80.1% | -2.24 | -1.90 | -3.10 | -46.1% | 1,539 | 40.6% | 0.70 | -32.7% |
| `alpha_2469_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_l` | ETHUSDT | 4h | long_only | +131.6% | +18.3% | 53.0% | 0.61 | 0.74 | 0.21 | +2.1% | 65 | 36.9% | 1.62 | -62.7% |
| `alpha_2470_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_so` | ETHUSDT | 1d | short_only | +7.8% | +1.3% | 55.2% | 0.20 | -0.13 | 0.89 | +58.2% | 41 | 46.3% | 1.21 | +165.6% |
| `alpha_2471_ethusdt_15m_gp_min2_gt05_vsurge_20_neg_0_3_ls` | ETHUSDT | 15m | long_short | -100.0% | -99.2% | 100.0% | -10.65 | -10.18 | -12.25 | -96.9% | 11,288 | 46.6% | 0.57 | -55.9% |
| `alpha_2472_ethusdt_4h_liquidity_sweep_reversal_60_0_28_10_ls` | ETHUSDT | 4h | long_short | -87.7% | -34.3% | 88.2% | -0.76 | -0.67 | -0.99 | -53.4% | 218 | 56.4% | 0.72 | -62.7% |
| `alpha_2473_ethusdt_1d_hurst_variance_regime_8_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -82.9% | -25.5% | 86.8% | -0.77 | -0.75 | -0.83 | -52.9% | 49 | 36.7% | 0.44 | +165.6% |
| `alpha_2474_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_short | +7.9% | +1.5% | 43.8% | 0.21 | 0.39 | -0.29 | -17.3% | 363 | 42.1% | 1.07 | -62.7% |
| `alpha_2475_ethusdt_5m_gp_min2_volr_8_32_vsurge_36_0_5_lo` | ETHUSDT | 5m | long_only | -60.5% | -46.7% | 61.4% | -3.16 | -3.68 | -2.17 | -19.5% | 892 | 36.3% | 0.64 | -40.1% |
| `alpha_2476_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_s` | ETHUSDT | 1d | short_only | +342.3% | +28.2% | 45.5% | 0.88 | 0.88 | 0.88 | +63.7% | 17 | 58.8% | 4.29 | +165.6% |
| `alpha_2477_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_so` | ETHUSDT | 1h | short_only | -29.6% | -8.4% | 56.3% | -0.11 | -0.58 | 0.75 | +29.3% | 297 | 33.7% | 0.95 | +20.4% |
| `alpha_2478_ethusdt_1h_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 1h | long_short | -34.1% | -9.9% | 44.1% | -0.51 | -0.71 | 0.00 | -1.7% | 231 | 47.2% | 0.84 | +20.4% |
| `alpha_2479_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_so` | ETHUSDT | 1d | short_only | -89.5% | -31.4% | 93.1% | -0.27 | -0.21 | -0.59 | -41.5% | 42 | 38.1% | 0.44 | +165.6% |
| `alpha_2480_ethusdt_4h_hurst_variance_regime_4_72_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -47.1% | -12.0% | 54.7% | -0.57 | -0.78 | -0.01 | -2.7% | 269 | 34.6% | 0.78 | -62.7% |
| `alpha_2481_ethusdt_1h_gp_add_mul_min2_eff_32_ret_0_3_ls` | ETHUSDT | 1h | long_short | -16.8% | -4.5% | 33.6% | -0.12 | 0.03 | -0.47 | -13.4% | 703 | 35.9% | 0.97 | +20.4% |
| `alpha_2482_ethusdt_4h_comp_asymmetric_ibs_revers_dip_in_ls` | ETHUSDT | 4h | long_short | -54.6% | -14.6% | 75.6% | -0.18 | -0.19 | -0.14 | -19.9% | 798 | 53.0% | 0.95 | -62.7% |
| `alpha_2483_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 1d | short_only | -32.1% | -6.3% | 63.7% | -0.02 | -0.31 | 0.70 | +36.9% | 34 | 41.2% | 0.88 | +165.6% |
| `alpha_2484_ethusdt_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo` | ETHUSDT | 30m | long_only | +15.1% | +4.8% | 3.2% | 0.83 | 1.04 | -0.28 | -0.5% | 7 | 71.4% | 9.85 | -32.7% |
| `alpha_2485_ethusdt_4h_kalman_efficiency_trend_28_8_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +186.2% | +23.4% | 47.9% | 0.66 | 0.65 | 0.68 | +37.5% | 139 | 37.4% | 1.43 | -62.7% |
| `alpha_2486_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_s` | ETHUSDT | 1d | short_only | +245.1% | +23.0% | 47.2% | 0.78 | 0.59 | 1.11 | +101.1% | 15 | 60.0% | 4.66 | +165.6% |
| `alpha_2487_ethusdt_5m_gp_sub_ret_32_ema20_vsurge_0_5_lo` | ETHUSDT | 5m | long_only | -65.0% | -50.9% | 68.5% | -3.29 | -3.04 | -4.17 | -27.4% | 1,029 | 33.1% | 0.69 | -40.1% |
| `alpha_2488_ethusdt_4h_liquidity_sweep_reversal_60_0_28_16_ls` | ETHUSDT | 4h | long_short | -90.9% | -38.1% | 92.5% | -0.75 | -0.70 | -0.89 | -53.4% | 192 | 55.7% | 0.72 | -62.7% |
| `alpha_2489_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_so` | ETHUSDT | 1d | short_only | -26.5% | -5.0% | 76.3% | 0.09 | -0.28 | 1.11 | +84.5% | 23 | 34.8% | 1.07 | +165.6% |
| `alpha_2490_ethusdt_1h_comp_asymmetric_liquidity_dip_in_lo` | ETHUSDT | 1h | long_only | -11.5% | -3.0% | 25.5% | -0.13 | -0.14 | -0.11 | -3.5% | 231 | 49.8% | 0.96 | +20.4% |
| `alpha_2491_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | ETHUSDT | 4h | long_short | +44.9% | +7.7% | 50.7% | 0.38 | 0.63 | -0.23 | -20.0% | 345 | 39.7% | 1.13 | -62.7% |
| `alpha_2492_ethusdt_1d_hurst_variance_regime_8_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -76.1% | -21.2% | 84.2% | -0.51 | -0.31 | -0.86 | -56.8% | 70 | 38.6% | 0.57 | +165.6% |
| `alpha_2493_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls` | ETHUSDT | 15m | long_short | -94.2% | -68.5% | 96.1% | -2.04 | -2.35 | -1.18 | -36.0% | 1,385 | 53.2% | 0.75 | -55.9% |
| `alpha_2494_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_s` | ETHUSDT | 4h | short_only | -51.2% | -13.4% | 86.5% | -0.08 | -0.59 | 1.25 | +94.7% | 116 | 35.3% | 0.96 | -62.7% |
| `alpha_2495_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_so` | ETHUSDT | 1h | short_only | -60.9% | -21.0% | 71.4% | -0.45 | -0.81 | 0.23 | +1.3% | 444 | 29.5% | 0.88 | +20.4% |
| `alpha_2496_ethusdt_1d_comp_kalman_eff_donchian_b_filter_so` | ETHUSDT | 1d | short_only | -0.7% | -0.1% | 68.3% | 0.15 | -0.44 | 1.26 | +100.2% | 22 | 36.4% | 1.22 | +165.6% |
| `alpha_2497_ethusdt_4h_hurst_variance_regime_4_96_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -70.4% | -21.6% | 76.8% | -0.72 | -0.86 | -0.41 | -20.6% | 485 | 39.0% | 0.79 | -62.7% |
| `alpha_2498_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_so` | ETHUSDT | 1d | short_only | -94.7% | -38.8% | 98.2% | 0.38 | 0.48 | -0.57 | -51.1% | 30 | 46.7% | 0.34 | +165.6% |
| `alpha_2499_ethusdt_30m_gp_min2_diff4_sub_vsurge_36_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -32.7% |
| `alpha_2500_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +289.3% | +25.5% | 45.7% | 0.79 | 0.68 | 1.04 | +83.0% | 79 | 51.9% | 1.86 | +165.6% |
| `alpha_2501_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_w_0_3_ls` | ETHUSDT | 1h | long_short | -45.3% | -14.0% | 47.1% | -1.18 | -0.93 | -1.86 | -22.1% | 520 | 41.5% | 0.71 | +20.4% |
| `alpha_2502_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_s` | ETHUSDT | 4h | short_only | +65.5% | +10.6% | 61.2% | 0.45 | 0.15 | 1.17 | +81.9% | 93 | 37.6% | 1.35 | -62.7% |
| `alpha_2503_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo` | ETHUSDT | 1h | long_only | -25.8% | -7.2% | 50.2% | -0.10 | 0.36 | -1.23 | -37.8% | 278 | 32.7% | 0.97 | +20.4% |
| `alpha_2504_ethusdt_15m_gp_mul_fundz_21_max2_ret_8_0_3_ls` | ETHUSDT | 15m | long_short | -100.0% | -95.5% | 100.0% | -7.87 | -6.90 | -10.95 | -92.9% | 7,754 | 37.7% | 0.62 | -55.9% |
| `alpha_2505_ethusdt_4h_comp_heiken_ma_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | +21.5% | +4.0% | 44.0% | 0.28 | 0.49 | -0.31 | -16.2% | 210 | 40.5% | 1.13 | -62.7% |
| `alpha_2506_ethusdt_1d_hurst_variance_regime_8_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -67.1% | -16.9% | 79.0% | -0.43 | -0.08 | -0.99 | -58.6% | 53 | 43.4% | 0.59 | +165.6% |
| `alpha_2507_ethusdt_4h_liquidity_sweep_reversal_60_0_38_6_ls` | ETHUSDT | 4h | long_short | -66.2% | -19.5% | 73.4% | -0.51 | -0.37 | -0.82 | -38.3% | 248 | 52.4% | 0.81 | -62.7% |
| `alpha_2508_ethusdt_1h_comp_asymmetric_donchian_b_filter_so` | ETHUSDT | 1h | short_only | -44.6% | -13.8% | 56.0% | -0.28 | -0.54 | 0.16 | -1.4% | 351 | 36.8% | 0.91 | +20.4% |
| `alpha_2509_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | +0.7% | +1.1% | 6.4% | 0.15 | 0.00 | 0.28 | +0.7% | 3 | 33.3% | 1.26 | +11.9% |
| `alpha_2510_nasdaq_4h_gp_min2_min2_ema8_volr_6_24_0_45_so` | NASDAQ | 4h | short_only | -23.0% | -31.9% | 24.7% | -1.83 | -2.84 | -0.21 | -1.7% | 134 | 50.0% | 0.66 | +11.8% |
| `alpha_2511_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_ls` | NASDAQ | 1d | long_short | +8.8% | +13.3% | 4.1% | 1.34 | 0.90 | 2.03 | +5.5% | 6 | 66.7% | 4.45 | +11.9% |
| `alpha_2512_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_so` | NASDAQ | 4h | short_only | +0.4% | +0.6% | 12.6% | 0.13 | 0.15 | 0.12 | -0.1% | 14 | 50.0% | 1.07 | +11.8% |
| `alpha_2513_nasdaq_1h_comp_asymmetric_impulse_ef_agree_so` | NASDAQ | 1h | short_only | -14.9% | -21.1% | 15.5% | -1.95 | -3.14 | -0.14 | -0.6% | 93 | 34.4% | 0.60 | +11.6% |
| `alpha_2514_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_ls` | NASDAQ | 4h | long_short | -12.7% | -18.2% | 22.4% | -0.99 | -2.35 | 1.05 | +4.6% | 51 | 43.1% | 0.69 | +11.8% |
| `alpha_2515_nasdaq_30m_gp_min2_ema8_zs24_ret_4_min_0_5_lo` | NASDAQ | 30m | long_only | +0.1% | +0.1% | 0.0% | 1.22 | 1.46 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +11.6% |
| `alpha_2516_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_so` | NASDAQ | 1d | short_only | -3.5% | -5.2% | 12.0% | -0.21 | -1.80 | 1.41 | +7.3% | 3 | 33.3% | 0.71 | +11.9% |
| `alpha_2517_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +11.9% |
| `alpha_2518_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +6.8% | +10.2% | 10.1% | 0.72 | 0.79 | 0.60 | +1.9% | 54 | 48.1% | 1.25 | +11.8% |
| `alpha_2519_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo` | NASDAQ | 1h | long_only | -5.1% | -7.5% | 13.4% | -0.60 | 0.23 | -3.12 | -6.1% | 58 | 39.7% | 0.82 | +11.6% |
| `alpha_2520_nasdaq_5m_gp_max2_ema20_ret_4_max2_gt_0_5_lo` | NASDAQ | 5m | long_only | -63.8% | -77.6% | 66.0% | -9.14 | -10.14 | -7.60 | -26.3% | 922 | 24.1% | 0.41 | +11.6% |
| `alpha_2521_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_so` | NASDAQ | 1d | short_only | +3.9% | +5.8% | 7.2% | 0.45 | 0.00 | 0.82 | +3.9% | 1 | 100.0% | 999.00 | +11.9% |
| `alpha_2522_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_ls` | NASDAQ | 4h | long_short | -25.0% | -34.6% | 27.2% | -3.65 | -3.96 | -3.18 | -8.6% | 142 | 29.6% | 0.46 | +11.8% |
| `alpha_2523_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_so` | NASDAQ | 1d | short_only | -4.2% | -6.1% | 11.0% | -0.36 | -0.95 | 1.91 | +3.7% | 3 | 66.7% | 0.55 | +11.9% |
| `alpha_2524_nasdaq_15m_gp_min2_add_min2_ret_8_vsur_0_3_ls` | NASDAQ | 15m | long_short | -87.5% | -95.3% | 87.6% | -13.89 | -17.39 | -8.95 | -39.7% | 2,024 | 20.8% | 0.36 | +11.8% |
| `alpha_2525_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_lo` | NASDAQ | 4h | long_only | +0.3% | +0.4% | 2.5% | 0.16 | 1.06 | -1.37 | -1.0% | 4 | 50.0% | 1.18 | +11.8% |
| `alpha_2526_nasdaq_1h_gp_mul_add_ret_4_tanh_ret_4_0_3_ls` | NASDAQ | 1h | long_short | -43.3% | -56.6% | 44.2% | -5.93 | -7.57 | -3.68 | -12.8% | 474 | 31.0% | 0.50 | +11.6% |
| `alpha_2527_nasdaq_4h_kalman_efficiency_trend_28_3_0_55_3_30_ls` | NASDAQ | 4h | long_short | -8.2% | -11.9% | 16.7% | -0.96 | 0.85 | -3.69 | -11.7% | 16 | 43.8% | 0.59 | +11.8% |
| `alpha_2528_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | -5.5% | -8.1% | 11.4% | -0.62 | 0.00 | -1.13 | -5.5% | 3 | 33.3% | 0.15 | +11.9% |
| `alpha_2529_nasdaq_1h_comp_asymmetric_vwap_volum_filter_lo` | NASDAQ | 1h | long_only | -11.9% | -17.0% | 14.8% | -2.08 | -1.27 | -3.81 | -7.1% | 106 | 34.9% | 0.63 | +11.6% |
| `alpha_2530_nasdaq_1d_hurst_variance_regime_8_96_0_2_2_0_ls` | NASDAQ | 1d | long_short | +14.6% | +22.2% | 2.3% | 2.61 | 1.74 | 3.99 | +9.4% | 5 | 100.0% | 999.00 | +11.9% |
| `alpha_2531_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_lo` | NASDAQ | 4h | long_only | -1.9% | -2.8% | 21.2% | -0.05 | 1.05 | -1.42 | -8.3% | 12 | 41.7% | 0.94 | +11.8% |
| `alpha_2532_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_so` | NASDAQ | 1h | short_only | -8.0% | -11.5% | 12.7% | -0.70 | -1.15 | 0.08 | -0.0% | 72 | 33.3% | 0.77 | +11.6% |
| `alpha_2533_nasdaq_30m_gp_min2_diff4_add_fundz_9_r_0_5_lo` | NASDAQ | 30m | long_only | -0.0% | -0.1% | 1.0% | -0.05 | 0.92 | -1.09 | -0.4% | 10 | 50.0% | 0.97 | +11.6% |
| `alpha_2534_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_so` | NASDAQ | 4h | short_only | -2.6% | -3.9% | 18.3% | -0.15 | -1.77 | 2.59 | +11.0% | 30 | 56.7% | 0.94 | +11.8% |
| `alpha_2535_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_so` | NASDAQ | 1d | short_only | -1.8% | -2.6% | 8.0% | -0.13 | 0.00 | -0.23 | -1.8% | 1 | 0.0% | 0.00 | +11.9% |
| `alpha_2536_nasdaq_5m_gp_sub_add_tanh_ret_32_wick_0_5_lo` | NASDAQ | 5m | long_only | -6.8% | -9.9% | 7.0% | -6.70 | -6.50 | -7.32 | -2.8% | 79 | 13.9% | 0.12 | +11.6% |
| `alpha_2537_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_short | +13.3% | +20.2% | 4.3% | 1.84 | 1.52 | 2.44 | +6.4% | 35 | 57.1% | 2.09 | +11.8% |
| `alpha_2538_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_so` | NASDAQ | 1d | short_only | -3.3% | -4.9% | 9.3% | -0.50 | -0.48 | -0.77 | -0.7% | 5 | 40.0% | 0.60 | +11.9% |
| `alpha_2539_nasdaq_4h_hurst_variance_regime_4_72_0_12_1_6_lo` | NASDAQ | 4h | long_only | -15.0% | -21.3% | 18.6% | -2.04 | -1.79 | -2.54 | -6.6% | 93 | 33.3% | 0.53 | +11.8% |
| `alpha_2540_nasdaq_15m_gp_mul_add_wick_1_zs24_ret_0_3_ls` | NASDAQ | 15m | long_short | -90.1% | -96.7% | 90.1% | -22.52 | -26.12 | -17.32 | -48.2% | 2,164 | 14.8% | 0.24 | +11.8% |
| `alpha_2541_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_so` | NASDAQ | 1d | short_only | -7.8% | -11.2% | 9.9% | -0.71 | -1.70 | 0.16 | +0.2% | 8 | 37.5% | 0.30 | +11.9% |
| `alpha_2542_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_lo` | NASDAQ | 1h | long_only | -4.8% | -7.0% | 16.6% | -0.44 | 0.57 | -2.61 | -7.9% | 82 | 34.1% | 0.88 | +11.6% |
| `alpha_2543_nasdaq_4h_comp_asymmetric_liquidity_dip_in_ls` | NASDAQ | 4h | long_short | -4.3% | -6.3% | 7.0% | -0.46 | -1.10 | 0.28 | +0.7% | 15 | 46.7% | 0.65 | +11.8% |
| `alpha_2544_nasdaq_1d_gp_diff4_add_ema8_wick_4_vs_0_3_ls` | NASDAQ | 1d | long_short | -29.8% | -40.6% | 34.3% | -2.29 | -0.07 | -5.87 | -28.8% | 64 | 48.4% | 0.51 | +11.9% |
| `alpha_2545_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_so` | NASDAQ | 1d | short_only | +3.4% | +5.0% | 9.2% | 0.38 | -0.87 | 1.38 | +7.2% | 2 | 50.0% | 2.02 | +11.9% |
| `alpha_2546_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_lo` | NASDAQ | 4h | long_only | +1.8% | +2.7% | 8.5% | 0.29 | 1.59 | -1.92 | -5.4% | 15 | 53.3% | 1.22 | +11.8% |
| `alpha_2547_nasdaq_1h_comp_asymmetric_donchian_b_filter_so` | NASDAQ | 1h | short_only | +2.5% | +3.6% | 6.7% | 0.32 | -0.31 | 1.25 | +4.6% | 58 | 39.7% | 1.13 | +11.6% |
| `alpha_2548_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -2.0% | -3.0% | 8.7% | -0.14 | -0.87 | 0.56 | +2.0% | 5 | 40.0% | 0.58 | +11.9% |
| `alpha_2549_nasdaq_30m_gp_min2_ema20_vsurge_20_ret_0_5_lo` | NASDAQ | 30m | long_only | -20.9% | -29.1% | 23.2% | -4.42 | -5.47 | -2.87 | -5.6% | 199 | 27.1% | 0.49 | +11.6% |
| `alpha_2550_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_ls` | NASDAQ | 4h | long_short | -7.4% | -10.7% | 20.3% | -0.43 | -1.95 | 1.76 | +9.6% | 44 | 61.4% | 0.84 | +11.8% |
| `alpha_2551_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_so` | NASDAQ | 1d | short_only | +10.7% | +16.2% | 4.0% | 1.40 | -0.21 | 3.10 | +11.5% | 8 | 75.0% | 3.83 | +11.9% |
| `alpha_2552_nasdaq_4h_kalman_efficiency_trend_28_5_0_25_3_30_ls` | NASDAQ | 4h | long_short | -4.0% | -5.8% | 17.3% | -0.20 | -0.05 | -0.43 | -3.0% | 27 | 29.6% | 0.90 | +11.8% |
| `alpha_2553_nasdaq_5m_gp_mul_add_sub_ret_8_vsurge_0_5_lo` | NASDAQ | 5m | long_only | -47.9% | -61.7% | 47.9% | -22.51 | -24.32 | -19.05 | -16.6% | 654 | 5.0% | 0.06 | +11.6% |
| `alpha_2554_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_thrust` | NASDAQ | 4h | short_only | -0.4% | -0.5% | 7.5% | 0.03 | -0.30 | 0.55 | +1.6% | 30 | 43.3% | 1.01 | +11.8% |
| `alpha_2555_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_so` | NASDAQ | 1d | short_only | -5.0% | -7.2% | 7.8% | -0.59 | -0.70 | -0.19 | -0.2% | 5 | 40.0% | 0.34 | +11.9% |
| `alpha_2556_nasdaq_1h_gp_ema8_sub_mul_ret_8_vsurg_0_3_ls` | NASDAQ | 1h | long_short | -19.6% | -27.5% | 21.2% | -1.67 | -1.98 | -1.28 | -6.5% | 197 | 40.1% | 0.73 | +11.6% |
| `alpha_2557_nasdaq_4h_hurst_variance_regime_4_72_0_16_1_8_lo` | NASDAQ | 4h | long_only | -11.8% | -16.9% | 16.4% | -1.83 | -1.86 | -1.86 | -4.7% | 77 | 31.2% | 0.56 | +11.8% |
| `alpha_2558_nasdaq_1h_comp_asymmetric_liquidity_dip_in_lo` | NASDAQ | 1h | long_only | -0.6% | -0.9% | 5.9% | -0.12 | 1.00 | -1.97 | -3.1% | 36 | 41.7% | 0.96 | +11.6% |
| `alpha_2559_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 1d | short_only | +0.3% | +0.5% | 12.1% | 0.13 | -1.19 | 2.23 | +12.0% | 4 | 50.0% | 1.15 | +11.9% |
| `alpha_2560_nasdaq_15m_gp_mul_add_ret_8_tanh_ret_8_0_3_ls` | NASDAQ | 15m | long_short | -89.6% | -96.4% | 89.6% | -22.15 | -25.07 | -17.58 | -47.5% | 2,079 | 14.9% | 0.23 | +11.8% |
| `alpha_2561_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_lo` | NASDAQ | 1h | long_only | -5.5% | -8.0% | 17.5% | -0.54 | 0.22 | -2.17 | -6.4% | 76 | 34.2% | 0.86 | +11.6% |
| `alpha_2562_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -5.8% | -8.5% | 9.3% | -0.53 | -0.87 | -0.30 | -1.9% | 4 | 50.0% | 0.29 | +11.9% |
| `alpha_2563_nasdaq_4h_asymmetric_semivariance_36_0_32_momentum_so` | NASDAQ | 4h | short_only | +11.8% | +17.8% | 7.2% | 0.97 | 0.33 | 1.95 | +9.8% | 13 | 61.5% | 3.06 | +11.8% |
| `alpha_2564_nasdaq_30m_gp_mul_add_tanh_ret_32_wick_0_5_lo` | NASDAQ | 30m | long_only | -2.6% | -3.8% | 3.1% | -2.77 | -3.58 | -0.31 | -0.1% | 38 | 26.3% | 0.35 | +11.6% |
| `alpha_2565_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_so` | NASDAQ | 1d | short_only | +1.8% | +2.7% | 0.8% | 1.02 | 1.35 | 1.22 | +1.1% | 3 | 66.7% | 7.52 | +11.9% |
| `alpha_2566_nasdaq_4h_comp_asymmetric_ibs_revers_dip_in_ls` | NASDAQ | 4h | long_short | +5.1% | +7.6% | 7.5% | 0.55 | 0.08 | 1.16 | +4.9% | 124 | 54.8% | 1.14 | +11.8% |
| `alpha_2567_nasdaq_4h_liquidity_sweep_reversal_60_0_28_6_lo` | NASDAQ | 4h | long_only | -2.5% | -3.7% | 7.2% | -0.39 | 0.89 | -2.28 | -5.4% | 19 | 47.4% | 0.78 | +11.8% |
| `alpha_2568_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_so` | NASDAQ | 1d | short_only | +1.4% | +2.0% | 9.4% | 0.21 | -1.48 | 1.38 | +7.2% | 2 | 50.0% | 1.33 | +11.9% |
| `alpha_2569_nasdaq_5m_gp_add_fundz_42_mul_eff_16_0_5_lo` | NASDAQ | 5m | long_only | -54.7% | -68.9% | 55.4% | -12.07 | -15.69 | -7.36 | -17.1% | 818 | 14.3% | 0.28 | +11.6% |
| `alpha_2570_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_ls` | NASDAQ | 1h | long_short | -39.2% | -51.9% | 40.4% | -5.34 | -6.56 | -3.11 | -9.5% | 574 | 40.4% | 0.57 | +11.6% |
| `alpha_2571_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | long_short | +13.5% | +20.6% | 4.6% | 1.65 | 1.19 | 2.62 | +6.9% | 35 | 60.0% | 2.08 | +11.8% |
| `alpha_2572_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_so` | NASDAQ | 1d | short_only | -4.2% | -6.2% | 10.8% | -0.41 | -1.06 | 1.91 | +3.7% | 4 | 50.0% | 0.54 | +11.9% |
| `alpha_2573_nasdaq_15m_gp_mul_ema20_ret_32_vsurge_0_3_ls` | NASDAQ | 15m | long_short | -94.3% | -98.5% | 94.3% | -25.25 | -28.19 | -20.49 | -56.0% | 2,823 | 17.9% | 0.26 | +11.8% |
| `alpha_2574_nasdaq_4h_hurst_variance_regime_4_72_0_2_2_0_lo` | NASDAQ | 4h | long_only | -12.3% | -17.6% | 14.4% | -2.25 | -2.07 | -2.62 | -5.1% | 62 | 32.3% | 0.45 | +11.8% |
| `alpha_2575_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_so` | NASDAQ | 1h | short_only | -4.1% | -5.9% | 11.1% | -0.33 | -0.41 | -0.20 | -1.1% | 58 | 41.4% | 0.85 | +11.6% |
| `alpha_2576_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 1d | short_only | -1.5% | -2.1% | 13.7% | -0.01 | -1.52 | 2.36 | +12.0% | 3 | 33.3% | 0.99 | +11.9% |
| `alpha_2577_nasdaq_1d_comp_kalman_eff_donchian_b_filter_so` | NASDAQ | 1d | short_only | +4.3% | +6.5% | 7.0% | 0.49 | -0.32 | 1.16 | +5.5% | 2 | 50.0% | 5.06 | +11.9% |
| `alpha_2578_nasdaq_4h_kalman_efficiency_trend_28_5_0_4_3_30_ls` | NASDAQ | 4h | long_short | -5.5% | -8.0% | 19.9% | -0.32 | -0.18 | -0.53 | -3.6% | 24 | 33.3% | 0.83 | +11.8% |
| `alpha_2579_nasdaq_30m_gp_sub_fundz_21_mul_gt05_vo_0_5_lo` | NASDAQ | 30m | long_only | -3.8% | -5.6% | 15.1% | -0.35 | 0.32 | -1.72 | -5.3% | 147 | 45.6% | 0.93 | +11.6% |
| `alpha_2580_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | long_short | +3.5% | +5.1% | 4.3% | 0.55 | -0.21 | 1.38 | +4.2% | 2 | 50.0% | 5.70 | +11.9% |
| `alpha_2581_nasdaq_4h_liquidity_sweep_reversal_60_0_28_10_lo` | NASDAQ | 4h | long_only | -3.2% | -4.6% | 8.3% | -0.44 | 0.56 | -1.78 | -4.9% | 15 | 46.7% | 0.75 | +11.8% |
| `alpha_2582_nasdaq_1h_gp_diff4_sub_vsurge_36_eff_0_3_ls` | NASDAQ | 1h | long_short | -67.7% | -81.1% | 68.3% | -7.87 | -7.71 | -8.41 | -35.4% | 1,135 | 35.1% | 0.53 | +11.6% |
| `alpha_2583_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_so` | NASDAQ | 1d | short_only | +2.1% | +3.1% | 0.6% | 1.18 | 1.35 | 1.53 | +1.4% | 2 | 100.0% | 999.00 | +11.9% |
| `alpha_2584_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_so` | NASDAQ | 4h | short_only | +11.4% | +17.2% | 7.2% | 0.97 | 0.22 | 2.06 | +10.3% | 10 | 70.0% | 3.72 | +11.8% |
| `alpha_2585_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_lo` | NASDAQ | 1h | long_only | -15.9% | -22.5% | 17.2% | -2.67 | -2.49 | -3.08 | -7.0% | 268 | 41.4% | 0.62 | +11.6% |
| `alpha_2586_nasdaq_5m_gp_min2_diff4_sub_ret_8_eff_0_5_lo` | NASDAQ | 5m | long_only | -4.0% | -5.8% | 4.0% | -2.84 | -2.04 | -4.35 | -3.0% | 25 | 16.0% | 0.14 | +11.6% |
| `alpha_2587_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_lo` | NASDAQ | 1h | long_only | -7.7% | -11.1% | 17.1% | -0.85 | 0.17 | -3.37 | -8.2% | 65 | 33.9% | 0.77 | +11.6% |
| `alpha_2588_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_short | +9.9% | +15.0% | 7.8% | 1.07 | 2.42 | -0.88 | -3.5% | 55 | 50.9% | 1.42 | +11.8% |
| `alpha_2589_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +36.4% | +5.3% | 11.7% | 0.69 | 0.59 | 0.90 | +19.9% | 23 | 73.9% | 3.38 | +97.3% |
| `alpha_2590_xauusd_4h_gp_diff4_mul_ltm05_ret_16_m_0_5_lo` | XAUUSD | 4h | long_only | -6.9% | -1.4% | 18.2% | -0.25 | 0.21 | -0.78 | -9.1% | 356 | 47.8% | 0.92 | +105.0% |
| `alpha_2591_xauusd_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls` | XAUUSD | 1d | long_short | +23.9% | +3.6% | 35.0% | 0.31 | -0.34 | 1.13 | +50.7% | 34 | 35.3% | 1.45 | +97.3% |
| `alpha_2592_xauusd_4h_comp_asymmetric_donchian_b_filter_so` | XAUUSD | 4h | short_only | -14.8% | -3.1% | 29.6% | -0.28 | -0.79 | 0.35 | +6.0% | 97 | 39.2% | 0.81 | +105.0% |
| `alpha_2593_xauusd_1d_asymmetric_semivariance_60_0_42_momentum_ls` | XAUUSD | 1d | long_short | -6.0% | -1.0% | 39.1% | 0.00 | 0.19 | -0.17 | -11.0% | 22 | 45.5% | 0.97 | +97.3% |
| `alpha_2594_xauusd_4h_liquidity_sweep_reversal_24_0_28_16_lo` | XAUUSD | 4h | long_only | -6.4% | -1.3% | 23.3% | -0.08 | -0.17 | 0.07 | -0.0% | 159 | 52.2% | 0.96 | +105.0% |
| `alpha_2595_xauusd_1d_fluid_reynolds_breakout_10_36_20_0_45_so` | XAUUSD | 1d | short_only | -18.8% | -3.4% | 21.0% | -0.60 | -0.82 | -0.58 | -9.6% | 31 | 29.0% | 0.29 | +97.3% |
| `alpha_2596_xauusd_30m_gp_zs24_min2_eff_8_mul_ret_0_5_lo` | XAUUSD | 30m | long_only | -92.7% | -58.0% | 92.8% | -5.93 | -8.19 | -3.43 | -46.8% | 5,563 | 33.6% | 0.62 | +82.0% |
| `alpha_2597_xauusd_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 1h | long_short | -43.9% | -13.5% | 58.6% | -0.82 | -0.21 | -1.68 | -38.5% | 964 | 65.8% | 0.81 | +103.2% |
| `alpha_2598_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_so` | XAUUSD | 4h | short_only | +6.1% | +1.2% | 11.5% | 0.19 | -0.30 | 0.76 | +13.5% | 70 | 38.6% | 1.19 | +105.0% |
| `alpha_2599_xauusd_1d_hurst_variance_regime_4_96_0_16_1_8_lo` | XAUUSD | 1d | long_only | +4.2% | +0.7% | 15.0% | 0.14 | -0.19 | 0.65 | +9.7% | 44 | 45.5% | 1.15 | +97.3% |
| `alpha_2600_xauusd_30m_thermo_entropy_regime_45_1_2_0_25_ls` | XAUUSD | 30m | long_short | -73.6% | -35.7% | 74.0% | -3.13 | -3.85 | -0.78 | -6.9% | 1,698 | 31.1% | 0.50 | +82.0% |
| `alpha_2601_xauusd_5m_kinematic_jerk_momentum_12_6_14_0_15_so` | XAUUSD | 5m | short_only | -99.0% | -95.7% | 99.0% | -26.22 | -24.75 | -30.48 | -76.5% | 11,128 | 17.8% | 0.37 | +7.5% |
| `alpha_2602_xauusd_15m_fluid_reynolds_breakout_8_28_20_0_35_so` | XAUUSD | 15m | short_only | -39.6% | -18.5% | 42.2% | -2.34 | -3.02 | -1.26 | -9.7% | 1,180 | 21.2% | 0.69 | +57.8% |
| `alpha_2603_xauusd_1d_comp_asymmetric_donchian_b_filter_ls` | XAUUSD | 1d | long_short | +110.5% | +13.2% | 15.1% | 0.94 | 0.58 | 1.49 | +63.8% | 38 | 52.6% | 3.33 | +97.3% |
| `alpha_2604_xauusd_1h_gp_sub_min2_ema8_wick_4_neg_0_35_so` | XAUUSD | 1h | short_only | -76.7% | -30.5% | 77.2% | -2.78 | -2.93 | -2.48 | -34.5% | 2,804 | 37.1% | 0.64 | +103.2% |
| `alpha_2605_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | XAUUSD | 4h | long_only | -1.1% | -0.2% | 5.6% | -0.07 | 0.57 | -0.43 | -3.0% | 21 | 66.7% | 0.90 | +105.0% |
| `alpha_2606_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 5m | long_only | -76.9% | -62.9% | 76.9% | -7.48 | -6.77 | -9.54 | -38.9% | 4,206 | 44.9% | 0.53 | +7.5% |
| `alpha_2607_xauusd_30m_kinematic_jerk_momentum_12_6_14_0_15_so` | XAUUSD | 30m | short_only | -76.3% | -38.0% | 76.8% | -4.82 | -6.50 | -3.24 | -33.9% | 2,545 | 22.6% | 0.56 | +82.0% |
| `alpha_2608_xauusd_5m_thermo_entropy_regime_45_1_2_0_25_ls` | XAUUSD | 5m | long_short | -46.6% | -34.6% | 46.9% | -5.50 | -4.35 | -8.66 | -23.5% | 1,465 | 16.9% | 0.45 | +7.5% |
| `alpha_2609_xauusd_4h_hurst_variance_regime_3_48_0_16_1_8_lo` | XAUUSD | 4h | long_only | -34.1% | -8.0% | 37.5% | -0.96 | -1.01 | -1.00 | -17.3% | 484 | 39.7% | 0.71 | +105.0% |
| `alpha_2610_xauusd_1d_liquidity_sweep_reversal_60_0_28_10_lo` | XAUUSD | 1d | long_only | +3.7% | +0.6% | 11.6% | 0.13 | 0.17 | 0.08 | +0.5% | 20 | 55.0% | 1.23 | +97.3% |
| `alpha_2611_xauusd_15m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 15m | long_short | -56.1% | -28.4% | 67.4% | -2.05 | -1.66 | -2.90 | -30.8% | 3,841 | 59.5% | 0.82 | +57.8% |
| `alpha_2612_xauusd_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | XAUUSD | 15m | long_short | -75.0% | -43.1% | 75.3% | -4.06 | -4.53 | -3.29 | -33.1% | 3,362 | 35.1% | 0.64 | +57.8% |
| `alpha_2613_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_so` | XAUUSD | 5m | short_only | -75.7% | -61.6% | 75.9% | -9.56 | -8.09 | -14.86 | -39.9% | 2,851 | 15.8% | 0.44 | +7.5% |
| `alpha_2614_xauusd_4h_kinematic_jerk_momentum_12_6_14_0_15_so` | XAUUSD | 4h | short_only | -8.5% | -1.8% | 26.4% | -0.21 | -0.48 | 0.05 | -0.1% | 459 | 35.1% | 0.93 | +105.0% |
| `alpha_2615_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_lo` | XAUUSD | 1d | long_only | +42.9% | +6.1% | 23.1% | 0.48 | 0.45 | 0.58 | +19.9% | 36 | 36.1% | 1.84 | +97.3% |
| `alpha_2616_xauusd_30m_damped_oscillator_reversion_36_14_1_0_1_8` | XAUUSD | 30m | long_short | -57.0% | -24.4% | 62.5% | -1.75 | -1.19 | -2.70 | -39.4% | 1,539 | 63.5% | 0.74 | +82.0% |
| `alpha_2617_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_so` | XAUUSD | 4h | short_only | -11.0% | -2.3% | 15.6% | -0.51 | -0.69 | -0.05 | -0.5% | 196 | 39.8% | 0.77 | +105.0% |
| `alpha_2618_xauusd_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls` | XAUUSD | 1d | long_short | +39.5% | +5.7% | 23.7% | 0.44 | -0.05 | 1.09 | +46.8% | 28 | 42.9% | 1.85 | +97.3% |
| `alpha_2619_xauusd_5m_gp_sub_min2_neg_vsurge_36_v_0_5_lo` | XAUUSD | 5m | long_only | -23.4% | -16.5% | 23.7% | -5.24 | -4.57 | -6.79 | -10.1% | 740 | 23.1% | 0.42 | +7.5% |
| `alpha_2620_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | XAUUSD | 1d | long_only | +7.1% | +1.2% | 5.9% | 0.29 | -0.11 | 0.94 | +9.3% | 16 | 62.5% | 1.73 | +97.3% |
| `alpha_2621_xauusd_4h_comp_asymmetric_vwap_volum_filter_ls` | XAUUSD | 4h | long_short | -2.9% | -0.6% | 18.2% | 0.01 | -0.11 | 0.16 | +1.9% | 362 | 47.0% | 1.00 | +105.0% |
| `alpha_2622_xauusd_15m_fluid_reynolds_breakout_10_36_20_0_45_so` | XAUUSD | 15m | short_only | -37.2% | -17.2% | 40.6% | -2.34 | -3.09 | -1.17 | -8.4% | 1,034 | 21.6% | 0.67 | +57.8% |
| `alpha_2623_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_so` | XAUUSD | 1d | short_only | -13.4% | -2.4% | 22.7% | -0.35 | -0.06 | -0.74 | -12.0% | 101 | 31.7% | 0.74 | +97.3% |
| `alpha_2624_xauusd_1h_gp_mul_ema20_vsurge_20_sub_0_3_ls` | XAUUSD | 1h | long_short | -24.2% | -6.7% | 25.5% | -0.71 | -0.61 | -0.95 | -9.9% | 160 | 38.8% | 0.62 | +103.2% |
| `alpha_2625_xauusd_4h_liquidity_sweep_reversal_24_0_38_6_lo` | XAUUSD | 4h | long_only | -16.4% | -3.5% | 22.1% | -0.50 | -0.48 | -0.54 | -6.9% | 182 | 45.6% | 0.78 | +105.0% |
| `alpha_2626_xauusd_1d_thermo_entropy_regime_30_1_25_0_15_so` | XAUUSD | 1d | short_only | -31.3% | -6.1% | 33.0% | -1.26 | -1.33 | -1.12 | -6.4% | 57 | 29.8% | 0.29 | +97.3% |
| `alpha_2627_xauusd_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | XAUUSD | 4h | long_short | +36.2% | +6.4% | 15.2% | 0.48 | 0.21 | 0.90 | +27.7% | 198 | 38.4% | 1.30 | +105.0% |
| `alpha_2628_xauusd_1d_hurst_variance_regime_4_96_0_2_2_0_lo` | XAUUSD | 1d | long_only | +15.2% | +2.4% | 9.6% | 0.49 | -0.16 | 1.52 | +19.1% | 28 | 50.0% | 1.77 | +97.3% |
| `alpha_2629_xauusd_30m_damped_oscillator_reversion_36_14_1_0_1_8` | XAUUSD | 30m | short_only | -46.8% | -18.9% | 51.9% | -1.74 | -1.72 | -1.82 | -21.3% | 844 | 61.9% | 0.66 | +82.0% |
| `alpha_2630_xauusd_5m_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 5m | long_short | -100.0% | -100.0% | 100.0% | -44.90 | -44.20 | -46.64 | -97.5% | 30,978 | 18.9% | 0.37 | +7.5% |
| `alpha_2631_xauusd_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo` | XAUUSD | 30m | long_only | +3.4% | +1.1% | 1.5% | 0.74 | 0.58 | 1.15 | +1.5% | 8 | 75.0% | 3.76 | +82.0% |
| `alpha_2632_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | XAUUSD | 4h | long_only | +1.0% | +0.2% | 7.4% | 0.07 | 0.59 | -0.17 | -1.7% | 21 | 66.7% | 1.14 | +105.0% |
| `alpha_2633_xauusd_1d_comp_asymmetric_donchian_b_filter_so` | XAUUSD | 1d | short_only | +17.1% | +2.7% | 16.8% | 0.36 | -0.14 | 1.10 | +22.8% | 18 | 55.6% | 1.88 | +97.3% |
| `alpha_2634_xauusd_15m_damped_oscillator_reversion_36_14_1_0_1_8` | XAUUSD | 15m | long_short | -61.2% | -31.9% | 70.0% | -2.31 | -1.83 | -3.33 | -35.7% | 3,233 | 60.2% | 0.78 | +57.8% |
| `alpha_2635_xauusd_5m_thermo_entropy_regime_45_1_2_0_25_so` | XAUUSD | 5m | short_only | -29.2% | -20.8% | 29.6% | -3.95 | -2.88 | -7.77 | -14.2% | 711 | 15.9% | 0.44 | +7.5% |
| `alpha_2636_xauusd_4h_hurst_variance_regime_3_48_0_2_2_0_lo` | XAUUSD | 4h | long_only | -30.5% | -7.0% | 34.0% | -0.91 | -1.16 | -0.75 | -12.7% | 365 | 36.7% | 0.70 | +105.0% |
| `alpha_2637_xauusd_1d_liquidity_sweep_reversal_60_0_28_16_lo` | XAUUSD | 1d | long_only | -0.1% | -0.0% | 19.0% | 0.03 | 0.41 | -0.49 | -9.0% | 17 | 58.8% | 1.04 | +97.3% |
| `alpha_2638_xauusd_15m_gp_min2_diff4_sub_vsurge_36_0_3_ls` | XAUUSD | 15m | long_short | -98.6% | -82.2% | 98.6% | -8.66 | -9.47 | -7.06 | -67.6% | 10,820 | 32.6% | 0.56 | +57.8% |
| `alpha_2639_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_lo` | XAUUSD | 1d | long_only | +67.8% | +9.0% | 16.4% | 0.70 | 0.67 | 0.81 | +28.5% | 30 | 50.0% | 2.75 | +97.3% |
| `alpha_2640_xauusd_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | XAUUSD | 4h | long_short | +27.2% | +4.9% | 18.3% | 0.41 | 0.19 | 0.75 | +20.7% | 157 | 39.5% | 1.29 | +105.0% |
| `alpha_2641_ethusdt_4h_gp_min2_diff4_sub_ret_32_vo_0_5_lo` | ETHUSDT | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -62.7% |
| `alpha_2642_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_so` | ETHUSDT | 1d | short_only | +6.7% | +1.1% | 73.2% | 0.23 | -0.24 | 1.51 | +132.9% | 18 | 44.4% | 1.33 | +165.6% |
| `alpha_2643_ethusdt_4h_comp_asymmetric_vwap_volum_dip_in_so` | ETHUSDT | 4h | short_only | +2.5% | +0.5% | 26.8% | 0.11 | 0.31 | -0.48 | -9.3% | 27 | 40.7% | 1.12 | -62.7% |
| `alpha_2644_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +279.3% | +24.9% | 53.7% | 0.72 | 0.50 | 1.26 | +129.1% | 66 | 51.5% | 1.81 | +165.6% |
| `alpha_2645_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_l` | ETHUSDT | 4h | long_only | +222.7% | +26.4% | 46.6% | 0.84 | 1.02 | 0.34 | +8.9% | 56 | 42.9% | 1.99 | -62.7% |
| `alpha_2646_ethusdt_30m_gp_max2_min2_ret_4_wick_4_r_0_5_lo` | ETHUSDT | 30m | long_only | -75.6% | -37.4% | 77.4% | -1.12 | -0.92 | -1.67 | -41.9% | 1,969 | 31.7% | 0.86 | -32.7% |
| `alpha_2647_ethusdt_1h_kalman_efficiency_trend_12_8_0_4_3_30_so` | ETHUSDT | 1h | short_only | -51.5% | -16.6% | 63.7% | -0.33 | -0.56 | 0.08 | -5.7% | 378 | 32.0% | 0.90 | +20.4% |
| `alpha_2648_ethusdt_1d_comp_asymmetric_liquidity_dip_in_so` | ETHUSDT | 1d | short_only | -32.9% | -6.4% | 52.4% | -0.18 | -0.23 | 0.21 | +1.5% | 7 | 71.4% | 0.47 | +165.6% |
| `alpha_2649_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_short | +2.5% | +0.5% | 36.6% | 0.14 | 0.29 | -0.30 | -11.7% | 213 | 43.2% | 1.06 | -62.7% |
| `alpha_2650_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_so` | ETHUSDT | 1h | short_only | -93.4% | -49.4% | 93.8% | -1.93 | -2.41 | -0.62 | -23.1% | 990 | 47.8% | 0.66 | +20.4% |
| `alpha_2651_ethusdt_5m_gp_sub_min2_neg_vsurge_36_r_0_5_lo` | ETHUSDT | 5m | long_only | -100.0% | -99.5% | 100.0% | -26.10 | -27.19 | -23.86 | -88.2% | 7,803 | 22.3% | 0.34 | -40.1% |
| `alpha_2652_ethusdt_1d_hurst_variance_regime_8_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -69.2% | -17.8% | 79.1% | -0.60 | -0.61 | -0.64 | -42.3% | 35 | 34.3% | 0.41 | +165.6% |
| `alpha_2653_ethusdt_15m_gp_ema20_min2_eff_8_sub_ret_0_3_ls` | ETHUSDT | 15m | long_short | -19.9% | -8.6% | 41.4% | -0.02 | 0.10 | -0.36 | -13.1% | 1,136 | 36.6% | 1.00 | -55.9% |
| `alpha_2654_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_s` | ETHUSDT | 1d | short_only | -48.5% | -10.5% | 84.6% | 0.10 | -0.19 | 0.38 | -10.5% | 17 | 41.2% | 0.89 | +165.6% |
| `alpha_2655_ethusdt_1h_comp_hurst_vari_donchian_b_filter_ls` | ETHUSDT | 1h | long_short | -76.7% | -30.5% | 76.9% | -1.24 | -1.23 | -1.25 | -39.0% | 1,003 | 31.5% | 0.77 | +20.4% |
| `alpha_2656_ethusdt_4h_kalman_efficiency_trend_28_8_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +119.2% | +17.0% | 51.2% | 0.56 | 0.52 | 0.66 | +34.6% | 127 | 37.8% | 1.37 | -62.7% |
| `alpha_2657_ethusdt_4h_liquidity_sweep_reversal_60_0_28_16_lo` | ETHUSDT | 4h | long_only | -68.3% | -20.5% | 73.9% | -0.45 | -0.30 | -0.82 | -40.7% | 90 | 57.8% | 0.73 | -62.7% |
| `alpha_2658_ethusdt_4h_hurst_variance_regime_4_96_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -46.8% | -11.9% | 61.9% | -0.40 | -0.66 | 0.21 | +3.5% | 344 | 36.6% | 0.84 | -62.7% |
| `alpha_2659_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_so` | ETHUSDT | 1d | short_only | -46.4% | -9.9% | 67.0% | -0.10 | -0.09 | -0.16 | -9.3% | 45 | 53.3% | 0.79 | +165.6% |
| `alpha_2660_ethusdt_1h_gp_min2_neg_gt05_ret_4_neg_0_3_ls` | ETHUSDT | 1h | long_short | -99.0% | -68.6% | 99.0% | -2.95 | -3.08 | -2.64 | -70.1% | 2,920 | 55.6% | 0.67 | +20.4% |
| `alpha_2661_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | short_only | -9.5% | -1.7% | 37.8% | -0.01 | 0.41 | -0.67 | -27.2% | 18 | 38.9% | 0.94 | +165.6% |
| `alpha_2662_ethusdt_1h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | ETHUSDT | 1h | long_short | +5.9% | +1.4% | 49.4% | 0.22 | 0.71 | -0.74 | -38.0% | 384 | 34.4% | 1.07 | +20.4% |
| `alpha_2663_ethusdt_4h_asymmetric_semivariance_60_0_42_momentum_l` | ETHUSDT | 4h | long_only | +242.2% | +27.9% | 30.3% | 0.97 | 0.97 | 0.99 | +37.9% | 43 | 44.2% | 2.29 | -62.7% |
| `alpha_2664_ethusdt_30m_gp_min2_min2_neg_vsurge_36_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -32.7% |
| `alpha_2665_ethusdt_1h_comp_asymmetric_vwap_volum_dip_in_so` | ETHUSDT | 1h | short_only | -19.2% | -5.2% | 40.4% | -0.28 | -0.83 | 0.78 | +15.0% | 132 | 44.7% | 0.86 | +20.4% |
| `alpha_2666_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -93.9% | -37.3% | 95.8% | -0.99 | -0.65 | -1.61 | -78.6% | 88 | 44.3% | 0.50 | +165.6% |
| `alpha_2667_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | short_only | +3.0% | +0.6% | 26.9% | 0.12 | 0.22 | -0.21 | -5.1% | 100 | 43.0% | 1.08 | -62.7% |
| `alpha_2668_ethusdt_5m_gp_min2_min2_neg_wick_4_vol_0_5_lo` | ETHUSDT | 5m | long_only | -0.5% | -0.3% | 0.6% | -1.57 | -1.61 | -1.51 | -0.1% | 4 | 0.0% | 0.00 | -40.1% |
| `alpha_2669_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_s` | ETHUSDT | 1d | short_only | +17.4% | +2.7% | 78.8% | 0.32 | 0.58 | 0.23 | -30.0% | 13 | 46.1% | 1.49 | +165.6% |
| `alpha_2670_ethusdt_4h_comp_hurst_vari_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | -31.7% | -7.4% | 49.5% | -0.27 | -0.03 | -1.17 | -23.9% | 206 | 32.5% | 0.89 | -62.7% |
| `alpha_2671_ethusdt_15m_gp_mul_min2_eff_16_ret_8_wi_0_3_ls` | ETHUSDT | 15m | long_short | -11.8% | -5.0% | 14.7% | -0.70 | -0.68 | -0.74 | -4.0% | 84 | 36.9% | 0.73 | -55.9% |
| `alpha_2672_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_so` | ETHUSDT | 1d | short_only | -2.7% | -0.5% | 73.9% | 0.15 | -0.46 | 1.39 | +116.9% | 17 | 47.1% | 1.23 | +165.6% |
| `alpha_2673_ethusdt_4h_liquidity_sweep_reversal_60_0_38_6_lo` | ETHUSDT | 4h | long_only | -41.8% | -10.3% | 52.5% | -0.29 | -0.34 | -0.15 | -10.5% | 111 | 57.7% | 0.83 | -62.7% |
| `alpha_2674_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_so` | ETHUSDT | 1d | short_only | -33.7% | -6.6% | 35.2% | -0.46 | -0.54 | -0.35 | -12.6% | 5 | 0.0% | 0.00 | +165.6% |
| `alpha_2675_ethusdt_4h_hurst_variance_regime_4_96_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -41.8% | -10.3% | 61.3% | -0.45 | -1.01 | 0.81 | +23.7% | 222 | 36.0% | 0.80 | -62.7% |
| `alpha_2676_ethusdt_1h_kalman_efficiency_trend_12_8_0_55_3_30_so` | ETHUSDT | 1h | short_only | -28.4% | -8.0% | 55.4% | -0.08 | -0.45 | 0.60 | +21.5% | 331 | 32.3% | 0.97 | +20.4% |
| `alpha_2677_ethusdt_1d_gp_min2_diff4_max2_eff_8_re_0_3_ls` | ETHUSDT | 1d | long_short | -76.2% | -21.3% | 89.6% | -0.21 | -0.37 | 0.13 | -11.5% | 118 | 47.5% | 0.90 | +165.6% |
| `alpha_2678_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_so` | ETHUSDT | 1d | short_only | -44.7% | -9.4% | 80.0% | 0.13 | 0.21 | -0.27 | -19.3% | 37 | 51.4% | 0.80 | +165.6% |
| `alpha_2679_ethusdt_4h_kalman_efficiency_trend_40_3_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +33.9% | +6.0% | 66.1% | 0.36 | 0.34 | 0.41 | +13.6% | 113 | 38.9% | 1.25 | -62.7% |
| `alpha_2680_ethusdt_1h_comp_hurst_vari_vwap_volum_filter_lo` | ETHUSDT | 1h | long_only | -36.2% | -10.6% | 36.8% | -0.82 | -0.57 | -1.42 | -19.9% | 270 | 29.6% | 0.71 | +20.4% |
| `alpha_2681_ethusdt_30m_gp_min2_gt05_ret_4_gt05_vsu_0_5_lo` | ETHUSDT | 30m | long_only | -83.8% | -45.3% | 84.3% | -2.95 | -3.05 | -2.74 | -41.2% | 1,785 | 31.9% | 0.67 | -32.7% |
| `alpha_2682_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +90.0% | +11.3% | 29.0% | 0.51 | 0.42 | 0.73 | +36.7% | 43 | 51.2% | 1.69 | +165.6% |
| `alpha_2683_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_s` | ETHUSDT | 4h | short_only | +6.4% | +1.3% | 70.6% | 0.26 | 0.18 | 0.47 | +17.9% | 79 | 39.2% | 1.22 | -62.7% |
| `alpha_2684_ethusdt_5m_gp_add_mul_min2_eff_32_ret_0_5_lo` | ETHUSDT | 5m | long_only | -4.1% | -2.8% | 6.0% | -0.83 | -0.40 | -1.69 | -2.8% | 53 | 32.1% | 0.69 | -40.1% |
| `alpha_2685_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 4h | long_short | +43.1% | +7.4% | 47.1% | 0.38 | 0.45 | 0.20 | +2.7% | 209 | 39.7% | 1.17 | -62.7% |
| `alpha_2686_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -97.4% | -45.5% | 98.0% | -0.95 | -0.84 | -1.18 | -77.6% | 147 | 37.4% | 0.52 | +165.6% |
| `alpha_2687_ethusdt_15m_gp_min2_eff_32_mul_ltm05_re_0_35_so` | ETHUSDT | 15m | short_only | -34.1% | -15.6% | 60.2% | -0.35 | 0.10 | -1.72 | -31.1% | 1,452 | 32.6% | 0.95 | -55.9% |
| `alpha_2688_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_s` | ETHUSDT | 1d | short_only | -59.2% | -13.9% | 88.5% | 0.10 | 0.02 | 0.17 | -53.1% | 10 | 30.0% | 0.45 | +165.6% |
| `alpha_2689_ethusdt_4h_liquidity_sweep_reversal_60_0_38_10_lo` | ETHUSDT | 4h | long_only | -52.1% | -13.7% | 58.3% | -0.31 | -0.20 | -0.55 | -28.2% | 95 | 60.0% | 0.82 | -62.7% |
| `alpha_2690_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_lo` | ETHUSDT | 1h | long_only | -54.4% | -17.9% | 70.0% | -0.32 | 0.26 | -1.79 | -57.7% | 452 | 31.0% | 0.91 | +20.4% |
| `alpha_2691_ethusdt_1h_comp_rsi_regime_donchian_b_filter_ls` | ETHUSDT | 1h | long_short | -73.0% | -28.0% | 85.3% | -0.43 | -0.73 | 0.21 | -2.9% | 970 | 31.8% | 0.92 | +20.4% |
| `alpha_2692_ethusdt_4h_hurst_variance_regime_6_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -87.9% | -34.5% | 90.3% | -0.91 | -1.07 | -0.54 | -35.6% | 553 | 42.5% | 0.74 | -62.7% |
| `alpha_2693_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_so` | ETHUSDT | 1d | short_only | -80.3% | -23.7% | 98.6% | 0.42 | 0.53 | -0.31 | -48.7% | 24 | 45.8% | 0.35 | +165.6% |
| `alpha_2694_ethusdt_1h_gp_ema20_min2_mul_ret_8_vsu_0_3_ls` | ETHUSDT | 1h | long_short | +44.2% | +9.6% | 39.1% | 0.43 | 0.51 | 0.31 | +5.3% | 372 | 44.9% | 1.14 | +20.4% |
| `alpha_2695_ethusdt_4h_comp_asymmetric_liquidity_dip_in_lo` | ETHUSDT | 4h | long_only | +32.8% | +5.9% | 24.1% | 0.44 | 0.14 | 1.13 | +28.6% | 61 | 54.1% | 1.42 | -62.7% |
| `alpha_2696_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +25.3% | +3.8% | 48.4% | 0.28 | 0.08 | 0.79 | +47.0% | 42 | 54.8% | 1.28 | +165.6% |
| `alpha_2697_ethusdt_4h_kalman_efficiency_trend_12_5_0_4_3_30_so` | ETHUSDT | 4h | short_only | +98.3% | +14.7% | 36.5% | 0.55 | 0.58 | 0.48 | +18.7% | 127 | 40.9% | 1.40 | -62.7% |
| `alpha_2698_ethusdt_30m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -32.7% |
| `alpha_2699_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_s` | ETHUSDT | 4h | short_only | +33.7% | +6.0% | 59.1% | 0.35 | 0.40 | 0.24 | +1.7% | 65 | 40.0% | 1.31 | -62.7% |
| `alpha_2700_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_so` | ETHUSDT | 1d | short_only | +8.4% | +1.3% | 43.2% | 0.20 | -0.19 | 0.96 | +64.7% | 12 | 58.3% | 1.39 | +165.6% |
| `alpha_2701_ethusdt_15m_gp_min2_min2_gt05_volr_8_32_0_3_ls` | ETHUSDT | 15m | long_short | -99.8% | -92.0% | 99.8% | -7.86 | -7.35 | -9.19 | -87.1% | 6,587 | 43.8% | 0.55 | -55.9% |
| `alpha_2702_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -91.9% | -34.3% | 94.3% | -0.78 | -0.68 | -0.99 | -67.1% | 115 | 35.6% | 0.53 | +165.6% |
| `alpha_2703_ethusdt_5m_gp_sub_min2_neg_vsurge_36_v_0_5_lo` | ETHUSDT | 5m | long_only | -87.4% | -75.4% | 87.6% | -10.98 | -10.64 | -11.78 | -48.8% | 2,002 | 24.0% | 0.38 | -40.1% |
| `alpha_2704_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_short | +159.9% | +21.1% | 49.4% | 0.68 | 0.61 | 0.87 | +45.3% | 445 | 43.8% | 1.23 | -62.7% |
| `alpha_2705_nasdaq_1d_gp_min2_neg_zs24_ret_4_sub_0_35_so` | NASDAQ | 1d | short_only | -11.2% | -16.0% | 20.9% | -0.79 | -2.67 | 1.63 | +8.5% | 18 | 44.4% | 0.50 | +11.9% |
| `alpha_2706_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_so` | NASDAQ | 4h | short_only | -2.6% | -3.7% | 12.7% | -0.12 | -1.32 | 1.44 | +7.0% | 9 | 33.3% | 0.79 | +11.8% |
| `alpha_2707_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -5.2% | -7.6% | 8.3% | -0.44 | -1.29 | 0.37 | +1.2% | 7 | 28.6% | 0.34 | +11.9% |
| `alpha_2708_nasdaq_4h_comp_asymmetric_donchian_b_filter_so` | NASDAQ | 4h | short_only | -5.1% | -7.4% | 9.0% | -0.41 | -0.45 | -0.42 | -2.6% | 18 | 44.4% | 0.74 | +11.8% |
| `alpha_2709_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 1h | long_short | -35.5% | -47.6% | 37.0% | -4.21 | -4.78 | -3.31 | -11.8% | 332 | 40.7% | 0.58 | +11.6% |
| `alpha_2710_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_so` | NASDAQ | 1d | short_only | +1.5% | +2.2% | 4.5% | 0.34 | -0.59 | 1.86 | +3.4% | 6 | 50.0% | 1.62 | +11.9% |
| `alpha_2711_nasdaq_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | NASDAQ | 30m | long_only | -11.5% | -16.4% | 15.3% | -1.85 | -0.22 | -6.31 | -10.4% | 75 | 41.3% | 0.60 | +11.6% |
| `alpha_2712_nasdaq_4h_kalman_efficiency_trend_28_5_0_55_3_30_ls` | NASDAQ | 4h | long_short | -9.8% | -14.1% | 21.1% | -0.74 | -0.07 | -1.80 | -8.8% | 20 | 30.0% | 0.68 | +11.8% |
| `alpha_2713_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +8.0% | +12.1% | 3.9% | 1.39 | 2.43 | -1.57 | -2.3% | 23 | 52.2% | 1.99 | +11.8% |
| `alpha_2714_nasdaq_1h_comp_rsi_regime_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -27.6% | -37.9% | 32.5% | -2.70 | -3.52 | -1.26 | -5.4% | 261 | 35.6% | 0.66 | +11.6% |
| `alpha_2715_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_so` | NASDAQ | 1d | short_only | +4.0% | +6.0% | 2.8% | 0.84 | 1.22 | -0.77 | -0.7% | 3 | 66.7% | 6.98 | +11.9% |
| `alpha_2716_nasdaq_15m_gp_min2_min2_neg_wick_4_vsu_0_3_ls` | NASDAQ | 15m | long_short | -87.1% | -95.1% | 87.2% | -15.59 | -17.82 | -11.65 | -40.6% | 1,963 | 28.4% | 0.37 | +11.8% |
| `alpha_2717_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_so` | NASDAQ | 1h | short_only | -7.4% | -10.6% | 12.6% | -0.73 | -0.70 | -0.81 | -3.0% | 52 | 36.5% | 0.71 | +11.6% |
| `alpha_2718_nasdaq_4h_hurst_variance_regime_4_96_0_12_1_6_lo` | NASDAQ | 4h | long_only | -14.7% | -20.9% | 17.5% | -2.33 | -2.35 | -2.32 | -5.0% | 80 | 32.5% | 0.45 | +11.8% |
| `alpha_2719_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 1d | short_only | +5.8% | +8.6% | 11.9% | 0.53 | -0.66 | 2.35 | +11.8% | 3 | 66.7% | 1.84 | +11.9% |
| `alpha_2720_nasdaq_5m_gp_ema20_min2_eff_8_sub_ret_0_5_lo` | NASDAQ | 5m | long_only | -4.6% | -6.7% | 5.1% | -3.46 | -3.31 | -4.72 | -1.1% | 52 | 21.1% | 0.31 | +11.6% |
| `alpha_2721_nasdaq_4h_liquidity_sweep_reversal_24_0_38_6_ls` | NASDAQ | 4h | long_short | -9.3% | -13.4% | 19.3% | -0.92 | -2.31 | 1.42 | +4.8% | 59 | 39.0% | 0.75 | +11.8% |
| `alpha_2722_nasdaq_1d_comp_asymmetric_liquidity_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +11.9% |
| `alpha_2723_nasdaq_1h_gp_min2_diff4_sub_vsurge_36_0_3_ls` | NASDAQ | 1h | long_short | -53.3% | -67.4% | 54.8% | -7.89 | -8.91 | -5.80 | -16.3% | 614 | 34.0% | 0.43 | +11.6% |
| `alpha_2724_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_so` | NASDAQ | 1d | short_only | +0.4% | +0.6% | 10.2% | 0.12 | -1.78 | 1.38 | +7.2% | 2 | 50.0% | 1.13 | +11.9% |
| `alpha_2725_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_lo` | NASDAQ | 4h | long_only | +6.1% | +9.2% | 3.6% | 1.01 | 2.18 | -1.30 | -2.7% | 7 | 71.4% | 4.52 | +11.8% |
| `alpha_2726_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | long_short | -3.9% | -5.7% | 9.3% | -0.41 | -1.47 | 0.58 | +1.9% | 2 | 50.0% | 0.33 | +11.9% |
| `alpha_2727_nasdaq_30m_gp_ema20_min2_gt05_vsurge_2_0_5_lo` | NASDAQ | 30m | long_only | +1.4% | +2.1% | 0.4% | 1.44 | 1.73 | 0.00 | +0.0% | 4 | 75.0% | 62.84 | +11.6% |
| `alpha_2728_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_so` | NASDAQ | 1d | short_only | -2.3% | -3.3% | 3.0% | -1.37 | -1.64 | 0.00 | +0.0% | 2 | 0.0% | 0.00 | +11.9% |
| `alpha_2729_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 1h | short_only | -21.9% | -30.5% | 24.1% | -2.77 | -4.46 | 0.10 | +0.1% | 189 | 38.6% | 0.59 | +11.6% |
| `alpha_2730_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 4h | long_short | +7.4% | +11.1% | 10.1% | 0.73 | 1.97 | -1.38 | -5.7% | 47 | 51.1% | 1.27 | +11.8% |
| `alpha_2731_nasdaq_1h_comp_hurst_vari_donchian_b_filter_lo` | NASDAQ | 1h | long_only | -5.0% | -7.2% | 9.9% | -1.02 | -1.09 | -1.02 | -2.1% | 102 | 36.3% | 0.78 | +11.6% |
| `alpha_2732_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_so` | NASDAQ | 1h | short_only | -4.1% | -6.0% | 8.1% | -0.32 | -0.89 | 0.70 | +2.3% | 70 | 32.9% | 0.87 | +11.6% |
| `alpha_2733_nasdaq_4h_gp_sub_min2_neg_vsurge_36_v_0_5_lo` | NASDAQ | 4h | long_only | -9.8% | -14.1% | 11.0% | -3.30 | -2.22 | -5.28 | -5.8% | 49 | 32.6% | 0.30 | +11.8% |
| `alpha_2734_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_ls` | NASDAQ | 4h | long_short | -28.8% | -39.4% | 29.5% | -3.39 | -3.97 | -2.37 | -8.1% | 180 | 35.0% | 0.51 | +11.8% |
| `alpha_2735_nasdaq_5m_gp_min2_min2_fundz_9_wick_1_0_5_lo` | NASDAQ | 5m | long_only | -2.7% | -4.0% | 2.7% | -5.42 | -5.75 | -4.63 | -0.7% | 28 | 3.6% | 0.00 | +11.6% |
| `alpha_2736_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 1d | short_only | +5.4% | +8.1% | 10.5% | 0.49 | -0.98 | 2.24 | +13.0% | 2 | 50.0% | 3.58 | +11.9% |
| `alpha_2737_nasdaq_4h_comp_hurst_vari_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | -6.0% | -8.7% | 8.2% | -1.16 | 0.31 | -2.86 | -6.6% | 30 | 33.3% | 0.61 | +11.8% |
| `alpha_2738_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_so` | NASDAQ | 1d | short_only | +2.3% | +3.4% | 4.5% | 0.39 | 0.53 | -0.19 | -0.2% | 3 | 66.7% | 10.91 | +11.9% |
| `alpha_2739_nasdaq_15m_gp_min2_gt10_fundz_9_mul_wi_0_3_ls` | NASDAQ | 15m | long_short | -1.3% | -1.9% | 1.3% | -3.38 | -3.41 | -3.61 | -0.6% | 13 | 7.7% | 0.03 | +11.8% |
| `alpha_2740_nasdaq_4h_kalman_efficiency_trend_28_8_0_25_3_30_ls` | NASDAQ | 4h | long_short | -5.4% | -7.8% | 20.2% | -0.28 | -0.42 | -0.10 | -1.3% | 29 | 27.6% | 0.88 | +11.8% |
| `alpha_2741_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +11.9% |
| `alpha_2742_nasdaq_4h_liquidity_sweep_reversal_60_0_28_16_lo` | NASDAQ | 4h | long_only | -5.8% | -8.5% | 16.3% | -0.55 | 1.39 | -2.31 | -10.6% | 13 | 53.9% | 0.59 | +11.8% |
| `alpha_2743_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -6.0% | -8.8% | 6.0% | -1.57 | 0.00 | -2.88 | -6.0% | 1 | 0.0% | 0.00 | +11.9% |
| `alpha_2744_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_lo` | NASDAQ | 1h | long_only | -2.0% | -3.0% | 15.3% | -0.14 | 1.42 | -3.32 | -10.1% | 80 | 41.2% | 0.96 | +11.6% |
| `alpha_2745_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_lo` | NASDAQ | 4h | long_only | +6.9% | +10.4% | 3.5% | 1.18 | 2.34 | -1.03 | -2.1% | 5 | 60.0% | 5.18 | +11.8% |
| `alpha_2746_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_so` | NASDAQ | 1d | short_only | +0.8% | +1.2% | 0.1% | 1.23 | 1.47 | 0.00 | +0.0% | 2 | 100.0% | 999.00 | +11.9% |
| `alpha_2747_nasdaq_30m_gp_min2_mul_gt05_volr_8_32_0_5_lo` | NASDAQ | 30m | long_only | -0.2% | -0.3% | 0.2% | -1.18 | -0.93 | -2.22 | -0.1% | 3 | 33.3% | 0.23 | +11.6% |
| `alpha_2748_nasdaq_1h_comp_hurst_vari_vwap_volum_dip_in_ls` | NASDAQ | 1h | long_short | -15.9% | -22.5% | 18.0% | -1.90 | -1.85 | -2.15 | -7.9% | 100 | 49.0% | 0.59 | +11.6% |
| `alpha_2749_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_so` | NASDAQ | 1d | short_only | -2.2% | -3.3% | 10.8% | -0.13 | -2.53 | 1.36 | +6.9% | 2 | 50.0% | 0.81 | +11.9% |
| `alpha_2750_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +1.1% | +1.6% | 9.0% | 0.20 | 0.66 | -0.37 | -1.3% | 35 | 48.6% | 1.09 | +11.8% |
| `alpha_2751_nasdaq_5m_gp_add_diff4_min2_ret_4_wic_0_5_lo` | NASDAQ | 5m | long_only | -89.1% | -96.2% | 89.3% | -31.69 | -31.81 | -31.44 | -49.2% | 2,229 | 13.3% | 0.13 | +11.6% |
| `alpha_2752_nasdaq_4h_hurst_variance_regime_4_96_0_16_1_8_lo` | NASDAQ | 4h | long_only | -13.5% | -19.2% | 16.7% | -2.36 | -2.38 | -2.37 | -4.9% | 58 | 29.3% | 0.35 | +11.8% |
| `alpha_2753_nasdaq_15m_gp_min2_ema8_zs24_ret_4_min_0_3_ls` | NASDAQ | 15m | long_short | -83.4% | -92.9% | 83.5% | -12.66 | -15.29 | -8.36 | -34.3% | 1,521 | 26.2% | 0.43 | +11.8% |
| `alpha_2754_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 1d | short_only | +5.5% | +8.2% | 9.3% | 0.51 | -1.24 | 2.24 | +13.2% | 2 | 50.0% | 4.54 | +11.9% |
| `alpha_2755_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_so` | NASDAQ | 4h | short_only | +3.6% | +5.4% | 8.9% | 0.55 | -0.81 | 2.48 | +7.3% | 44 | 38.6% | 1.23 | +11.8% |
| `alpha_2756_nasdaq_1h_comp_rsi_regime_vwap_volum_dip_in_ls` | NASDAQ | 1h | long_short | +0.3% | +0.5% | 0.2% | 1.22 | 1.46 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +11.6% |
| `alpha_2757_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_so` | NASDAQ | 1h | short_only | +0.7% | +1.1% | 7.9% | 0.14 | -0.11 | 0.58 | +1.9% | 59 | 39.0% | 1.05 | +11.6% |
| `alpha_2758_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -3.2% | -4.7% | 7.3% | -0.53 | 0.00 | -0.96 | -3.2% | 1 | 0.0% | 0.00 | +11.9% |
| `alpha_2759_nasdaq_30m_gp_min2_mul_neg_vsurge_36_v_0_5_lo` | NASDAQ | 30m | long_only | -1.5% | -2.2% | 1.5% | -3.06 | -2.47 | -4.87 | -0.6% | 9 | 0.0% | 0.00 | +11.6% |
| `alpha_2760_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_so` | NASDAQ | 1d | short_only | +6.0% | +9.0% | 7.0% | 0.81 | 0.44 | 1.91 | +3.7% | 3 | 66.7% | 11.16 | +11.9% |
| `alpha_2761_nasdaq_4h_comp_kalman_eff_impulse_ef_agree_lo` | NASDAQ | 4h | long_only | +7.0% | +10.5% | 3.8% | 1.27 | 2.33 | -1.40 | -2.2% | 22 | 45.5% | 1.73 | +11.8% |
| `alpha_2762_nasdaq_1h_gp_min2_min2_ltm05_vsurge_3_0_3_ls` | NASDAQ | 1h | long_short | -43.2% | -56.5% | 43.4% | -4.70 | -7.09 | -1.68 | -8.1% | 378 | 23.8% | 0.52 | +11.6% |
| `alpha_2763_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_so` | NASDAQ | 1d | short_only | -3.5% | -5.1% | 6.6% | -0.62 | -1.52 | 1.22 | +2.1% | 5 | 20.0% | 0.44 | +11.9% |
| `alpha_2764_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_so` | NASDAQ | 4h | short_only | -2.9% | -4.2% | 12.8% | -0.15 | -1.36 | 1.44 | +6.8% | 8 | 25.0% | 0.79 | +11.8% |
| `alpha_2765_nasdaq_4h_kalman_efficiency_trend_28_8_0_4_3_30_ls` | NASDAQ | 4h | long_short | -7.0% | -10.1% | 21.1% | -0.42 | -0.32 | -0.58 | -4.1% | 27 | 29.6% | 0.82 | +11.8% |
| `alpha_2766_nasdaq_5m_gp_ema20_min2_eff_8_ret_16_0_5_lo` | NASDAQ | 5m | long_only | -3.6% | -5.3% | 5.6% | -1.59 | -1.26 | -2.73 | -1.5% | 76 | 25.0% | 0.65 | +11.6% |
| `alpha_2767_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +0.0% | +0.0% | 10.5% | 0.06 | 0.64 | -0.74 | -2.8% | 32 | 43.8% | 1.03 | +11.8% |
| `alpha_2768_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_so` | NASDAQ | 1d | short_only | +6.9% | +10.3% | 1.1% | 1.21 | 0.00 | 2.22 | +6.9% | 1 | 100.0% | 999.00 | +11.9% |
| `alpha_2769_nasdaq_4h_hurst_variance_regime_4_96_0_2_2_0_lo` | NASDAQ | 4h | long_only | -9.5% | -13.6% | 12.9% | -1.88 | -1.44 | -2.68 | -5.1% | 46 | 30.4% | 0.41 | +11.8% |
| `alpha_2770_nasdaq_15m_gp_min2_eff_32_mul_ltm05_vs_0_3_ls` | NASDAQ | 15m | long_short | -93.6% | -98.3% | 93.6% | -21.07 | -26.58 | -13.62 | -48.5% | 2,577 | 13.1% | 0.21 | +11.8% |
| `alpha_2771_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_so` | NASDAQ | 1d | short_only | +6.8% | +10.1% | 6.8% | 0.73 | 0.00 | 1.34 | +6.8% | 1 | 100.0% | 999.00 | +11.9% |
| `alpha_2772_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 1d | short_only | +1.1% | +1.7% | 6.2% | 0.21 | -0.59 | 3.09 | +4.6% | 3 | 66.7% | 1.35 | +11.9% |
| `alpha_2773_nasdaq_1h_comp_rsi_regime_donchian_b_filter_lo` | NASDAQ | 1h | long_only | +0.1% | +0.2% | 9.1% | 0.08 | 1.36 | -2.85 | -7.6% | 91 | 35.2% | 1.02 | +11.6% |
| `alpha_2774_nasdaq_4h_liquidity_sweep_reversal_60_0_38_6_lo` | NASDAQ | 4h | long_only | -4.5% | -6.6% | 8.3% | -0.80 | 0.44 | -2.85 | -5.8% | 15 | 40.0% | 0.57 | +11.8% |
| `alpha_2775_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_lo` | NASDAQ | 1h | long_only | -2.5% | -3.6% | 15.6% | -0.19 | 1.41 | -3.32 | -10.4% | 75 | 44.0% | 0.95 | +11.6% |
| `alpha_2776_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_so` | NASDAQ | 1d | short_only | +4.0% | +6.0% | 2.8% | 0.84 | 1.22 | -0.77 | -0.7% | 3 | 66.7% | 6.95 | +11.9% |
| `alpha_2777_nasdaq_30m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +11.6% |
| `alpha_2778_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 4h | long_short | +2.6% | +3.8% | 2.5% | 0.72 | 2.00 | -1.79 | -2.2% | 19 | 52.6% | 1.65 | +11.8% |
| `alpha_2779_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_so` | NASDAQ | 1d | short_only | -0.4% | -0.5% | 2.2% | -0.14 | -0.17 | 0.00 | +0.0% | 3 | 33.3% | 0.68 | +11.9% |
| `alpha_2780_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 4h | long_short | -8.9% | -12.8% | 16.8% | -0.52 | -1.24 | 0.38 | +1.4% | 25 | 48.0% | 0.70 | +11.8% |
| `alpha_2781_nasdaq_5m_gp_mul_mul_gt05_vsurge_36_w_0_5_lo` | NASDAQ | 5m | long_only | -0.3% | -0.5% | 0.3% | -2.11 | -2.06 | -2.22 | -0.1% | 3 | 0.0% | 0.00 | +11.6% |
| `alpha_2782_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -7.6% | -11.0% | 8.1% | -0.67 | -1.10 | -0.33 | -2.1% | 6 | 33.3% | 0.16 | +11.9% |
| `alpha_2783_nasdaq_1h_comp_hurst_vari_liquidity_dip_in_ls` | NASDAQ | 1h | long_short | -20.0% | -28.0% | 22.7% | -2.08 | -1.61 | -2.95 | -10.8% | 201 | 47.8% | 0.68 | +11.6% |
| `alpha_2784_nasdaq_15m_gp_sub_fundz_21_mul_gt05_vs_0_3_ls` | NASDAQ | 15m | long_short | -68.1% | -81.4% | 68.6% | -9.87 | -11.01 | -7.76 | -26.2% | 1,396 | 27.6% | 0.46 | +11.8% |
| `alpha_2785_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | XAUUSD | 1d | long_only | +2.3% | +0.4% | 11.7% | 0.09 | -0.26 | 0.42 | +7.8% | 16 | 50.0% | 1.16 | +97.3% |
| `alpha_2786_xauusd_4h_kalman_efficiency_trend_12_5_0_25_3_30_so` | XAUUSD | 4h | short_only | +5.2% | +1.0% | 18.5% | 0.15 | -0.28 | 0.73 | +14.8% | 127 | 35.4% | 1.10 | +105.0% |
| `alpha_2787_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_lo` | XAUUSD | 1d | long_only | +110.4% | +13.2% | 20.4% | 0.89 | 1.04 | 0.81 | +31.9% | 24 | 54.2% | 4.96 | +97.3% |
| `alpha_2788_xauusd_4h_comp_asymmetric_donchian_b_filter_ls` | XAUUSD | 4h | long_short | +0.3% | +0.1% | 24.7% | 0.08 | -0.26 | 0.57 | +15.7% | 214 | 42.1% | 1.04 | +105.0% |
| `alpha_2789_xauusd_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | XAUUSD | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +82.0% |
| `alpha_2790_xauusd_1d_kalman_efficiency_trend_12_3_0_4_3_30_so` | XAUUSD | 1d | short_only | -7.9% | -1.4% | 16.5% | -0.14 | -0.18 | -0.11 | -3.1% | 19 | 31.6% | 0.56 | +97.3% |
| `alpha_2791_xauusd_1d_hurst_variance_regime_6_36_0_12_1_6_lo` | XAUUSD | 1d | long_only | -6.3% | -1.1% | 23.7% | -0.07 | -0.05 | -0.11 | -3.9% | 78 | 46.1% | 0.94 | +97.3% |
| `alpha_2792_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_ls` | XAUUSD | 4h | long_short | -43.1% | -10.7% | 50.9% | -0.98 | -0.74 | -1.44 | -25.2% | 514 | 48.0% | 0.74 | +105.0% |
| `alpha_2793_xauusd_1h_gp_ema20_min2_eff_16_sub_re_0_3_ls` | XAUUSD | 1h | long_short | -6.9% | -1.8% | 31.5% | -0.04 | -0.64 | 0.76 | +18.4% | 496 | 39.3% | 0.99 | +103.2% |
| `alpha_2794_xauusd_1d_thermo_entropy_regime_45_1_2_0_25_so` | XAUUSD | 1d | short_only | -3.3% | -0.6% | 8.1% | -0.18 | -0.22 | 0.00 | +0.0% | 27 | 44.4% | 0.73 | +97.3% |
| `alpha_2795_xauusd_5m_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 5m | long_short | -100.0% | -99.7% | 100.0% | -36.11 | -34.65 | -40.09 | -93.8% | 22,192 | 18.2% | 0.38 | +7.5% |
| `alpha_2796_xauusd_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | XAUUSD | 4h | long_only | +12.0% | +2.3% | 7.4% | 0.44 | 0.07 | 0.94 | +11.1% | 141 | 58.2% | 1.28 | +105.0% |
| `alpha_2797_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 5m | short_only | -80.5% | -66.9% | 80.8% | -8.74 | -9.06 | -8.02 | -36.6% | 4,033 | 45.8% | 0.48 | +7.5% |
| `alpha_2798_xauusd_1d_comp_asymmetric_ibs_revers_dip_in_lo` | XAUUSD | 1d | long_only | +19.5% | +3.0% | 14.8% | 0.43 | 0.62 | 0.15 | +1.8% | 85 | 69.4% | 1.38 | +97.3% |
| `alpha_2799_xauusd_15m_gp_ema20_min2_max2_wick_12_0_3_ls` | XAUUSD | 15m | long_short | -46.1% | -22.2% | 52.8% | -1.46 | -2.91 | 0.69 | +9.4% | 1,365 | 35.8% | 0.81 | +57.8% |
| `alpha_2800_xauusd_4h_hurst_variance_regime_3_72_0_12_1_6_lo` | XAUUSD | 4h | long_only | -33.2% | -7.8% | 37.7% | -0.94 | -1.09 | -0.84 | -14.4% | 526 | 40.5% | 0.73 | +105.0% |
| `alpha_2801_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1d | short_only | -37.2% | -7.5% | 54.7% | -0.46 | -0.42 | -0.58 | -24.2% | 43 | 60.5% | 0.53 | +97.3% |
| `alpha_2802_xauusd_1d_liquidity_sweep_reversal_60_0_38_6_lo` | XAUUSD | 1d | long_only | +10.5% | +1.7% | 7.7% | 0.39 | 0.65 | 0.16 | +1.5% | 19 | 57.9% | 2.16 | +97.3% |
| `alpha_2803_xauusd_4h_gp_min2_add_neg_vsurge_36_w_0_5_lo` | XAUUSD | 4h | long_only | -0.8% | -0.2% | 0.9% | -0.47 | 0.53 | -0.94 | -0.9% | 6 | 33.3% | 0.10 | +105.0% |
| `alpha_2804_xauusd_4h_kalman_efficiency_trend_12_5_0_4_3_30_so` | XAUUSD | 4h | short_only | +9.6% | +1.8% | 10.6% | 0.24 | -0.06 | 0.65 | +12.2% | 102 | 37.2% | 1.21 | +105.0% |
| `alpha_2805_xauusd_5m_gp_tanh_min2_eff_8_sub_ret_0_5_lo` | XAUUSD | 5m | long_only | -89.1% | -77.6% | 89.1% | -15.98 | -14.45 | -21.11 | -51.3% | 5,313 | 23.1% | 0.39 | +7.5% |
| `alpha_2806_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_so` | XAUUSD | 1d | short_only | -19.1% | -3.5% | 41.2% | -0.26 | -0.45 | 0.02 | -1.3% | 31 | 45.2% | 0.68 | +97.3% |
| `alpha_2807_xauusd_4h_comp_asymmetric_vwap_volum_dip_in_ls` | XAUUSD | 4h | long_short | -5.3% | -1.1% | 11.8% | -0.24 | -0.28 | -0.23 | -2.5% | 50 | 44.0% | 0.85 | +105.0% |
| `alpha_2808_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | XAUUSD | 1d | long_short | +16.2% | +2.5% | 18.8% | 0.27 | 0.35 | 0.21 | +4.0% | 107 | 48.6% | 1.21 | +97.3% |
| `alpha_2809_xauusd_1h_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | XAUUSD | 1h | long_short | -16.5% | -4.4% | 25.0% | -0.49 | -1.00 | 0.11 | +0.8% | 1,133 | 46.6% | 0.90 | +103.2% |
| `alpha_2810_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_so` | XAUUSD | 4h | short_only | -26.0% | -5.9% | 34.4% | -0.68 | -0.63 | -0.77 | -11.1% | 272 | 46.0% | 0.74 | +105.0% |
| `alpha_2811_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_so` | XAUUSD | 1d | short_only | -14.0% | -2.5% | 18.4% | -0.31 | -0.68 | 0.01 | -0.8% | 16 | 25.0% | 0.24 | +97.3% |
| `alpha_2812_xauusd_30m_gp_ema20_min2_ret_16_volr_6_0_5_lo` | XAUUSD | 30m | long_only | +0.5% | +0.2% | 2.0% | 0.14 | 0.83 | -1.59 | -1.6% | 5 | 40.0% | 1.31 | +82.0% |
| `alpha_2813_xauusd_4h_hurst_variance_regime_3_72_0_16_1_8_lo` | XAUUSD | 4h | long_only | -31.5% | -7.3% | 35.4% | -1.03 | -1.07 | -1.11 | -16.3% | 365 | 38.6% | 0.66 | +105.0% |
| `alpha_2814_xauusd_1d_comp_asymmetric_ibs_revers_dip_in_ls` | XAUUSD | 1d | long_short | +28.3% | +4.2% | 19.5% | 0.45 | 0.53 | 0.37 | +8.0% | 161 | 65.8% | 1.31 | +97.3% |
| `alpha_2815_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 1d | short_only | -41.9% | -8.7% | 54.3% | -0.55 | -0.67 | -0.52 | -22.5% | 35 | 54.3% | 0.41 | +97.3% |
| `alpha_2816_xauusd_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | XAUUSD | 4h | long_only | +15.7% | +3.0% | 9.9% | 0.47 | 0.31 | 0.71 | +10.0% | 127 | 57.5% | 1.33 | +105.0% |
| `alpha_2817_ethusdt_4h_gp_add_fundz_42_mul_min2_vo_0_5_lo` | ETHUSDT | 4h | long_only | -67.7% | -20.2% | 77.5% | -0.55 | -0.33 | -1.04 | -45.1% | 434 | 40.1% | 0.85 | -64.2% |
| `alpha_2818_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_so` | ETHUSDT | 1d | short_only | -7.2% | -1.2% | 40.8% | 0.11 | -0.07 | 0.43 | +17.7% | 11 | 54.5% | 1.16 | +154.9% |
| `alpha_2819_ethusdt_4h_comp_kalman_eff_impulse_ef_agree_so` | ETHUSDT | 4h | short_only | +123.0% | +17.4% | 32.2% | 0.68 | 0.65 | 0.74 | +31.7% | 161 | 44.7% | 1.44 | -64.2% |
| `alpha_2820_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +86.9% | +11.0% | 29.7% | 0.56 | 0.81 | 0.08 | -2.3% | 28 | 53.6% | 2.04 | +154.9% |
| `alpha_2821_ethusdt_4h_asymmetric_semivariance_60_0_42_momentum_s` | ETHUSDT | 4h | short_only | +59.0% | +9.7% | 57.9% | 0.44 | 0.24 | 0.92 | +47.6% | 50 | 46.0% | 1.45 | -64.2% |
| `alpha_2822_ethusdt_30m_gp_sub_ema8_ret_4_max2_gt05_0_5_lo` | ETHUSDT | 30m | long_only | +6.9% | +2.2% | 1.2% | 0.60 | 0.80 | -1.05 | -0.7% | 3 | 66.7% | 10.24 | -35.4% |
| `alpha_2823_ethusdt_1h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -73.2% | -28.1% | 82.7% | -0.39 | -0.35 | -0.49 | -39.4% | 684 | 31.1% | 0.92 | +15.5% |
| `alpha_2824_ethusdt_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +78.0% | +12.2% | 32.7% | 0.55 | 0.63 | 0.38 | +10.8% | 161 | 42.9% | 1.31 | -64.2% |
| `alpha_2825_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_so` | ETHUSDT | 1d | short_only | +45.3% | +6.4% | 54.4% | 0.36 | 0.21 | 0.78 | +40.6% | 70 | 72.9% | 1.41 | +154.9% |
| `alpha_2826_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_ls` | ETHUSDT | 1h | long_short | -95.9% | -55.1% | 96.1% | -1.43 | -1.94 | -0.27 | -26.0% | 1,686 | 54.6% | 0.81 | +15.5% |
| `alpha_2827_ethusdt_5m_gp_min2_diff4_max2_eff_8_re_0_5_lo` | ETHUSDT | 5m | long_only | -21.7% | -15.3% | 24.1% | -1.58 | -2.15 | -0.67 | -4.0% | 278 | 30.9% | 0.69 | -42.5% |
| `alpha_2828_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_so` | ETHUSDT | 1d | short_only | -46.1% | -9.8% | 59.5% | -0.21 | -0.09 | -0.47 | -29.4% | 106 | 43.4% | 0.83 | +154.9% |
| `alpha_2829_ethusdt_1d_asymmetric_semivariance_60_0_32_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -29.5% | 100.0% | 0.44 | 0.23 | 0.79 | -100.0% | 29 | 44.8% | 0.52 | +154.9% |
| `alpha_2830_ethusdt_1h_comp_asymmetric_ibs_revers_dip_in_lo` | ETHUSDT | 1h | long_only | -51.6% | -16.6% | 57.4% | -0.70 | -0.01 | -2.30 | -47.7% | 1,335 | 55.1% | 0.88 | +15.5% |
| `alpha_2831_ethusdt_4h_kalman_efficiency_trend_12_5_0_55_3_30_so` | ETHUSDT | 4h | short_only | +35.4% | +6.3% | 44.5% | 0.35 | 0.36 | 0.32 | +7.9% | 112 | 41.1% | 1.23 | -64.2% |
| `alpha_2832_ethusdt_15m_gp_add_mul_min2_eff_32_ret_0_3_ls` | ETHUSDT | 15m | long_short | -80.7% | -48.7% | 82.0% | -2.55 | -2.48 | -2.74 | -38.0% | 1,837 | 29.1% | 0.74 | -57.7% |
| `alpha_2833_ethusdt_4h_liquidity_sweep_reversal_60_0_38_16_lo` | ETHUSDT | 4h | long_only | -57.1% | -15.6% | 65.6% | -0.33 | -0.22 | -0.61 | -31.2% | 89 | 57.3% | 0.80 | -64.2% |
| `alpha_2834_ethusdt_4h_hurst_variance_regime_6_36_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -82.9% | -29.8% | 84.9% | -0.83 | -0.89 | -0.71 | -39.8% | 493 | 39.5% | 0.75 | -64.2% |
| `alpha_2835_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_so` | ETHUSDT | 1d | short_only | -52.1% | -11.5% | 63.3% | -0.33 | -0.32 | -0.38 | -15.9% | 41 | 51.2% | 0.67 | +154.9% |
| `alpha_2836_ethusdt_1h_gp_sub_min2_tanh_ret_8_wick_0_35_so` | ETHUSDT | 1h | short_only | -96.9% | -58.2% | 97.3% | -1.78 | -1.82 | -1.70 | -65.7% | 2,729 | 40.0% | 0.78 | +15.5% |
| `alpha_2837_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +7.2% | +1.2% | 47.0% | 0.19 | 0.09 | 0.41 | +15.0% | 28 | 57.1% | 1.20 | +154.9% |
| `alpha_2838_ethusdt_1h_kalman_efficiency_trend_18_5_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -43.6% | -13.3% | 61.3% | -0.07 | 0.05 | -0.33 | -29.7% | 567 | 31.9% | 0.98 | +15.5% |
| `alpha_2839_ethusdt_30m_gp_sub_ret_8_mul_gt05_volr_0_5_lo` | ETHUSDT | 30m | long_only | -39.2% | -15.2% | 46.9% | -0.58 | -0.46 | -1.04 | -16.0% | 646 | 34.1% | 0.88 | -35.4% |
| `alpha_2840_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 4h | long_short | -96.7% | -49.4% | 97.9% | -0.80 | -0.89 | -0.59 | -56.1% | 325 | 62.1% | 0.73 | -64.2% |
| `alpha_2841_ethusdt_1h_comp_kalman_eff_donchian_b_filter_so` | ETHUSDT | 1h | short_only | -56.9% | -19.0% | 66.8% | -0.48 | -0.79 | 0.05 | -6.7% | 338 | 34.6% | 0.86 | +15.5% |
| `alpha_2842_ethusdt_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +33.6% | +6.0% | 21.4% | 0.39 | 0.58 | 0.00 | -3.2% | 119 | 45.4% | 1.26 | -64.2% |
| `alpha_2843_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_so` | ETHUSDT | 1d | short_only | -43.8% | -9.2% | 55.5% | -0.28 | -0.34 | -0.18 | -15.7% | 67 | 49.2% | 0.76 | +154.9% |
| `alpha_2844_ethusdt_15m_gp_ema20_min2_eff_8_sub_ret_0_3_ls` | ETHUSDT | 15m | long_short | -75.4% | -43.4% | 80.0% | -0.89 | -0.59 | -1.86 | -45.7% | 1,642 | 38.7% | 0.90 | -57.7% |
| `alpha_2845_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 1d | long_only | -76.0% | -21.2% | 81.4% | -0.23 | 0.07 | -0.97 | -65.7% | 32 | 53.1% | 0.74 | +154.9% |
| `alpha_2846_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_so` | ETHUSDT | 1h | short_only | -83.3% | -36.1% | 87.6% | -0.96 | -1.51 | 0.53 | +16.0% | 862 | 52.5% | 0.81 | +15.5% |
| `alpha_2847_ethusdt_4h_comp_asymmetric_ibs_revers_dip_in_lo` | ETHUSDT | 4h | long_only | -22.2% | -4.9% | 29.0% | -0.14 | 0.02 | -0.49 | -17.3% | 358 | 56.4% | 0.95 | -64.2% |
| `alpha_2848_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_so` | ETHUSDT | 1d | short_only | -26.4% | -5.0% | 76.0% | 0.08 | -0.41 | 1.49 | +128.9% | 19 | 42.1% | 1.02 | +154.9% |
| `alpha_2849_ethusdt_5m_gp_max2_add_tanh_ret_8_wick_0_5_lo` | ETHUSDT | 5m | long_only | -100.0% | -100.0% | 100.0% | -23.11 | -23.46 | -22.36 | -98.7% | 14,145 | 24.3% | 0.39 | -42.5% |
| `alpha_2850_ethusdt_4h_kalman_efficiency_trend_40_3_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +139.3% | +19.1% | 60.8% | 0.62 | 0.32 | 1.44 | +103.2% | 85 | 41.2% | 1.52 | -64.2% |
| `alpha_2851_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_so` | ETHUSDT | 1d | short_only | -35.2% | -7.0% | 43.6% | -0.48 | -0.26 | -0.84 | -24.5% | 19 | 26.3% | 0.39 | +154.9% |
| `alpha_2852_ethusdt_4h_hurst_variance_regime_6_36_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -81.6% | -28.8% | 83.6% | -0.90 | -0.72 | -1.26 | -53.2% | 431 | 38.8% | 0.72 | -64.2% |
| `alpha_2853_ethusdt_4h_liquidity_sweep_reversal_60_0_38_10_ls` | ETHUSDT | 4h | long_short | -83.9% | -30.6% | 86.6% | -0.71 | -0.68 | -0.77 | -43.9% | 209 | 56.5% | 0.74 | -64.2% |
| `alpha_2854_ethusdt_1d_gp_add_diff4_min2_volr_8_32_0_3_ls` | ETHUSDT | 1d | long_short | -99.8% | -64.8% | 99.9% | -1.36 | -1.73 | -0.40 | -51.1% | 520 | 41.0% | 0.62 | +154.9% |
| `alpha_2855_ethusdt_1h_kalman_efficiency_trend_18_3_0_25_3_30_so` | ETHUSDT | 1h | short_only | -57.7% | -19.3% | 72.3% | -0.48 | -0.80 | 0.12 | -3.3% | 314 | 30.6% | 0.85 | +15.5% |
| `alpha_2856_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +504.5% | +35.0% | 49.6% | 1.00 | 0.71 | 1.61 | +175.3% | 71 | 53.5% | 2.26 | +154.9% |
| `alpha_2857_ethusdt_30m_gp_mul_add_ret_32_wick_4_gt_0_5_lo` | ETHUSDT | 30m | long_only | -20.8% | -7.4% | 25.6% | -0.86 | -0.79 | -1.03 | -8.3% | 316 | 37.3% | 0.77 | -35.4% |
| `alpha_2858_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_so` | ETHUSDT | 1h | short_only | -90.1% | -43.9% | 93.1% | -1.08 | -1.41 | -0.28 | -22.5% | 721 | 50.8% | 0.76 | +15.5% |
| `alpha_2859_ethusdt_4h_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 4h | long_short | -97.8% | -53.6% | 98.4% | -0.86 | -0.70 | -1.25 | -76.8% | 289 | 63.3% | 0.70 | -64.2% |
| `alpha_2860_ethusdt_1h_comp_hurst_vari_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | -37.5% | -11.1% | 38.9% | -0.88 | -0.99 | -0.63 | -10.3% | 366 | 32.0% | 0.75 | +15.5% |
| `alpha_2861_ethusdt_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +57.0% | +9.5% | 29.3% | 0.52 | 0.86 | -0.20 | -10.3% | 107 | 44.9% | 1.34 | -64.2% |
| `alpha_2862_ethusdt_15m_gp_sub_min2_ret_8_wick_4_gt_0_35_so` | ETHUSDT | 15m | short_only | -99.6% | -89.5% | 99.7% | -4.47 | -4.17 | -5.47 | -81.2% | 6,613 | 35.3% | 0.72 | -57.7% |
| `alpha_2863_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -87.9% | -29.7% | 92.5% | -0.86 | -0.78 | -1.03 | -59.7% | 77 | 41.6% | 0.51 | +154.9% |
| `alpha_2864_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_so` | ETHUSDT | 1d | short_only | -51.4% | -11.3% | 84.2% | 0.07 | 0.11 | -0.13 | -10.7% | 34 | 44.1% | 0.72 | +154.9% |
| `alpha_2865_ethusdt_5m_gp_max2_eff_8_neg_sub_fundz_0_5_lo` | ETHUSDT | 5m | long_only | -99.4% | -97.0% | 99.5% | -8.73 | -8.99 | -8.11 | -76.8% | 4,908 | 23.4% | 0.57 | -42.5% |
| `alpha_2866_ethusdt_1d_asymmetric_semivariance_60_0_42_contrarian` | ETHUSDT | 1d | long_short | +9.8% | +1.6% | 83.1% | 0.44 | 0.53 | 0.39 | -40.7% | 20 | 60.0% | 1.35 | +154.9% |
| `alpha_2867_ethusdt_4h_kalman_efficiency_trend_12_8_0_25_3_30_so` | ETHUSDT | 4h | short_only | +79.2% | +12.4% | 45.2% | 0.49 | 0.44 | 0.60 | +27.6% | 142 | 38.7% | 1.30 | -64.2% |
| `alpha_2868_ethusdt_4h_hurst_variance_regime_6_48_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -74.2% | -23.8% | 80.7% | -0.55 | -0.65 | -0.34 | -26.3% | 549 | 38.6% | 0.83 | -64.2% |
| `alpha_2869_ethusdt_1h_comp_heiken_ma_donchian_b_filter_ls` | ETHUSDT | 1h | long_short | -74.5% | -29.0% | 85.4% | -0.45 | -0.66 | 0.01 | -14.6% | 927 | 30.9% | 0.92 | +15.5% |
| `alpha_2870_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_so` | ETHUSDT | 1d | short_only | -35.6% | -7.1% | 72.3% | -0.05 | -0.60 | 1.16 | +87.2% | 16 | 50.0% | 0.90 | +154.9% |
| `alpha_2871_ethusdt_30m_gp_sub_ret_8_add_tanh_ret_8_0_5_lo` | ETHUSDT | 30m | long_only | +20.3% | +6.3% | 15.9% | 0.46 | 0.73 | -0.37 | -5.0% | 221 | 37.1% | 1.20 | -35.4% |
| `alpha_2872_ethusdt_4h_comp_hurst_vari_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | -34.4% | -8.1% | 49.3% | -0.30 | 0.20 | -1.79 | -38.9% | 316 | 35.1% | 0.90 | -64.2% |
| `alpha_2873_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_so` | ETHUSDT | 1h | short_only | -91.4% | -45.9% | 91.8% | -1.94 | -2.42 | -0.64 | -21.6% | 915 | 46.7% | 0.66 | +15.5% |
| `alpha_2874_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +150.8% | +16.6% | 65.7% | 0.57 | 0.13 | 1.60 | +200.2% | 60 | 53.3% | 1.61 | +154.9% |
| `alpha_2875_ethusdt_5m_gp_mul_ema20_ret_32_mul_gt0_0_5_lo` | ETHUSDT | 5m | long_only | -67.6% | -53.4% | 69.4% | -5.05 | -5.08 | -5.09 | -32.7% | 1,208 | 32.5% | 0.54 | -42.5% |
| `alpha_2876_ethusdt_1h_kalman_efficiency_trend_18_3_0_4_3_30_so` | ETHUSDT | 1h | short_only | -6.1% | -1.5% | 42.9% | 0.10 | 0.22 | -0.13 | -12.3% | 231 | 35.5% | 1.03 | +15.5% |
| `alpha_2877_ethusdt_4h_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 4h | long_short | -95.6% | -46.6% | 96.7% | -0.72 | -0.46 | -1.36 | -76.5% | 236 | 62.3% | 0.73 | -64.2% |
| `alpha_2878_ethusdt_1d_comp_rsi_regime_impulse_ef_agree_so` | ETHUSDT | 1d | short_only | -40.5% | -8.3% | 75.6% | -0.06 | -0.56 | 1.13 | +84.3% | 52 | 34.6% | 0.90 | +154.9% |
| `alpha_2879_ethusdt_15m_gp_ema8_min2_eff_8_sub_ret_0_3_ls` | ETHUSDT | 15m | long_short | -92.6% | -65.2% | 94.9% | -1.83 | -1.58 | -2.65 | -58.2% | 3,141 | 33.8% | 0.85 | -57.7% |
| `alpha_2880_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_so` | ETHUSDT | 4h | short_only | -65.0% | -19.0% | 87.0% | -0.33 | -0.49 | 0.04 | -9.1% | 260 | 53.1% | 0.88 | -64.2% |
| `alpha_2881_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 1d | long_only | -72.0% | -19.1% | 78.4% | -0.27 | 0.07 | -0.98 | -64.3% | 27 | 48.1% | 0.71 | +154.9% |
| `alpha_2882_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 4h | long_short | +198.9% | +24.5% | 47.8% | 0.72 | 0.83 | 0.45 | +17.1% | 377 | 41.6% | 1.25 | -64.2% |
| `alpha_2883_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_so` | ETHUSDT | 1d | short_only | -5.1% | -0.9% | 35.4% | 0.03 | 0.05 | 0.01 | -4.1% | 38 | 52.6% | 1.03 | +154.9% |
| `alpha_2884_ethusdt_1h_gp_min2_ema20_volr_8_32_max_0_3_ls` | ETHUSDT | 1h | long_short | -31.8% | -9.1% | 43.9% | -0.11 | 0.07 | -0.47 | -25.5% | 837 | 34.9% | 0.98 | +15.5% |
| `alpha_2885_ethusdt_4h_hurst_variance_regime_6_48_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -69.6% | -21.2% | 74.7% | -0.58 | -0.69 | -0.38 | -26.0% | 460 | 37.6% | 0.80 | -64.2% |
| `alpha_2886_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_so` | ETHUSDT | 1d | short_only | -66.6% | -16.7% | 97.9% | 0.43 | 0.54 | -0.44 | -29.6% | 25 | 48.0% | 0.49 | +154.9% |
| `alpha_2887_ethusdt_1h_comp_rsi_regime_vwap_volum_filter_lo` | ETHUSDT | 1h | long_only | -14.4% | -3.8% | 50.6% | 0.02 | 0.22 | -0.52 | -19.5% | 792 | 37.6% | 1.00 | +15.5% |
| `alpha_2888_ethusdt_1h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -28.4% | -8.0% | 54.8% | 0.02 | 0.43 | -0.80 | -44.7% | 474 | 33.8% | 1.01 | +15.5% |
| `alpha_2889_ethusdt_30m_gp_min2_min2_ema8_volr_6_24_0_5_lo` | ETHUSDT | 30m | long_only | -1.9% | -0.6% | 1.9% | -0.77 | 0.00 | -1.41 | -1.9% | 5 | 20.0% | 0.17 | -35.4% |
| `alpha_2890_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust` | ETHUSDT | 1d | short_only | +25.1% | +3.8% | 27.6% | 0.28 | 0.14 | 0.50 | +20.3% | 18 | 50.0% | 1.56 | +154.9% |
| `alpha_2891_ethusdt_4h_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 4h | long_only | -58.1% | -16.0% | 67.7% | -0.06 | 0.18 | -0.67 | -49.6% | 172 | 57.0% | 0.96 | -64.2% |
| `alpha_2892_ethusdt_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | ETHUSDT | 15m | long_short | -82.7% | -50.9% | 88.1% | -1.25 | -1.43 | -0.75 | -24.8% | 1,887 | 39.4% | 0.87 | -57.7% |
| `alpha_2893_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_ls` | ETHUSDT | 1h | long_short | -96.8% | -57.8% | 97.1% | -1.32 | -1.44 | -1.07 | -60.9% | 1,475 | 57.0% | 0.80 | +15.5% |
| `alpha_2894_ethusdt_4h_comp_hurst_vari_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | +30.9% | +5.5% | 26.3% | 0.41 | 0.79 | -0.72 | -15.1% | 165 | 37.0% | 1.24 | -64.2% |
| `alpha_2895_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_so` | ETHUSDT | 1d | short_only | -14.2% | -2.5% | 56.1% | 0.08 | -0.38 | 1.03 | +73.0% | 13 | 46.1% | 1.07 | +154.9% |
| `alpha_2896_ethusdt_5m_gp_min2_min2_neg_vsurge_36_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -42.5% |
| `alpha_2897_nasdaq_1d_gp_sub_ema20_ret_4_max2_gt0_0_35_so` | NASDAQ | 1d | short_only | +0.4% | +0.6% | 4.8% | 0.12 | -0.68 | 0.87 | +1.9% | 8 | 50.0% | 1.12 | +7.2% |
| `alpha_2898_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_so` | NASDAQ | 4h | short_only | -11.9% | -17.0% | 14.0% | -1.00 | -2.16 | 0.15 | +0.1% | 7 | 28.6% | 0.35 | +7.0% |
| `alpha_2899_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | short_only | -4.0% | -5.8% | 8.2% | -0.71 | -0.19 | -1.66 | -3.2% | 3 | 0.0% | 0.00 | +7.2% |
| `alpha_2900_nasdaq_4h_liquidity_sweep_reversal_16_0_38_10_so` | NASDAQ | 4h | short_only | +3.9% | +5.7% | 13.2% | 0.47 | -0.78 | 2.27 | +8.6% | 37 | 48.6% | 1.20 | +7.0% |
| `alpha_2901_nasdaq_1h_comp_heiken_ma_vwap_volum_filter_ls` | NASDAQ | 1h | long_short | -27.1% | -37.1% | 32.0% | -2.77 | -3.49 | -1.38 | -5.4% | 252 | 33.3% | 0.66 | +6.9% |
| `alpha_2902_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_so` | NASDAQ | 1d | short_only | +0.9% | +1.4% | 0.3% | 1.28 | 1.53 | 0.00 | +0.0% | 2 | 100.0% | 999.00 | +7.2% |
| `alpha_2903_nasdaq_30m_gp_add_mul_min2_eff_32_ret_0_5_lo` | NASDAQ | 30m | long_only | -21.7% | -30.2% | 25.3% | -3.94 | -3.66 | -4.58 | -8.3% | 217 | 27.2% | 0.53 | +6.9% |
| `alpha_2904_nasdaq_1h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | NASDAQ | 1h | long_short | -11.8% | -16.8% | 20.5% | -0.98 | -0.24 | -2.56 | -9.5% | 94 | 35.1% | 0.75 | +6.9% |
| `alpha_2905_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 4h | long_only | +12.1% | +18.3% | 4.3% | 1.82 | 2.74 | -0.74 | -1.3% | 18 | 72.2% | 2.58 | +7.0% |
| `alpha_2906_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_so` | NASDAQ | 4h | short_only | -0.2% | -0.4% | 2.9% | -0.08 | 1.32 | -2.01 | -2.0% | 2 | 50.0% | 0.90 | +7.0% |
| `alpha_2907_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_ls` | NASDAQ | 1h | long_short | -27.4% | -37.4% | 32.8% | -2.55 | -3.12 | -1.56 | -6.9% | 290 | 49.7% | 0.71 | +6.9% |
| `alpha_2908_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_so` | NASDAQ | 1d | short_only | +5.1% | +7.6% | 9.4% | 0.52 | -1.47 | 1.97 | +11.1% | 2 | 50.0% | 2.05 | +7.2% |
| `alpha_2909_nasdaq_5m_gp_add_mul_eff_16_min2_volr_0_5_lo` | NASDAQ | 5m | long_only | -41.1% | -54.0% | 42.3% | -7.49 | -8.20 | -6.06 | -12.9% | 592 | 20.1% | 0.44 | +6.9% |
| `alpha_2910_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_ls` | NASDAQ | 4h | long_short | -20.6% | -28.7% | 24.8% | -2.91 | -4.01 | -0.98 | -2.8% | 148 | 32.4% | 0.56 | +7.0% |
| `alpha_2911_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 1d | short_only | +1.1% | +1.7% | 3.0% | 0.34 | 0.59 | -0.15 | -0.2% | 2 | 50.0% | 4.41 | +7.2% |
| `alpha_2912_nasdaq_15m_gp_diff4_mul_ltm05_ret_16_m_0_3_ls` | NASDAQ | 15m | long_short | -90.5% | -96.8% | 90.5% | -20.88 | -21.38 | -20.82 | -56.3% | 2,425 | 20.7% | 0.26 | +7.0% |
| `alpha_2913_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_so` | NASDAQ | 1d | short_only | +4.2% | +6.3% | 8.2% | 0.54 | -0.23 | 1.43 | +5.4% | 10 | 60.0% | 1.40 | +7.2% |
| `alpha_2914_nasdaq_4h_kalman_efficiency_trend_28_8_0_55_3_30_ls` | NASDAQ | 4h | long_short | -0.9% | -1.3% | 18.8% | 0.04 | 0.16 | -0.12 | -1.5% | 23 | 39.1% | 1.02 | +7.0% |
| `alpha_2915_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_so` | NASDAQ | 1d | short_only | +2.3% | +3.4% | 4.6% | 0.39 | 0.53 | -0.19 | -0.2% | 3 | 66.7% | 10.84 | +7.2% |
| `alpha_2916_nasdaq_4h_gp_max2_min2_gt10_ret_16_vo_0_5_lo` | NASDAQ | 4h | long_only | -0.4% | -0.6% | 1.0% | -0.43 | -0.51 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +7.0% |
| `alpha_2917_nasdaq_1h_gp_min2_ltm05_add_fundz_9_r_0_3_ls` | NASDAQ | 1h | long_short | -19.5% | -27.3% | 25.1% | -2.11 | -4.35 | 2.01 | +6.7% | 143 | 41.3% | 0.67 | +6.9% |
| `alpha_2918_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +6.9% | +10.3% | 1.1% | 2.23 | 2.67 | 0.44 | +0.1% | 11 | 63.6% | 5.59 | +7.0% |
| `alpha_2919_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_so` | NASDAQ | 1d | short_only | -5.0% | -7.2% | 10.1% | -0.71 | -0.29 | -1.66 | -3.5% | 9 | 33.3% | 0.57 | +7.2% |
| `alpha_2920_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 1h | long_short | -27.9% | -38.1% | 30.9% | -2.35 | -2.88 | -1.49 | -7.6% | 248 | 48.8% | 0.71 | +6.9% |
| `alpha_2921_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 4h | long_only | -8.4% | -12.1% | 18.9% | -0.56 | -0.05 | -1.29 | -7.6% | 17 | 47.1% | 0.49 | +7.0% |
| `alpha_2922_nasdaq_1h_comp_heiken_ma_donchian_b_filter_lo` | NASDAQ | 1h | long_only | -2.9% | -4.2% | 13.2% | -0.23 | 0.87 | -2.69 | -7.9% | 85 | 36.5% | 0.94 | +6.9% |
| `alpha_2923_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | NASDAQ | 1d | short_only | -2.8% | -4.0% | 6.4% | -0.48 | 1.33 | -2.86 | -6.3% | 2 | 50.0% | 0.60 | +7.2% |
| `alpha_2924_nasdaq_1h_kalman_efficiency_trend_18_8_0_25_3_30_ls` | NASDAQ | 1h | long_short | -11.2% | -16.0% | 20.7% | -0.75 | 0.08 | -2.43 | -11.1% | 123 | 37.4% | 0.82 | +6.9% |
| `alpha_2925_nasdaq_30m_gp_min2_add_fundz_9_wick_1_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_2926_nasdaq_4h_hurst_variance_regime_6_36_0_12_1_6_lo` | NASDAQ | 4h | long_only | -14.7% | -20.8% | 19.2% | -1.53 | -1.50 | -1.63 | -6.0% | 84 | 39.3% | 0.61 | +7.0% |
| `alpha_2927_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 1d | short_only | +0.3% | +0.5% | 3.0% | 0.17 | 0.65 | -0.15 | -0.2% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_2928_nasdaq_5m_gp_ema20_min2_mul_ret_8_vol_0_5_lo` | NASDAQ | 5m | long_only | -2.0% | -2.9% | 2.5% | -2.36 | -2.53 | -2.22 | -0.7% | 7 | 0.0% | 0.00 | +6.9% |
| `alpha_2929_nasdaq_4h_liquidity_sweep_reversal_24_0_38_10_ls` | NASDAQ | 4h | long_short | -11.2% | -15.9% | 19.8% | -0.89 | -1.96 | 0.62 | +2.4% | 50 | 42.0% | 0.70 | +7.0% |
| `alpha_2930_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_so` | NASDAQ | 1d | short_only | +4.1% | +6.0% | 3.6% | 0.67 | -1.48 | 2.32 | +7.4% | 3 | 66.7% | 2.36 | +7.2% |
| `alpha_2931_nasdaq_15m_gp_add_diff4_min2_fundz_9_r_0_3_ls` | NASDAQ | 15m | long_short | -94.7% | -98.6% | 94.7% | -23.35 | -25.34 | -19.75 | -56.7% | 2,838 | 23.5% | 0.32 | +7.0% |
| `alpha_2932_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_so` | NASDAQ | 1d | short_only | +3.3% | +4.9% | 8.8% | 0.38 | -2.23 | 2.16 | +12.0% | 2 | 50.0% | 1.55 | +7.2% |
| `alpha_2933_nasdaq_4h_comp_hurst_vari_impulse_ef_agree_ls` | NASDAQ | 4h | long_short | -4.0% | -5.8% | 8.0% | -0.76 | -1.49 | 0.31 | +0.5% | 53 | 30.2% | 0.77 | +7.0% |
| `alpha_2934_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_so` | NASDAQ | 1h | short_only | -18.3% | -25.7% | 25.5% | -1.79 | -3.79 | 2.01 | +7.3% | 155 | 45.2% | 0.69 | +6.9% |
| `alpha_2935_nasdaq_4h_kalman_efficiency_trend_40_3_0_25_3_30_ls` | NASDAQ | 4h | long_short | -11.4% | -16.3% | 24.6% | -0.82 | -0.21 | -1.69 | -9.6% | 20 | 30.0% | 0.67 | +7.0% |
| `alpha_2936_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_2937_nasdaq_30m_gp_sub_ret_8_mul_eff_32_gt0_0_5_lo` | NASDAQ | 30m | long_only | -18.4% | -25.8% | 21.7% | -3.48 | -3.08 | -4.55 | -7.0% | 197 | 28.4% | 0.55 | +6.9% |
| `alpha_2938_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_so` | NASDAQ | 1d | short_only | -2.2% | -3.1% | 3.1% | -0.63 | 0.38 | -4.68 | -3.0% | 7 | 42.9% | 0.50 | +7.2% |
| `alpha_2939_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 4h | long_short | -0.4% | -0.5% | 13.0% | 0.08 | 0.00 | 0.21 | +0.4% | 24 | 54.2% | 1.01 | +7.0% |
| `alpha_2940_nasdaq_1h_comp_hurst_vari_impulse_ef_agree_lo` | NASDAQ | 1h | long_only | -11.2% | -15.9% | 11.9% | -3.67 | -2.82 | -5.38 | -5.7% | 82 | 31.7% | 0.34 | +6.9% |
| `alpha_2941_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_so` | NASDAQ | 1d | short_only | +6.0% | +8.9% | 7.0% | 0.81 | 0.44 | 1.91 | +3.7% | 3 | 66.7% | 11.99 | +7.2% |
| `alpha_2942_nasdaq_1h_kalman_efficiency_trend_18_8_0_4_3_30_ls` | NASDAQ | 1h | long_short | -5.6% | -8.2% | 18.5% | -0.36 | 0.55 | -2.16 | -9.3% | 109 | 36.7% | 0.91 | +6.9% |
| `alpha_2943_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +5.1% | +7.5% | 4.5% | 1.31 | 1.49 | 0.89 | +0.3% | 11 | 54.5% | 2.43 | +7.0% |
| `alpha_2944_nasdaq_5m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | NASDAQ | 5m | long_only | -0.9% | -1.3% | 2.4% | -0.52 | -0.67 | -0.08 | -0.0% | 44 | 29.6% | 0.83 | +6.9% |
| `alpha_2945_nasdaq_4h_hurst_variance_regime_6_36_0_16_1_8_lo` | NASDAQ | 4h | long_only | -17.5% | -24.6% | 20.9% | -2.05 | -1.54 | -3.03 | -9.3% | 75 | 40.0% | 0.48 | +7.0% |
| `alpha_2946_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 1d | short_only | -0.7% | -1.0% | 3.0% | -0.39 | 0.00 | -0.72 | -0.7% | 1 | 0.0% | 0.00 | +7.2% |
| `alpha_2947_nasdaq_15m_gp_min2_eff_8_sub_ret_8_wic_0_3_ls` | NASDAQ | 15m | long_short | -90.5% | -96.8% | 90.7% | -15.30 | -18.71 | -10.85 | -47.5% | 2,102 | 18.1% | 0.37 | +7.0% |
| `alpha_2948_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_ls` | NASDAQ | 1h | long_short | -23.3% | -32.2% | 25.0% | -2.33 | -3.98 | -0.34 | -2.0% | 292 | 40.4% | 0.70 | +6.9% |
| `alpha_2949_nasdaq_4h_comp_kalman_eff_donchian_b_filter_lo` | NASDAQ | 4h | long_only | +0.7% | +1.0% | 11.0% | 0.14 | 1.14 | -2.58 | -5.5% | 18 | 38.9% | 1.07 | +7.0% |
| `alpha_2950_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_so` | NASDAQ | 1d | short_only | +10.7% | +16.1% | 6.8% | 1.06 | 0.00 | 1.93 | +10.7% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_2951_nasdaq_1h_gp_min2_add_neg_eff_8_volr_0_3_ls` | NASDAQ | 1h | long_short | -42.8% | -56.0% | 44.3% | -3.90 | -6.52 | -0.15 | -1.5% | 311 | 28.3% | 0.55 | +6.9% |
| `alpha_2952_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +0.2% | +0.3% | 1.1% | 0.17 | 0.20 | 0.00 | +0.0% | 7 | 57.1% | 1.17 | +7.0% |
| `alpha_2953_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_so` | NASDAQ | 1d | short_only | -1.1% | -1.6% | 2.7% | -0.39 | -0.47 | 0.00 | +0.0% | 4 | 50.0% | 0.57 | +7.2% |
| `alpha_2954_nasdaq_1h_comp_heiken_ma_donchian_b_filter_ls` | NASDAQ | 1h | long_short | -7.9% | -11.4% | 18.4% | -0.48 | -0.10 | -1.25 | -6.2% | 159 | 36.5% | 0.91 | +6.9% |
| `alpha_2955_nasdaq_30m_gp_ema20_min2_sub_ret_8_vsu_0_5_lo` | NASDAQ | 30m | long_only | -0.5% | -0.7% | 0.5% | -1.21 | 0.00 | -2.22 | -0.5% | 1 | 0.0% | 0.00 | +6.9% |
| `alpha_2956_nasdaq_4h_liquidity_sweep_reversal_16_0_38_16_so` | NASDAQ | 4h | short_only | -1.8% | -2.6% | 17.7% | -0.10 | -1.64 | 2.26 | +9.2% | 31 | 54.8% | 0.96 | +7.0% |
| `alpha_2957_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 4h | long_short | -6.9% | -9.9% | 13.0% | -0.41 | -0.09 | -0.90 | -5.6% | 15 | 53.3% | 0.65 | +7.0% |
| `alpha_2958_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_so` | NASDAQ | 1h | short_only | -2.5% | -3.6% | 10.7% | -0.19 | -0.05 | -0.45 | -1.8% | 53 | 37.7% | 0.90 | +6.9% |
| `alpha_2959_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_2960_nasdaq_5m_gp_sub_ret_16_mul_gt05_volr_0_5_lo` | NASDAQ | 5m | long_only | -65.7% | -79.2% | 66.4% | -15.03 | -15.94 | -13.24 | -26.4% | 990 | 16.5% | 0.27 | +6.9% |
| `alpha_2961_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_so` | NASDAQ | 1d | short_only | -0.7% | -1.0% | 2.2% | -0.42 | 0.00 | -0.77 | -0.7% | 1 | 0.0% | 0.00 | +7.2% |
| `alpha_2962_nasdaq_4h_hurst_variance_regime_6_36_0_2_2_0_lo` | NASDAQ | 4h | long_only | -20.2% | -28.1% | 22.8% | -2.61 | -3.02 | -1.90 | -5.6% | 69 | 37.7% | 0.39 | +7.0% |
| `alpha_2963_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_so` | NASDAQ | 1d | short_only | -8.2% | -11.8% | 11.5% | -0.74 | -0.72 | -0.88 | -4.4% | 5 | 40.0% | 0.26 | +7.2% |
| `alpha_2964_nasdaq_15m_gp_mul_ema20_vsurge_20_sub_0_3_ls` | NASDAQ | 15m | long_short | -29.8% | -40.5% | 31.7% | -4.42 | -5.35 | -2.49 | -6.3% | 349 | 29.2% | 0.58 | +7.0% |
| `alpha_2965_nasdaq_4h_kalman_efficiency_trend_40_3_0_4_3_30_ls` | NASDAQ | 4h | long_short | -3.0% | -4.3% | 17.0% | -0.19 | 0.74 | -1.44 | -6.9% | 14 | 35.7% | 0.90 | +7.0% |
| `alpha_2966_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_ls` | NASDAQ | 1h | long_short | -17.3% | -24.3% | 24.3% | -1.39 | -2.93 | 0.91 | +3.9% | 261 | 47.5% | 0.81 | +6.9% |
| `alpha_2967_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 4h | long_only | -8.2% | -11.9% | 18.6% | -0.49 | -0.24 | -0.84 | -6.0% | 14 | 35.7% | 0.56 | +7.0% |
| `alpha_2968_nasdaq_1h_comp_hurst_vari_vwap_volum_filter_lo` | NASDAQ | 1h | long_only | -11.0% | -15.7% | 12.2% | -3.85 | -2.46 | -6.26 | -7.1% | 55 | 21.8% | 0.26 | +6.9% |
| `alpha_2969_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -8.1% | -11.7% | 13.4% | -0.85 | -0.96 | -0.88 | -4.0% | 4 | 25.0% | 0.14 | +7.2% |
| `alpha_2970_nasdaq_30m_gp_mul_mul_ema8_wick_4_gt05_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_2971_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_so` | NASDAQ | 1d | short_only | +9.4% | +14.1% | 4.5% | 1.17 | 0.36 | 2.20 | +8.1% | 6 | 66.7% | 3.94 | +7.2% |
| `alpha_2972_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_so` | NASDAQ | 1h | short_only | -11.9% | -17.0% | 14.4% | -1.15 | -1.47 | -0.65 | -2.8% | 57 | 31.6% | 0.62 | +6.9% |
| `alpha_2973_nasdaq_15m_gp_ema20_mul_gt05_vsurge_20_0_3_ls` | NASDAQ | 15m | long_short | -5.3% | -7.7% | 11.1% | -0.71 | -0.48 | -1.14 | -3.0% | 158 | 38.0% | 0.87 | +7.0% |
| `alpha_2974_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 4h | long_short | +7.4% | +11.1% | 4.9% | 1.43 | 1.49 | 1.33 | +2.2% | 19 | 63.2% | 2.38 | +7.0% |
| `alpha_2975_nasdaq_5m_gp_mul_max2_fundz_9_volr_6_0_5_lo` | NASDAQ | 5m | long_only | -23.5% | -32.5% | 24.2% | -5.59 | -7.17 | -5.15 | -10.8% | 272 | 32.0% | 0.36 | +6.9% |
| `alpha_2976_nasdaq_4h_liquidity_sweep_reversal_24_0_38_16_ls` | NASDAQ | 4h | long_short | -9.4% | -13.4% | 19.0% | -0.60 | -1.85 | 1.11 | +5.6% | 43 | 58.1% | 0.78 | +7.0% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_1698_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 4h | 3.49 | +11.1% | 13.5% | 51 | 0.00 | `2026-12-10` |
| **#2** | `alpha_1699_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | 3.34 | +6.9% | 16.8% | 141 | 0.00 | `2026-12-10` |
| **#3** | `alpha_2179_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 4h | 3.19 | +5.6% | 10.7% | 34 | 0.00 | `2026-12-10` |
| **#4** | `alpha_1771_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | 2.96 | +6.2% | 16.8% | 128 | 0.00 | `2026-12-10` |
| **#5** | `alpha_2571_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | 2.62 | +6.9% | 4.6% | 35 | 0.00 | `2026-12-11` |
| **#6** | `alpha_2534_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_so` | NASDAQ | 4h | 2.59 | +11.0% | 18.3% | 30 | 0.00 | `2026-12-11` |
| **#7** | `alpha_2320_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_so` | NASDAQ | 4h | 2.51 | +10.0% | 17.7% | 38 | 0.00 | `2026-12-10` |
| **#8** | `alpha_2755_nasdaq_4h_liquidity_sweep_reversal_16_0_38_6_so` | NASDAQ | 4h | 2.48 | +7.3% | 8.9% | 44 | 0.00 | `2026-12-11` |
| **#9** | `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | 2.46 | +10.8% | 25.0% | 93 | 0.00 | `2026-12-09` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_2530_nasdaq_1d_hurst_variance_regime_8_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2551_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2772_nasdaq_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2576_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2719_nasdaq_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2930_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30`
- `alpha_2754_nasdaq_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2736_nasdaq_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2559_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2768_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2971_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2932_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2584_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2511_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2908_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2563_nasdaq_4h_asymmetric_semivariance_36_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2950_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2941_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2760_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2572_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2523_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2710_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2705_nasdaq_1d_gp_min2_neg_zs24_ret_4_sub_0_35_so`: เหตุผล `TRADES_LT_30`
- `alpha_2874_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2583_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_so`: เหตุผล `TRADES_LT_30`
- `alpha_2628_xauusd_1d_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2642_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2461_ethusdt_5m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2848_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2764_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2850_ethusdt_4h_kalman_efficiency_trend_40_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2706_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2913_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_2516_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2672_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2545_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2568_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2724_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2580_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2445_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2749_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2771_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2974_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_2442_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2460_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2496_ethusdt_1d_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2644_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2494_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2565_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_2763_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2502_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2870_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2577_nasdaq_1d_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2631_xauusd_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2878_ethusdt_1d_comp_rsi_regime_impulse_ef_agree_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2489_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2486_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_s`: เหตุผล `TRADES_LT_30`
- `alpha_2633_xauusd_1d_comp_asymmetric_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2618_xauusd_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2895_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2700_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2620_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_2821_ethusdt_4h_asymmetric_semivariance_60_0_42_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2589_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2470_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2943_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2476_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_s`: เหตุผล `TRADES_LT_30`
- `alpha_2897_nasdaq_1d_gp_sub_ema20_ret_4_max2_gt0_0_35_so`: เหตุผล `TRADES_LT_30`
- `alpha_2458_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2521_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2787_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2675_ethusdt_4h_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2829_ethusdt_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2825_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2477_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2463_ethusdt_4h_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2483_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2799_xauusd_15m_gp_ema20_min2_max2_wick_12_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2422_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2656_ethusdt_4h_kalman_efficiency_trend_28_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2449_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2431_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2676_ethusdt_1h_kalman_efficiency_trend_12_8_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2726_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2548_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2846_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2890_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2683_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2434_ethusdt_1d_gp_min2_min2_neg_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2918_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2818_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2785_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_2679_ethusdt_4h_kalman_efficiency_trend_40_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2837_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2866_ethusdt_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2654_ethusdt_1d_asymmetric_semivariance_60_0_22_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2780_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2707_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2467_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2509_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_2543_nasdaq_4h_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2459_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2699_ethusdt_4h_asymmetric_semivariance_60_0_32_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2495_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2669_ethusdt_1d_asymmetric_semivariance_60_0_32_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2452_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2658_ethusdt_4h_hurst_variance_regime_4_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2939_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2430_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_2648_ethusdt_1d_comp_asymmetric_liquidity_dip_in_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2691_ethusdt_1h_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2469_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2688_ethusdt_1d_asymmetric_semivariance_60_0_42_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2508_ethusdt_1h_comp_asymmetric_donchian_b_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2541_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2802_xauusd_1d_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2898_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2677_ethusdt_1d_gp_min2_diff4_max2_eff_8_re_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2409_xauusd_1d_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2512_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2855_ethusdt_1h_kalman_efficiency_trend_18_3_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2532_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2647_ethusdt_1h_kalman_efficiency_trend_12_8_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2820_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2610_xauusd_1d_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2464_ethusdt_1h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2394_xauusd_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2594_xauusd_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2614_xauusd_4h_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2841_ethusdt_1h_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2440_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2880_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2806_xauusd_1d_asymmetric_semivariance_24_0_32_momentum_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2462_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2811_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2869_ethusdt_1h_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2883_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2842_ethusdt_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2478_ethusdt_1h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2429_ethusdt_4h_gp_min2_min2_neg_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2444_ethusdt_5m_gp_min2_min2_ltm05_vsurge_3_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2499_ethusdt_30m_gp_min2_diff4_sub_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2517_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2641_ethusdt_4h_gp_min2_diff4_sub_ret_32_vo_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2664_ethusdt_30m_gp_min2_min2_neg_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2698_ethusdt_30m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2722_nasdaq_1d_comp_asymmetric_liquidity_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2741_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2777_nasdaq_30m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2789_xauusd_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2896_ethusdt_5m_gp_min2_min2_neg_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2925_nasdaq_30m_gp_min2_add_fundz_9_wick_1_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2936_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2959_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2970_nasdaq_30m_gp_mul_mul_ema8_wick_4_gt05_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2515_nasdaq_30m_gp_min2_ema8_zs24_ret_4_min_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2746_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2756_nasdaq_1h_comp_rsi_regime_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2902_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2391_xauusd_4h_gp_min2_add_neg_vsurge_36_v_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2727_nasdaq_30m_gp_ema20_min2_gt05_vsurge_2_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2916_nasdaq_4h_gp_max2_min2_gt10_ret_16_vo_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2457_ethusdt_30m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2952_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2779_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2953_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2728_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2794_xauusd_1d_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2480_ethusdt_4h_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2392_xauusd_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2617_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2433_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2944_nasdaq_5m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2740_nasdaq_4h_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2790_xauusd_1d_kalman_efficiency_trend_12_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2490_ethusdt_1h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2791_xauusd_1d_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2393_xauusd_4h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2914_nasdaq_4h_kalman_efficiency_trend_28_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2406_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2864_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2876_ethusdt_1h_kalman_efficiency_trend_18_3_0_4_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2513_nasdaq_1h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2482_ethusdt_4h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2400_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2911_nasdaq_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2927_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2951_nasdaq_1h_gp_min2_add_neg_eff_8_volr_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2673_ethusdt_4h_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2403_xauusd_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2659_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2427_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2632_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2593_xauusd_1d_asymmetric_semivariance_60_0_42_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2843_ethusdt_1d_hurst_variance_regime_3_48_0_16_1_8_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2738_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2915_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2555_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2861_ethusdt_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2575_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2667_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2510_nasdaq_4h_gp_min2_min2_ema8_volr_6_24_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2465_ethusdt_4h_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2491_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2807_xauusd_4h_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2535_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2413_xauusd_30m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2826_ethusdt_1h_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2678_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2484_ethusdt_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2858_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2474_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2562_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2649_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2564_nasdaq_30m_gp_mul_add_tanh_ret_32_wick_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2693_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2505_ethusdt_4h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2838_ethusdt_1h_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2782_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2868_ethusdt_4h_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2948_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2674_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2653_ethusdt_15m_gp_ema20_min2_eff_8_sub_ret_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2750_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2871_ethusdt_30m_gp_sub_ret_8_add_tanh_ret_8_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2835_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2885_ethusdt_4h_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2854_ethusdt_1d_gp_add_diff4_min2_volr_8_32_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2497_ethusdt_4h_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2708_nasdaq_4h_comp_asymmetric_donchian_b_filter_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2552_nasdaq_4h_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2605_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2886_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2958_nasdaq_1h_kalman_efficiency_trend_12_8_0_55_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2446_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2828_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2481_ethusdt_1h_gp_add_mul_min2_eff_32_ret_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2884_ethusdt_1h_gp_min2_ema20_volr_8_32_max_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2643_ethusdt_4h_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2637_xauusd_1d_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2847_ethusdt_4h_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2823_ethusdt_1h_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2425_xauusd_4h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2887_ethusdt_1h_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2447_ethusdt_4h_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2815_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2578_nasdaq_4h_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2625_xauusd_4h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2692_ethusdt_4h_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2689_ethusdt_4h_liquidity_sweep_reversal_60_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2498_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2595_xauusd_1d_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2765_nasdaq_4h_kalman_efficiency_trend_28_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2801_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2479_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2840_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2451_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2833_ethusdt_4h_liquidity_sweep_reversal_60_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2650_ethusdt_1h_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2860_ethusdt_1h_comp_hurst_vari_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2414_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2652_ethusdt_1d_hurst_variance_regime_8_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2873_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2455_ethusdt_1d_hurst_variance_regime_8_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2972_nasdaq_1h_kalman_efficiency_trend_18_3_0_25_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2661_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2827_ethusdt_5m_gp_min2_diff4_max2_eff_8_re_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2891_ethusdt_4h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2834_ethusdt_4h_hurst_variance_regime_6_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2894_ethusdt_4h_comp_hurst_vari_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2946_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2662_ethusdt_1h_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2623_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2905_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2767_nasdaq_4h_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2671_ethusdt_15m_gp_mul_min2_eff_16_ret_8_wi_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2636_xauusd_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2892_ethusdt_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2810_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2853_ethusdt_4h_liquidity_sweep_reversal_60_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2961_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2715_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2776_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2538_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2590_xauusd_4h_gp_diff4_mul_ltm05_ret_16_m_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2600_xauusd_30m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2888_ethusdt_1h_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2717_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2438_ethusdt_4h_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2507_ethusdt_4h_liquidity_sweep_reversal_60_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2657_ethusdt_4h_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2473_ethusdt_1d_hurst_variance_regime_8_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2851_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2800_xauusd_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2967_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2492_ethusdt_1d_hurst_variance_regime_8_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2588_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2963_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2969_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2488_ethusdt_4h_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2957_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2803_xauusd_4h_gp_min2_add_neg_vsurge_36_w_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2624_xauusd_1h_gp_mul_ema20_vsurge_20_sub_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2758_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2845_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2439_ethusdt_1d_hurst_variance_regime_8_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2910_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2881_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2702_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2506_ethusdt_1d_hurst_variance_regime_8_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2472_ethusdt_4h_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2609_xauusd_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2456_ethusdt_4h_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2731_nasdaq_1h_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2857_ethusdt_30m_gp_mul_add_ret_32_wick_4_gt_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2863_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2745_nasdaq_4h_asymmetric_semivariance_60_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2817_ethusdt_4h_gp_add_fundz_42_mul_min2_vo_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2839_ethusdt_30m_gp_sub_ret_8_mul_gt05_volr_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2822_ethusdt_30m_gp_sub_ema8_ret_4_max2_gt05_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2893_ethusdt_1h_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2533_nasdaq_30m_gp_min2_diff4_add_fundz_9_r_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2813_xauusd_4h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2626_xauusd_1d_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2528_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2973_nasdaq_15m_gp_ema20_mul_gt05_vsurge_20_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2411_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2622_xauusd_15m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2670_ethusdt_4h_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2493_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2686_ethusdt_1d_hurst_variance_regime_6_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2503_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2954_nasdaq_1h_comp_heiken_ma_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2859_ethusdt_4h_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2655_ethusdt_1h_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2714_nasdaq_1h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2602_xauusd_15m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2852_ethusdt_4h_hurst_variance_regime_6_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2556_nasdaq_1h_gp_ema8_sub_mul_ret_8_vsurg_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2921_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2725_nasdaq_4h_asymmetric_semivariance_60_0_32_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2436_ethusdt_1h_comp_asymmetric_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2877_ethusdt_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2525_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2448_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_t_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2730_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2901_nasdaq_1h_comp_heiken_ma_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2761_nasdaq_4h_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2889_ethusdt_30m_gp_min2_min2_ema8_volr_6_24_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2680_ethusdt_1h_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2531_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2965_nasdaq_4h_kalman_efficiency_trend_40_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2792_xauusd_4h_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2437_ethusdt_30m_gp_min2_min2_neg_vsurge_12_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2920_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2668_ethusdt_5m_gp_min2_min2_neg_wick_4_vol_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2907_nasdaq_1h_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2713_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2812_xauusd_30m_gp_ema20_min2_ret_16_volr_6_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2666_ethusdt_1d_hurst_variance_regime_6_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2926_nasdaq_4h_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2919_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2899_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2646_ethusdt_30m_gp_max2_min2_ret_4_wick_4_r_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2407_xauusd_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2762_nasdaq_1h_gp_min2_min2_ltm05_vsurge_3_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2597_xauusd_1h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2935_nasdaq_4h_kalman_efficiency_trend_40_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2450_ethusdt_1h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2684_ethusdt_5m_gp_add_mul_min2_eff_32_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2399_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2836_ethusdt_1h_gp_sub_min2_tanh_ret_8_wick_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2579_nasdaq_30m_gp_sub_fundz_21_mul_gt05_vo_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2687_ethusdt_15m_gp_min2_eff_32_mul_ltm05_re_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2581_nasdaq_4h_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2872_ethusdt_4h_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2690_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2778_nasdaq_4h_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2712_nasdaq_4h_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2629_xauusd_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2412_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2844_ethusdt_15m_gp_ema20_min2_eff_8_sub_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2501_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_w_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2557_nasdaq_4h_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2962_nasdaq_4h_hurst_variance_regime_6_36_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2546_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2421_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2558_nasdaq_1h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2906_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2416_xauusd_4h_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2748_nasdaq_1h_comp_hurst_vari_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2942_nasdaq_1h_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2561_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2475_ethusdt_5m_gp_min2_volr_8_32_vsurge_36_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2747_nasdaq_30m_gp_min2_mul_gt05_volr_8_32_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2781_nasdaq_5m_gp_mul_mul_gt05_vsurge_36_w_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2955_nasdaq_30m_gp_ema20_min2_sub_ret_8_vsu_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2928_nasdaq_5m_gp_ema20_min2_mul_ret_8_vol_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2423_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2567_nasdaq_4h_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2830_ethusdt_1h_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2742_nasdaq_4h_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2718_nasdaq_4h_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2752_nasdaq_4h_hurst_variance_regime_4_96_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2734_nasdaq_4h_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2924_nasdaq_1h_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2604_xauusd_1h_gp_sub_min2_ema8_wick_4_neg_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2964_nasdaq_15m_gp_mul_ema20_vsurge_20_sub_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2539_nasdaq_4h_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2904_nasdaq_1h_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2949_nasdaq_4h_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2542_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2574_nasdaq_4h_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2660_ethusdt_1h_gp_min2_neg_gt05_ret_4_neg_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2397_xauusd_30m_gp_add_mul_gt10_volr_8_32_s_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2879_ethusdt_15m_gp_ema8_min2_eff_8_sub_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2769_nasdaq_4h_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2922_nasdaq_1h_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2616_xauusd_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2766_nasdaq_5m_gp_ema20_min2_eff_8_ret_16_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2681_ethusdt_30m_gp_min2_gt05_ret_4_gt05_vsu_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2832_ethusdt_15m_gp_add_mul_min2_eff_32_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2773_nasdaq_1h_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2774_nasdaq_4h_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2923_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2737_nasdaq_4h_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2549_nasdaq_30m_gp_min2_ema20_vsurge_20_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2743_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2611_xauusd_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2783_nasdaq_1h_comp_hurst_vari_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2945_nasdaq_4h_hurst_variance_regime_6_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2585_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2468_ethusdt_30m_gp_mul_mul_gt05_vsurge_20_v_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2570_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2404_xauusd_15m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2519_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2522_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2607_xauusd_30m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2612_xauusd_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2709_nasdaq_1h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2744_nasdaq_1h_kalman_efficiency_trend_12_8_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2775_nasdaq_1h_kalman_efficiency_trend_12_8_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2634_xauusd_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2587_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2596_xauusd_30m_gp_zs24_min2_eff_8_mul_ret_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2739_nasdaq_15m_gp_min2_gt10_fundz_9_mul_wi_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2526_nasdaq_1h_gp_mul_add_ret_4_tanh_ret_4_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2527_nasdaq_4h_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2529_nasdaq_1h_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2487_ethusdt_5m_gp_sub_ret_32_ema20_vsurge_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2586_nasdaq_5m_gp_min2_diff4_sub_ret_8_eff_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2937_nasdaq_30m_gp_sub_ret_8_mul_eff_32_gt0_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2903_nasdaq_30m_gp_add_mul_min2_eff_32_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2405_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2735_nasdaq_5m_gp_min2_min2_fundz_9_wick_1_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2938_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2720_nasdaq_5m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2759_nasdaq_30m_gp_min2_mul_neg_vsurge_36_v_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2875_ethusdt_5m_gp_mul_ema20_ret_32_mul_gt0_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2975_nasdaq_5m_gp_mul_max2_fundz_9_volr_6_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2733_nasdaq_4h_gp_sub_min2_neg_vsurge_36_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2940_nasdaq_1h_comp_hurst_vari_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2862_ethusdt_15m_gp_sub_min2_ret_8_wick_4_gt_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2723_nasdaq_1h_gp_min2_diff4_sub_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2544_nasdaq_1d_gp_diff4_add_ema8_wick_4_vs_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2909_nasdaq_5m_gp_add_mul_eff_16_min2_volr_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2968_nasdaq_1h_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2711_nasdaq_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2619_xauusd_5m_gp_sub_min2_neg_vsurge_36_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2638_xauusd_15m_gp_min2_diff4_sub_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2536_nasdaq_5m_gp_sub_add_tanh_ret_32_wick_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2569_nasdaq_5m_gp_add_fundz_42_mul_eff_16_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2415_xauusd_15m_gp_max2_min2_neg_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2441_ethusdt_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2520_nasdaq_5m_gp_max2_ema20_ret_4_max2_gt_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2784_nasdaq_15m_gp_sub_fundz_21_mul_gt05_vs_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2635_xauusd_5m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2797_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2865_ethusdt_5m_gp_max2_eff_8_neg_sub_fundz_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2753_nasdaq_15m_gp_min2_ema8_zs24_ret_4_min_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2582_nasdaq_1h_gp_diff4_sub_vsurge_36_eff_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2608_xauusd_5m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2524_nasdaq_15m_gp_min2_add_min2_ret_8_vsur_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2453_ethusdt_15m_gp_min2_diff4_sub_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2701_ethusdt_15m_gp_min2_min2_gt05_volr_8_32_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2606_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2401_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2947_nasdaq_15m_gp_min2_eff_8_sub_ret_8_wic_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2504_ethusdt_15m_gp_mul_fundz_21_max2_ret_8_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2716_nasdaq_15m_gp_min2_min2_neg_wick_4_vsu_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2703_ethusdt_5m_gp_sub_min2_neg_vsurge_36_v_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2471_ethusdt_15m_gp_min2_gt05_vsurge_20_neg_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2418_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2960_nasdaq_5m_gp_sub_ret_16_mul_gt05_volr_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2408_xauusd_5m_gp_min2_eff_8_mul_ret_8_vsu_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2770_nasdaq_15m_gp_min2_eff_32_mul_ltm05_vs_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2426_xauusd_5m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2613_xauusd_5m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2540_nasdaq_15m_gp_mul_add_wick_1_zs24_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2560_nasdaq_15m_gp_mul_add_ret_8_tanh_ret_8_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2553_nasdaq_5m_gp_mul_add_sub_ret_8_vsurge_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2931_nasdaq_15m_gp_add_diff4_min2_fundz_9_r_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2573_nasdaq_15m_gp_mul_ema20_ret_32_vsurge_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2912_nasdaq_15m_gp_diff4_mul_ltm05_ret_16_m_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2805_xauusd_5m_gp_tanh_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2849_ethusdt_5m_gp_max2_add_tanh_ret_8_wick_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2651_ethusdt_5m_gp_sub_min2_neg_vsurge_36_r_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2601_xauusd_5m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2751_nasdaq_5m_gp_add_diff4_min2_ret_4_wic_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2424_xauusd_5m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2795_xauusd_5m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2630_xauusd_5m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
