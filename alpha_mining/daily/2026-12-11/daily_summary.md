# Alpha_mining — Alpha Mining Daily Summary (2026-12-11)

- **Generated (UTC):** `2026-12-11T00:36:10Z`
- **Models Tested Today:** `199` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 39) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2588`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2588` trials = `1.02185`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-11 — 199 โมเดล)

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
| **#8** | `alpha_1537_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_ls` | NASDAQ | 4h | 2.46 | +10.8% | 25.0% | 93 | 0.00 | `2026-12-09` |
| **#9** | `alpha_2537_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | 2.44 | +6.4% | 4.3% | 35 | 0.00 | `2026-12-11` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_2530_nasdaq_1d_hurst_variance_regime_8_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2551_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2576_nasdaq_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2559_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_2584_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2511_nasdaq_1d_hurst_variance_regime_8_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2563_nasdaq_4h_asymmetric_semivariance_36_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2572_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2523_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_2583_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_so`: เหตุผล `TRADES_LT_30`
- `alpha_2461_ethusdt_5m_gp_sub_ema20_ret_4_max2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2516_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2545_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2568_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2580_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2445_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2442_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2460_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2496_ethusdt_1d_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2494_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2565_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_2502_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_s`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2577_nasdaq_1d_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2489_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2486_ethusdt_1d_asymmetric_semivariance_36_0_42_momentum_s`: เหตุผล `TRADES_LT_30`
- `alpha_2470_ethusdt_1d_comp_heiken_ma_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2476_ethusdt_1d_asymmetric_semivariance_36_0_32_momentum_s`: เหตุผล `TRADES_LT_30`
- `alpha_2458_ethusdt_1d_asymmetric_semivariance_36_0_22_momentum_s`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2521_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_2477_ethusdt_1h_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2463_ethusdt_4h_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2483_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2422_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2449_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2431_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2548_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_2434_ethusdt_1d_gp_min2_min2_neg_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2467_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2509_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_2543_nasdaq_4h_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2459_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2495_ethusdt_1h_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2452_ethusdt_1h_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2430_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_2469_ethusdt_4h_asymmetric_semivariance_60_0_22_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2508_ethusdt_1h_comp_asymmetric_donchian_b_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2541_nasdaq_1d_comp_heiken_ma_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_2409_xauusd_1d_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2512_nasdaq_4h_asymmetric_semivariance_36_0_22_momentum_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2532_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2464_ethusdt_1h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2394_xauusd_1d_asymmetric_semivariance_60_0_32_momentum_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_2440_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2462_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2478_ethusdt_1h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2429_ethusdt_4h_gp_min2_min2_neg_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2444_ethusdt_5m_gp_min2_min2_ltm05_vsurge_3_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2499_ethusdt_30m_gp_min2_diff4_sub_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2517_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2515_nasdaq_30m_gp_min2_ema8_zs24_ret_4_min_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2391_xauusd_4h_gp_min2_add_neg_vsurge_36_v_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2457_ethusdt_30m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2480_ethusdt_4h_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2392_xauusd_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2433_ethusdt_4h_asymmetric_semivariance_36_0_32_momentum_l`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2490_ethusdt_1h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2393_xauusd_4h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2406_xauusd_1h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2513_nasdaq_1h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2482_ethusdt_4h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2400_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2403_xauusd_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2427_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2555_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2575_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2510_nasdaq_4h_gp_min2_min2_ema8_volr_6_24_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2465_ethusdt_4h_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2491_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2535_nasdaq_1d_asymmetric_semivariance_60_0_42_momentum_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2413_xauusd_30m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2484_ethusdt_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2474_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2562_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2564_nasdaq_30m_gp_mul_add_tanh_ret_32_wick_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2505_ethusdt_4h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2497_ethusdt_4h_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2552_nasdaq_4h_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2446_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2481_ethusdt_1h_gp_add_mul_min2_eff_32_ret_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2425_xauusd_4h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2447_ethusdt_4h_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2578_nasdaq_4h_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2498_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2479_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2451_ethusdt_4h_asymmetric_semivariance_36_0_42_momentum_l`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2414_xauusd_1d_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2455_ethusdt_1d_hurst_variance_regime_8_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2538_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2438_ethusdt_4h_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2507_ethusdt_4h_liquidity_sweep_reversal_60_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2473_ethusdt_1d_hurst_variance_regime_8_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2492_ethusdt_1d_hurst_variance_regime_8_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2588_nasdaq_4h_vwap_volume_dislocation_32_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2488_ethusdt_4h_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2439_ethusdt_1d_hurst_variance_regime_8_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2506_ethusdt_1d_hurst_variance_regime_8_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2472_ethusdt_4h_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2456_ethusdt_4h_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2533_nasdaq_30m_gp_min2_diff4_add_fundz_9_r_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2528_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2411_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2493_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2503_ethusdt_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2556_nasdaq_1h_gp_ema8_sub_mul_ret_8_vsurg_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2436_ethusdt_1h_comp_asymmetric_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2525_nasdaq_4h_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2448_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_t_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2531_nasdaq_4h_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2437_ethusdt_30m_gp_min2_min2_neg_vsurge_12_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2407_xauusd_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2450_ethusdt_1h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2399_xauusd_1h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2579_nasdaq_30m_gp_sub_fundz_21_mul_gt05_vo_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2581_nasdaq_4h_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2412_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2501_ethusdt_1h_gp_mul_mul_gt05_vsurge_20_w_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2557_nasdaq_4h_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2546_nasdaq_4h_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2421_xauusd_15m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2558_nasdaq_1h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2416_xauusd_4h_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2561_nasdaq_1h_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2475_ethusdt_5m_gp_min2_volr_8_32_vsurge_36_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2423_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2567_nasdaq_4h_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2539_nasdaq_4h_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2542_nasdaq_1h_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2574_nasdaq_4h_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2397_xauusd_30m_gp_add_mul_gt10_volr_8_32_s_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2549_nasdaq_30m_gp_min2_ema20_vsurge_20_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2585_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2468_ethusdt_30m_gp_mul_mul_gt05_vsurge_20_v_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2570_nasdaq_1h_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2404_xauusd_15m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2519_nasdaq_1h_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2522_nasdaq_4h_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2587_nasdaq_1h_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2526_nasdaq_1h_gp_mul_add_ret_4_tanh_ret_4_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2527_nasdaq_4h_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2529_nasdaq_1h_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2487_ethusdt_5m_gp_sub_ret_32_ema20_vsurge_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2586_nasdaq_5m_gp_min2_diff4_sub_ret_8_eff_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2405_xauusd_30m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2544_nasdaq_1d_gp_diff4_add_ema8_wick_4_vs_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2536_nasdaq_5m_gp_sub_add_tanh_ret_32_wick_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2569_nasdaq_5m_gp_add_fundz_42_mul_eff_16_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2415_xauusd_15m_gp_max2_min2_neg_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2441_ethusdt_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2520_nasdaq_5m_gp_max2_ema20_ret_4_max2_gt_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2582_nasdaq_1h_gp_diff4_sub_vsurge_36_eff_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2524_nasdaq_15m_gp_min2_add_min2_ret_8_vsur_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2453_ethusdt_15m_gp_min2_diff4_sub_vsurge_36_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2401_xauusd_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2504_ethusdt_15m_gp_mul_fundz_21_max2_ret_8_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2471_ethusdt_15m_gp_min2_gt05_vsurge_20_neg_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2418_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2408_xauusd_5m_gp_min2_eff_8_mul_ret_8_vsu_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2426_xauusd_5m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2540_nasdaq_15m_gp_mul_add_wick_1_zs24_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2560_nasdaq_15m_gp_mul_add_ret_8_tanh_ret_8_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2553_nasdaq_5m_gp_mul_add_sub_ret_8_vsurge_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2573_nasdaq_15m_gp_mul_ema20_ret_32_vsurge_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2424_xauusd_5m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
