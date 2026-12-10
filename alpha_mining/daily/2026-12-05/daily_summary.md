# Alpha_mining — Alpha Mining Daily Summary (2026-12-05)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `195` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 35) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-05 — 195 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_845_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_ls` | XAUUSD | 1d | long_short | -52.6% | -11.7% | 59.8% | -0.61 | -0.46 | -0.86 | -36.0% | 70 | 45.7% | 0.57 | +101.8% |
| `alpha_846_xauusd_1d_comp_hurst_vari_vwap_volum_filter_ls` | XAUUSD | 1d | long_short | +12.3% | +2.0% | 9.5% | 0.40 | 0.57 | 0.26 | +3.1% | 23 | 47.8% | 1.85 | +101.8% |
| `alpha_847_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_lo` | XAUUSD | 1d | long_only | +0.7% | +0.1% | 17.0% | 0.05 | -0.28 | 0.56 | +8.6% | 63 | 57.1% | 1.05 | +101.8% |
| `alpha_848_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_only | +17.4% | +2.7% | 5.2% | 0.67 | 1.03 | 0.34 | +3.4% | 8 | 87.5% | 27.78 | +101.8% |
| `alpha_849_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo` | XAUUSD | 1d | long_only | +24.2% | +3.7% | 20.6% | 0.35 | 0.26 | 0.51 | +13.6% | 25 | 44.0% | 1.78 | +101.8% |
| `alpha_850_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_lo` | XAUUSD | 1d | long_only | +7.2% | +1.2% | 15.9% | 0.19 | -0.16 | 0.54 | +11.0% | 38 | 50.0% | 1.24 | +101.8% |
| `alpha_851_xauusd_1d_comp_hurst_vari_donchian_b_filter_lo` | XAUUSD | 1d | long_only | +27.4% | +4.1% | 15.0% | 0.65 | -0.10 | 1.75 | +30.9% | 28 | 50.0% | 2.05 | +101.8% |
| `alpha_852_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_ls` | XAUUSD | 1d | long_short | -32.1% | -6.3% | 33.1% | -0.64 | -0.69 | -0.57 | -12.0% | 126 | 46.8% | 0.64 | +101.8% |
| `alpha_853_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_short | +6.7% | +1.1% | 12.4% | 0.23 | 0.56 | -0.23 | -3.3% | 18 | 50.0% | 1.52 | +101.8% |
| `alpha_854_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls` | XAUUSD | 1d | long_short | +8.7% | +1.4% | 28.3% | 0.17 | -0.11 | 0.56 | +18.1% | 42 | 38.1% | 1.22 | +101.8% |
| `alpha_855_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_ls` | XAUUSD | 1d | long_short | -20.1% | -3.7% | 37.8% | -0.23 | -0.43 | -0.03 | -3.9% | 95 | 47.4% | 0.81 | +101.8% |
| `alpha_856_xauusd_1d_comp_hurst_vari_donchian_b_filter_ls` | XAUUSD | 1d | long_short | +18.1% | +2.8% | 20.4% | 0.41 | -0.05 | 1.13 | +20.7% | 52 | 42.3% | 1.42 | +101.8% |
| `alpha_857_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_lo` | XAUUSD | 1d | long_only | +7.8% | +1.3% | 11.3% | 0.27 | -0.09 | 1.07 | +10.4% | 42 | 61.9% | 1.32 | +101.8% |
| `alpha_858_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | -3.4% | -0.6% | 4.8% | -0.26 | -0.01 | -0.59 | -3.3% | 3 | 33.3% | 0.43 | +101.8% |
| `alpha_859_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo` | XAUUSD | 1d | long_only | +28.7% | +4.3% | 15.7% | 0.42 | 0.51 | 0.34 | +7.8% | 19 | 47.4% | 2.25 | +101.8% |
| `alpha_860_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_lo` | XAUUSD | 1d | long_only | +10.4% | +1.7% | 19.4% | 0.23 | 0.19 | 0.31 | +6.2% | 34 | 61.8% | 1.29 | +101.8% |
| `alpha_861_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_lo` | XAUUSD | 1d | long_only | +2.0% | +0.3% | 11.7% | 0.08 | 0.15 | -0.01 | -1.0% | 67 | 61.2% | 1.08 | +101.8% |
| `alpha_862_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_ls` | XAUUSD | 1d | long_short | -18.7% | -3.4% | 19.7% | -0.41 | -0.46 | -0.31 | -5.2% | 82 | 46.3% | 0.71 | +101.8% |
| `alpha_863_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | -0.9% | -0.2% | 4.4% | -0.04 | 0.10 | -0.30 | -1.8% | 8 | 37.5% | 0.89 | +101.8% |
| `alpha_864_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls` | XAUUSD | 1d | long_short | +17.4% | +2.7% | 20.1% | 0.26 | -0.02 | 0.64 | +21.4% | 33 | 33.3% | 1.46 | +101.8% |
| `alpha_865_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_ls` | XAUUSD | 1d | long_short | -34.3% | -6.8% | 45.7% | -0.39 | -0.25 | -0.59 | -24.4% | 78 | 50.0% | 0.70 | +101.8% |
| `alpha_866_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_ls` | XAUUSD | 1d | long_short | -15.0% | -2.7% | 28.8% | -0.16 | -0.31 | 0.01 | -2.4% | 149 | 55.0% | 0.90 | +101.8% |
| `alpha_867_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_lo` | XAUUSD | 1d | long_only | +11.7% | +1.9% | 5.0% | 0.57 | 0.43 | 0.85 | +5.5% | 25 | 56.0% | 2.20 | +101.8% |
| `alpha_868_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | +3.2% | +0.5% | 5.5% | 0.18 | 0.32 | 0.11 | +0.7% | 3 | 66.7% | 6.19 | +101.8% |
| `alpha_869_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo` | XAUUSD | 1d | long_only | +5.9% | +1.0% | 19.1% | 0.14 | 0.15 | 0.15 | +2.0% | 17 | 47.1% | 1.30 | +101.8% |
| `alpha_870_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_lo` | XAUUSD | 1d | long_only | +3.2% | +0.5% | 27.1% | 0.10 | 0.41 | -0.17 | -7.3% | 31 | 51.6% | 1.13 | +101.8% |
| `alpha_871_xauusd_1d_comp_hurst_vari_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +8.7% | +1.4% | 6.6% | 0.32 | 0.32 | 0.36 | +4.0% | 31 | 45.2% | 1.53 | +101.8% |
| `alpha_872_xauusd_4h_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 4h | long_only | +9.9% | +1.9% | 17.7% | 0.26 | -0.47 | 1.14 | +22.6% | 180 | 32.8% | 1.19 | +107.9% |
| `alpha_873_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_ls` | XAUUSD | 1d | long_short | +1.1% | +0.2% | 10.1% | 0.06 | 0.40 | -0.59 | -5.8% | 49 | 55.1% | 1.07 | +101.8% |
| `alpha_874_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | +1.4% | +0.2% | 9.6% | 0.08 | 0.18 | -0.05 | -0.7% | 8 | 50.0% | 1.28 | +101.8% |
| `alpha_875_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls` | XAUUSD | 1d | long_short | -11.9% | -2.1% | 26.6% | -0.09 | -0.43 | 0.27 | +6.1% | 29 | 31.0% | 0.85 | +101.8% |
| `alpha_876_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_ls` | XAUUSD | 1d | long_short | -46.5% | -9.9% | 55.9% | -0.53 | -0.38 | -0.77 | -32.6% | 67 | 40.3% | 0.59 | +101.8% |
| `alpha_877_xauusd_1d_comp_hurst_vari_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | +3.2% | +0.5% | 11.0% | 0.12 | 0.48 | -0.20 | -4.1% | 50 | 38.0% | 1.13 | +101.8% |
| `alpha_878_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 4h | long_short | -33.6% | -7.9% | 55.7% | -0.58 | -1.54 | 0.73 | +18.0% | 1,715 | 33.9% | 0.90 | +107.9% |
| `alpha_879_xauusd_1d_hurst_variance_regime_4_36_0_12_1_6_lo` | XAUUSD | 1d | long_only | +11.2% | +1.8% | 18.6% | 0.24 | -0.27 | 0.91 | +21.8% | 113 | 44.2% | 1.19 | +101.8% |
| `alpha_880_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 30m | long_short | -100.0% | -95.4% | 100.0% | -6.59 | -6.90 | -5.85 | -89.7% | 9,471 | 25.2% | 0.68 | -21.1% |
| `alpha_881_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 30m | long_short | -99.6% | -84.7% | 99.7% | -4.49 | -4.99 | -3.23 | -67.8% | 5,690 | 24.9% | 0.71 | -21.1% |
| `alpha_882_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 30m | long_short | -98.6% | -75.7% | 98.8% | -2.66 | -2.62 | -2.79 | -70.9% | 1,891 | 63.7% | 0.69 | -21.1% |
| `alpha_883_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 30m | long_short | -98.4% | -74.5% | 98.6% | -2.57 | -2.64 | -2.39 | -67.2% | 1,560 | 63.3% | 0.67 | -21.1% |
| `alpha_884_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 30m | long_short | -92.8% | -58.2% | 93.7% | -2.16 | -1.61 | -3.67 | -68.5% | 2,740 | 32.6% | 0.77 | -21.1% |
| `alpha_885_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 30m | long_short | -39.2% | -15.3% | 50.3% | -0.45 | 0.03 | -1.73 | -34.9% | 998 | 36.7% | 0.91 | -21.1% |
| `alpha_886_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 30m | long_short | -79.5% | -40.9% | 80.6% | -1.14 | -1.28 | -0.78 | -26.4% | 1,680 | 24.9% | 0.83 | -21.1% |
| `alpha_887_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 30m | long_short | -75.5% | -37.3% | 76.5% | -1.14 | -1.10 | -1.24 | -35.2% | 1,445 | 26.2% | 0.83 | -21.1% |
| `alpha_888_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 30m | long_only | -99.0% | -78.3% | 99.1% | -4.80 | -5.24 | -3.83 | -68.2% | 4,801 | 25.3% | 0.67 | -21.1% |
| `alpha_889_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 30m | long_only | -93.9% | -60.5% | 94.2% | -3.24 | -3.43 | -2.77 | -48.1% | 2,862 | 24.6% | 0.69 | -21.1% |
| `alpha_890_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 30m | long_only | -90.5% | -54.2% | 91.2% | -2.15 | -2.10 | -2.32 | -49.2% | 938 | 61.9% | 0.67 | -21.1% |
| `alpha_891_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 30m | long_only | -88.9% | -51.9% | 89.7% | -1.99 | -1.86 | -2.32 | -52.0% | 773 | 62.2% | 0.66 | -21.1% |
| `alpha_892_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 30m | long_only | -75.7% | -37.5% | 79.3% | -1.71 | -1.43 | -2.46 | -42.4% | 1,390 | 32.5% | 0.73 | -21.1% |
| `alpha_893_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -52.9% | -11.8% | 58.7% | -0.38 | 0.01 | -1.23 | -46.9% | 29 | 48.3% | 0.52 | +168.2% |
| `alpha_894_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +287.7% | +25.4% | 61.2% | 0.68 | 0.56 | 1.07 | +102.3% | 29 | 62.1% | 2.54 | +168.2% |
| `alpha_895_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_ls` | ETHUSDT | 1d | long_short | -90.3% | -32.2% | 98.6% | 0.40 | 0.53 | -0.64 | -73.5% | 46 | 41.3% | 0.52 | +168.2% |
| `alpha_896_ethusdt_1d_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +161.9% | +17.4% | 44.8% | 0.59 | 0.54 | 0.71 | +47.0% | 61 | 54.1% | 1.61 | +168.2% |
| `alpha_897_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 30m | long_only | -17.2% | -6.1% | 25.7% | -0.24 | -0.06 | -0.65 | -12.4% | 478 | 37.0% | 0.92 | -21.1% |
| `alpha_898_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -59.3% | -13.9% | 65.5% | -0.30 | -0.06 | -0.97 | -43.6% | 83 | 39.8% | 0.78 | +168.2% |
| `alpha_899_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -35.9% | -7.1% | 49.5% | -0.33 | 0.19 | -1.15 | -40.5% | 15 | 53.3% | 0.58 | +168.2% |
| `alpha_900_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +377.8% | +29.8% | 41.5% | 0.81 | 0.91 | 0.49 | +20.7% | 16 | 75.0% | 6.78 | +168.2% |
| `alpha_901_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 1d | long_only | -52.1% | -11.6% | 59.5% | -0.15 | 0.17 | -0.75 | -51.7% | 22 | 36.4% | 0.71 | +168.2% |
| `alpha_902_ethusdt_1d_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +27.4% | +4.1% | 47.2% | 0.28 | 0.52 | -0.23 | -17.3% | 32 | 50.0% | 1.37 | +168.2% |
| `alpha_903_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 30m | long_only | -47.7% | -19.4% | 52.2% | -0.62 | -0.90 | 0.09 | -0.7% | 872 | 24.2% | 0.87 | -21.1% |
| `alpha_904_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -94.7% | -38.8% | 95.1% | -0.67 | -0.36 | -1.37 | -78.9% | 198 | 42.4% | 0.69 | +168.2% |
| `alpha_905_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -56.7% | -13.0% | 63.2% | -0.32 | 0.08 | -1.22 | -53.1% | 28 | 39.3% | 0.59 | +168.2% |
| `alpha_906_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +246.4% | +23.0% | 81.0% | 0.65 | 0.40 | 1.42 | +190.4% | 41 | 48.8% | 1.96 | +168.2% |
| `alpha_907_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_ls` | ETHUSDT | 1d | long_short | -86.6% | -28.5% | 87.7% | -0.65 | -0.39 | -1.22 | -65.3% | 67 | 43.3% | 0.49 | +168.2% |
| `alpha_908_ethusdt_1d_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +159.2% | +17.2% | 65.4% | 0.56 | 0.69 | 0.25 | +0.4% | 46 | 47.8% | 1.71 | +168.2% |
| `alpha_909_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 30m | long_only | -50.3% | -20.8% | 54.6% | -0.79 | -0.94 | -0.46 | -12.5% | 750 | 26.4% | 0.83 | -21.1% |
| `alpha_910_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -73.7% | -20.0% | 81.6% | -0.33 | 0.08 | -1.29 | -66.8% | 97 | 45.4% | 0.78 | +168.2% |
| `alpha_911_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -15.1% | -2.7% | 52.8% | -0.02 | 0.65 | -1.05 | -44.4% | 15 | 46.7% | 0.94 | +168.2% |
| `alpha_912_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +469.4% | +33.7% | 56.1% | 0.83 | 0.92 | 0.55 | +27.4% | 20 | 50.0% | 4.57 | +168.2% |
| `alpha_913_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_lo` | ETHUSDT | 1d | long_only | -72.5% | -19.4% | 77.4% | -0.59 | -0.25 | -1.18 | -58.8% | 26 | 30.8% | 0.30 | +168.2% |
| `alpha_914_ethusdt_1d_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +118.8% | +14.0% | 51.6% | 0.52 | 0.78 | -0.32 | -25.3% | 25 | 56.0% | 2.11 | +168.2% |
| `alpha_915_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -95.7% | -40.9% | 96.0% | -0.87 | -0.44 | -1.83 | -83.5% | 163 | 40.5% | 0.57 | +168.2% |
| `alpha_916_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -21.1% | -3.9% | 34.4% | -0.15 | 0.12 | -0.47 | -23.5% | 16 | 43.8% | 0.67 | +168.2% |
| `alpha_917_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +375.6% | +29.7% | 72.7% | 0.73 | 0.49 | 1.49 | +201.2% | 35 | 48.6% | 2.39 | +168.2% |
| `alpha_918_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_ls` | ETHUSDT | 1d | long_short | -80.2% | -23.7% | 84.2% | -0.08 | 0.11 | -0.81 | -57.7% | 57 | 42.1% | 0.62 | +168.2% |
| `alpha_919_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | +92.9% | +11.6% | 61.1% | 0.48 | 0.23 | 1.20 | +99.9% | 146 | 66.4% | 1.37 | +168.2% |
| `alpha_920_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -82.6% | -25.3% | 87.5% | -0.56 | -0.08 | -1.76 | -72.8% | 83 | 42.2% | 0.61 | +168.2% |
| `alpha_921_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -7.4% | -1.3% | 27.6% | -0.02 | 0.32 | -0.32 | -16.2% | 10 | 50.0% | 0.90 | +168.2% |
| `alpha_922_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +391.7% | +30.4% | 59.9% | 0.78 | 0.85 | 0.60 | +31.0% | 18 | 50.0% | 4.32 | +168.2% |
| `alpha_923_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_lo` | ETHUSDT | 1d | long_only | -64.1% | -15.7% | 70.3% | -0.37 | -0.08 | -0.89 | -52.7% | 23 | 39.1% | 0.47 | +168.2% |
| `alpha_924_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | +32.8% | +4.8% | 56.9% | 0.31 | 0.11 | 0.94 | +42.3% | 76 | 60.5% | 1.32 | +168.2% |
| `alpha_925_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -93.3% | -36.3% | 95.1% | -1.01 | -0.63 | -1.86 | -76.7% | 117 | 32.5% | 0.50 | +168.2% |
| `alpha_926_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -16.6% | -3.0% | 49.0% | -0.05 | 0.41 | -0.70 | -33.1% | 16 | 37.5% | 0.84 | +168.2% |
| `alpha_927_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +179.9% | +18.7% | 78.5% | 0.59 | 0.29 | 1.49 | +202.2% | 31 | 51.6% | 2.07 | +168.2% |
| `alpha_928_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_ls` | ETHUSDT | 1d | long_short | -79.4% | -23.2% | 97.9% | 0.42 | 0.56 | -0.82 | -64.1% | 46 | 41.3% | 0.63 | +168.2% |
| `alpha_929_ethusdt_1d_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +552.5% | +36.7% | 34.9% | 0.96 | 0.74 | 1.48 | +160.9% | 54 | 57.4% | 2.47 | +168.2% |
| `alpha_930_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -80.2% | -23.7% | 85.7% | -0.72 | -0.26 | -1.95 | -65.0% | 61 | 31.1% | 0.53 | +168.2% |
| `alpha_931_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | +1.8% | +0.3% | 42.1% | 0.10 | 0.75 | -0.58 | -26.5% | 10 | 40.0% | 1.21 | +168.2% |
| `alpha_932_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +341.9% | +28.1% | 64.5% | 0.75 | 0.75 | 0.81 | +48.7% | 16 | 50.0% | 4.47 | +168.2% |
| `alpha_933_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_lo` | ETHUSDT | 1d | long_only | -55.4% | -12.6% | 62.3% | -0.18 | 0.12 | -0.77 | -52.3% | 21 | 33.3% | 0.66 | +168.2% |
| `alpha_934_ethusdt_1d_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +243.8% | +22.9% | 24.4% | 0.89 | 0.85 | 0.98 | +49.5% | 27 | 59.3% | 3.10 | +168.2% |
| `alpha_935_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -95.4% | -40.2% | 96.6% | -0.88 | -0.73 | -1.21 | -70.1% | 189 | 38.6% | 0.64 | +168.2% |
| `alpha_936_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -87.1% | -28.9% | 88.6% | -0.93 | -0.44 | -1.82 | -74.0% | 46 | 41.3% | 0.33 | +168.2% |
| `alpha_937_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +114.7% | +13.6% | 66.7% | 0.51 | 0.16 | 1.45 | +190.7% | 30 | 50.0% | 1.88 | +168.2% |
| `alpha_938_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_ls` | ETHUSDT | 1d | long_short | -78.3% | -22.5% | 82.2% | -0.36 | -0.02 | -1.26 | -65.6% | 57 | 43.9% | 0.58 | +168.2% |
| `alpha_939_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -24.3% | -4.5% | 32.1% | -0.10 | 0.11 | -1.45 | -23.0% | 19 | 31.6% | 0.67 | +168.2% |
| `alpha_940_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -73.9% | -20.1% | 80.3% | -0.45 | -0.25 | -0.92 | -50.3% | 98 | 39.8% | 0.73 | +168.2% |
| `alpha_941_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -62.7% | -15.2% | 68.4% | -0.61 | 0.15 | -1.57 | -64.3% | 23 | 47.8% | 0.37 | +168.2% |
| `alpha_942_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +227.7% | +21.9% | 48.9% | 0.68 | 0.59 | 1.02 | +65.8% | 16 | 62.5% | 4.53 | +168.2% |
| `alpha_943_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_lo` | ETHUSDT | 1d | long_only | -63.5% | -15.5% | 69.9% | -0.49 | 0.06 | -1.36 | -61.9% | 18 | 27.8% | 0.20 | +168.2% |
| `alpha_944_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | -3.1% | -0.5% | 30.4% | 0.00 | 0.16 | -0.75 | -7.8% | 8 | 37.5% | 1.02 | +168.2% |
| `alpha_945_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -92.7% | -35.4% | 94.2% | -0.98 | -1.01 | -0.92 | -52.3% | 136 | 36.8% | 0.57 | +168.2% |
| `alpha_946_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -84.3% | -26.6% | 85.9% | -0.64 | -0.19 | -1.47 | -73.5% | 40 | 40.0% | 0.42 | +168.2% |
| `alpha_947_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +69.7% | +9.2% | 44.1% | 0.43 | 0.42 | 0.45 | +19.9% | 25 | 52.0% | 1.87 | +168.2% |
| `alpha_948_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_ls` | ETHUSDT | 1d | long_short | -63.9% | -15.6% | 78.3% | 0.06 | 0.36 | -1.08 | -66.3% | 49 | 44.9% | 0.70 | +168.2% |
| `alpha_949_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +168.2% |
| `alpha_950_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -78.1% | -22.4% | 83.5% | -0.75 | -0.65 | -0.97 | -43.3% | 76 | 36.8% | 0.53 | +168.2% |
| `alpha_951_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -50.1% | -10.9% | 63.7% | -0.32 | 0.40 | -1.21 | -60.8% | 21 | 47.6% | 0.55 | +168.2% |
| `alpha_952_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +70.1% | +9.3% | 59.0% | 0.42 | 0.41 | 0.52 | +21.6% | 15 | 53.3% | 2.45 | +168.2% |
| `alpha_953_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_lo` | ETHUSDT | 1d | long_only | -51.1% | -11.2% | 62.2% | -0.26 | 0.23 | -1.08 | -56.4% | 17 | 35.3% | 0.41 | +168.2% |
| `alpha_954_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +168.2% |
| `alpha_955_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -88.1% | -29.9% | 90.8% | -1.07 | -1.06 | -1.09 | -52.5% | 94 | 34.0% | 0.45 | +168.2% |
| `alpha_956_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -64.4% | -15.8% | 66.9% | -0.57 | -0.25 | -1.25 | -48.5% | 26 | 42.3% | 0.34 | +168.2% |
| `alpha_957_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -20.8% | -3.8% | 59.6% | 0.14 | 0.13 | 0.16 | -6.4% | 22 | 36.4% | 1.18 | +168.2% |
| `alpha_958_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_ls` | ETHUSDT | 1d | long_short | -80.0% | -23.5% | 98.1% | 0.42 | 0.58 | -0.84 | -78.6% | 36 | 36.1% | 0.53 | +168.2% |
| `alpha_959_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +149.4% | +16.5% | 63.9% | 0.56 | 0.41 | 0.95 | +77.7% | 76 | 48.7% | 1.51 | +168.2% |
| `alpha_960_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_ls` | NASDAQ | 1d | long_short | +1.7% | +2.6% | 7.3% | 0.25 | -0.25 | 1.05 | +3.6% | 9 | 55.6% | 1.22 | +14.5% |
| `alpha_961_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | +4.9% | +7.5% | 8.0% | 0.59 | 0.96 | 0.30 | +0.8% | 6 | 66.7% | 1.75 | +14.5% |
| `alpha_962_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls` | NASDAQ | 1d | long_short | -7.0% | -10.3% | 19.3% | -0.50 | -1.01 | -0.04 | -0.9% | 4 | 50.0% | 0.49 | +14.5% |
| `alpha_963_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_ls` | NASDAQ | 1d | long_short | +1.0% | +1.5% | 6.7% | 0.19 | 1.06 | -0.46 | -2.0% | 3 | 33.3% | 1.51 | +14.5% |
| `alpha_964_nasdaq_1d_comp_rsi_regime_liquidity_dip_in_ls` | NASDAQ | 1d | long_short | -0.9% | -1.3% | 3.8% | -0.23 | -0.33 | 0.09 | +0.1% | 4 | 25.0% | 0.78 | +14.5% |
| `alpha_965_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 1h | long_only | -7.0% | -10.4% | 12.8% | -1.15 | 0.45 | -6.57 | -8.7% | 119 | 22.7% | 0.75 | +14.2% |
| `alpha_966_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +1.2% | +1.8% | 7.6% | 0.21 | -0.34 | 1.09 | +2.9% | 6 | 50.0% | 1.25 | +14.5% |
| `alpha_967_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +9.6% | +14.8% | 7.4% | 1.04 | 0.96 | 1.30 | +5.3% | 3 | 66.7% | 7.09 | +14.5% |
| `alpha_968_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo` | NASDAQ | 1d | long_only | -5.2% | -7.7% | 11.7% | -0.77 | 0.41 | -3.88 | -6.8% | 2 | 50.0% | 0.25 | +14.5% |
| `alpha_969_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_lo` | NASDAQ | 1d | long_only | +3.5% | +5.3% | 6.6% | 0.48 | 1.69 | -0.57 | -2.5% | 2 | 50.0% | 2.43 | +14.5% |
| `alpha_970_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_lo` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_971_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 1h | long_only | -3.1% | -4.6% | 9.3% | -0.51 | 0.68 | -5.18 | -5.7% | 108 | 23.1% | 0.88 | +14.2% |
| `alpha_972_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_ls` | NASDAQ | 1d | long_short | +2.4% | +3.7% | 7.6% | 0.37 | -0.15 | 1.21 | +3.4% | 9 | 66.7% | 1.49 | +14.5% |
| `alpha_973_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | +7.2% | +11.1% | 9.4% | 0.80 | 0.96 | 0.79 | +3.0% | 4 | 50.0% | 2.97 | +14.5% |
| `alpha_974_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls` | NASDAQ | 1d | long_short | -1.8% | -2.7% | 11.7% | -0.08 | 0.41 | -0.53 | -3.4% | 3 | 66.7% | 0.78 | +14.5% |
| `alpha_975_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_ls` | NASDAQ | 1d | long_short | +3.2% | +4.9% | 6.6% | 0.44 | 1.69 | -0.60 | -2.8% | 3 | 33.3% | 2.23 | +14.5% |
| `alpha_976_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_ls` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_977_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1h | long_short | -71.4% | -84.9% | 71.7% | -10.10 | -11.09 | -8.06 | -27.3% | 1,067 | 21.7% | 0.42 | +14.2% |
| `alpha_978_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_lo` | NASDAQ | 1d | long_only | -2.4% | -3.6% | 5.9% | -0.37 | -0.01 | -1.02 | -2.2% | 3 | 33.3% | 0.34 | +14.5% |
| `alpha_979_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +1.6% | +2.4% | 2.2% | 0.51 | 0.61 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +14.5% |
| `alpha_980_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_lo` | NASDAQ | 1d | long_only | +1.7% | +2.6% | 6.1% | 0.34 | 0.41 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +14.5% |
| `alpha_981_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_lo` | NASDAQ | 1d | long_only | -3.3% | -4.9% | 10.8% | -0.26 | 1.99 | -2.13 | -10.1% | 2 | 50.0% | 0.75 | +14.5% |
| `alpha_982_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_lo` | NASDAQ | 1d | long_only | -2.8% | -4.2% | 9.7% | -0.39 | -0.32 | -1.10 | -0.8% | 4 | 50.0% | 0.64 | +14.5% |
| `alpha_983_nasdaq_1h_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 1h | long_short | -51.8% | -66.7% | 52.8% | -6.99 | -7.81 | -5.19 | -15.4% | 673 | 23.6% | 0.50 | +14.2% |
| `alpha_984_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_ls` | NASDAQ | 1d | long_short | -1.4% | -2.2% | 5.9% | -0.18 | 0.18 | -0.89 | -2.0% | 5 | 60.0% | 0.61 | +14.5% |
| `alpha_985_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +1.6% | +2.4% | 2.2% | 0.51 | 0.61 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +14.5% |
| `alpha_986_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls` | NASDAQ | 1d | long_short | -2.5% | -3.8% | 12.2% | -0.18 | 0.41 | -0.82 | -4.2% | 2 | 50.0% | 0.41 | +14.5% |
| `alpha_987_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_ls` | NASDAQ | 1d | long_short | +0.3% | +0.5% | 11.0% | 0.11 | 1.99 | -1.24 | -6.8% | 3 | 66.7% | 1.12 | +14.5% |
| `alpha_988_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_ls` | NASDAQ | 1d | long_short | -8.2% | -12.1% | 16.5% | -0.59 | -1.24 | 0.38 | +1.3% | 13 | 38.5% | 0.55 | +14.5% |
| `alpha_989_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | long_short | -17.3% | -25.0% | 23.5% | -1.52 | -1.45 | -1.68 | -6.3% | 257 | 60.3% | 0.76 | +14.2% |
| `alpha_990_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_lo` | NASDAQ | 1d | long_only | -2.1% | -3.2% | 7.7% | -0.21 | 0.22 | -0.80 | -2.9% | 6 | 66.7% | 0.69 | +14.5% |
| `alpha_991_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +5.9% | +9.1% | 2.2% | 1.40 | 1.68 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +14.5% |
| `alpha_992_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_lo` | NASDAQ | 1d | long_only | -5.2% | -7.8% | 9.4% | -0.79 | 0.11 | -2.74 | -5.5% | 2 | 50.0% | 0.05 | +14.5% |
| `alpha_993_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_lo` | NASDAQ | 1d | long_only | +1.0% | +1.5% | 6.7% | 0.19 | 1.06 | -0.47 | -2.0% | 2 | 50.0% | 1.51 | +14.5% |
| `alpha_994_nasdaq_1d_comp_rsi_regime_donchian_b_filter_lo` | NASDAQ | 1d | long_only | +1.6% | +2.5% | 9.8% | 0.29 | 0.38 | 0.00 | -0.0% | 3 | 33.3% | 1.57 | +14.5% |
| `alpha_995_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | long_short | -15.5% | -22.5% | 19.1% | -1.44 | -1.20 | -1.97 | -6.8% | 220 | 62.7% | 0.75 | +14.2% |
| `alpha_996_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_ls` | NASDAQ | 1d | long_short | -9.4% | -13.8% | 13.0% | -0.99 | -0.75 | -1.40 | -5.3% | 9 | 44.4% | 0.31 | +14.5% |
| `alpha_997_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +5.9% | +9.1% | 2.2% | 1.40 | 1.68 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +14.5% |
| `alpha_998_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls` | NASDAQ | 1d | long_short | -7.2% | -10.6% | 17.4% | -0.53 | -1.05 | -0.07 | -1.1% | 4 | 50.0% | 0.41 | +14.5% |
| `alpha_999_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_ls` | NASDAQ | 1d | long_short | +0.3% | +0.4% | 7.3% | 0.10 | 1.06 | -0.64 | -2.7% | 3 | 33.3% | 1.13 | +14.5% |
| `alpha_1000_nasdaq_1d_comp_rsi_regime_donchian_b_filter_ls` | NASDAQ | 1d | long_short | +6.0% | +9.2% | 12.1% | 0.57 | 0.13 | 1.16 | +5.6% | 5 | 40.0% | 2.40 | +14.5% |
| `alpha_1001_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 1h | long_short | -26.7% | -37.4% | 29.1% | -4.34 | -4.65 | -3.64 | -7.8% | 331 | 26.3% | 0.55 | +14.2% |
| `alpha_1002_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_lo` | NASDAQ | 1d | long_only | +1.7% | +2.5% | 4.9% | 0.34 | 1.49 | -1.21 | -2.9% | 7 | 57.1% | 1.31 | +14.5% |
| `alpha_1003_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_1004_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_lo` | NASDAQ | 1d | long_only | -4.9% | -7.3% | 9.1% | -0.74 | 0.11 | -2.68 | -5.1% | 2 | 50.0% | 0.05 | +14.5% |
| `alpha_1005_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_lo` | NASDAQ | 1d | long_only | +2.8% | +4.2% | 6.7% | 0.40 | 1.69 | -0.75 | -3.2% | 2 | 50.0% | 1.93 | +14.5% |
| `alpha_1006_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_lo` | NASDAQ | 1d | long_only | -6.1% | -9.0% | 11.0% | -0.92 | -0.58 | -2.47 | -3.0% | 14 | 57.1% | 0.60 | +14.5% |
| `alpha_1007_nasdaq_1h_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 1h | long_short | -10.4% | -15.3% | 10.9% | -2.10 | -2.44 | -1.19 | -1.7% | 128 | 29.7% | 0.61 | +14.2% |
| `alpha_1008_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_ls` | NASDAQ | 1d | long_short | +1.7% | +2.5% | 6.1% | 0.30 | 1.50 | -1.37 | -3.7% | 9 | 55.6% | 1.27 | +14.5% |
| `alpha_1009_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_1010_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls` | NASDAQ | 1d | long_short | -1.5% | -2.2% | 9.1% | -0.05 | 0.11 | -0.19 | -1.7% | 3 | 66.7% | 0.75 | +14.5% |
| `alpha_1011_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_ls` | NASDAQ | 1d | long_short | +2.5% | +3.9% | 6.9% | 0.36 | 1.69 | -0.77 | -3.4% | 3 | 33.3% | 1.80 | +14.5% |
| `alpha_1012_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_ls` | NASDAQ | 1d | long_short | -9.9% | -14.6% | 16.6% | -0.87 | -1.02 | -0.59 | -2.5% | 29 | 51.7% | 0.71 | +14.5% |
| `alpha_1013_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 1h | long_short | -12.2% | -17.8% | 17.3% | -1.31 | -0.65 | -2.77 | -8.0% | 195 | 24.6% | 0.76 | +14.2% |
| `alpha_1014_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.6% | +0.9% | 4.2% | 0.16 | 1.64 | -1.68 | -3.2% | 3 | 66.7% | 1.21 | +14.5% |
| `alpha_1015_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_1016_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_lo` | NASDAQ | 1d | long_only | -6.7% | -9.9% | 10.8% | -1.07 | 0.11 | -3.97 | -6.9% | 2 | 50.0% | 0.04 | +14.5% |
| `alpha_1017_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_lo` | NASDAQ | 1d | long_only | -3.9% | -5.8% | 10.8% | -0.33 | 1.99 | -2.27 | -10.7% | 2 | 50.0% | 0.71 | +14.5% |
| `alpha_1018_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_lo` | NASDAQ | 1d | long_only | +3.6% | +5.4% | 5.4% | 0.68 | 0.65 | 0.98 | +0.8% | 4 | 75.0% | 2.60 | +14.5% |
| `alpha_1019_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 1h | long_short | -4.7% | -7.0% | 10.4% | -0.52 | -0.07 | -1.74 | -4.0% | 176 | 25.0% | 0.89 | +14.2% |
| `alpha_1020_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_ls` | NASDAQ | 1d | long_short | +1.2% | +1.8% | 4.5% | 0.27 | 1.55 | -1.66 | -3.3% | 5 | 60.0% | 1.37 | +14.5% |
| `alpha_1021_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.5% |
| `alpha_1022_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls` | NASDAQ | 1d | long_short | -5.1% | -7.6% | 12.0% | -0.39 | 0.11 | -0.89 | -5.4% | 3 | 66.7% | 0.27 | +14.5% |
| `alpha_1023_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_ls` | NASDAQ | 1d | long_short | -0.4% | -0.5% | 11.6% | 0.04 | 1.99 | -1.37 | -7.4% | 3 | 66.7% | 1.06 | +14.5% |
| `alpha_1024_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_ls` | NASDAQ | 1d | long_short | -4.9% | -7.3% | 11.5% | -0.35 | -0.13 | -0.69 | -3.6% | 9 | 55.6% | 0.65 | +14.5% |
| `alpha_1025_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_lo` | NASDAQ | 1d | long_only | -1.7% | -2.5% | 11.7% | -0.09 | 0.09 | -0.27 | -1.9% | 9 | 33.3% | 0.70 | +14.5% |
| `alpha_1026_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +6.1% | +9.4% | 3.2% | 1.43 | 1.92 | -0.94 | -0.5% | 5 | 80.0% | 5.57 | +14.5% |
| `alpha_1027_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_lo` | NASDAQ | 1d | long_only | -6.0% | -8.9% | 12.6% | -0.86 | -0.43 | -1.84 | -3.9% | 2 | 0.0% | 0.00 | +14.5% |
| `alpha_1028_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_lo` | NASDAQ | 1d | long_only | -1.5% | -2.3% | 19.0% | 0.00 | 1.20 | -1.54 | -9.7% | 4 | 25.0% | 0.96 | +14.5% |
| `alpha_1029_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_lo` | NASDAQ | 1d | long_only | -1.2% | -1.8% | 2.9% | -0.32 | 0.52 | -1.74 | -2.3% | 3 | 33.3% | 0.73 | +14.5% |
| `alpha_1030_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_ls` | NASDAQ | 1d | long_short | -5.1% | -7.6% | 17.6% | -0.36 | -0.07 | -0.76 | -4.4% | 15 | 33.3% | 0.60 | +14.5% |
| `alpha_1031_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1d | long_short | -0.4% | -0.6% | 9.4% | 0.05 | 0.03 | 0.08 | -0.2% | 14 | 42.9% | 0.98 | +14.5% |
| `alpha_1032_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls` | NASDAQ | 1d | long_short | -5.2% | -7.7% | 16.5% | -0.33 | -0.87 | 0.26 | +0.7% | 4 | 25.0% | 0.49 | +14.5% |
| `alpha_1033_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_ls` | NASDAQ | 1d | long_short | -3.2% | -4.8% | 19.4% | -0.12 | -0.79 | 0.97 | +4.5% | 10 | 30.0% | 0.84 | +14.5% |
| `alpha_1034_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_ls` | NASDAQ | 1d | long_short | -1.4% | -2.0% | 2.9% | -0.36 | 0.44 | -1.74 | -2.3% | 4 | 25.0% | 0.70 | +14.5% |
| `alpha_1035_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_lo` | NASDAQ | 1d | long_only | +1.7% | +2.6% | 9.3% | 0.25 | 0.37 | 0.20 | +0.4% | 9 | 44.4% | 1.51 | +14.5% |
| `alpha_1036_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1d | long_only | +4.7% | +7.2% | 5.2% | 0.87 | 1.09 | -0.05 | -0.1% | 5 | 80.0% | 2.29 | +14.5% |
| `alpha_1037_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_lo` | NASDAQ | 1d | long_only | -5.7% | -8.4% | 12.3% | -0.82 | -0.43 | -1.75 | -3.6% | 2 | 0.0% | 0.00 | +14.5% |
| `alpha_1038_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 1d | long_only | -2.6% | -4.0% | 17.6% | -0.10 | 0.82 | -1.20 | -7.4% | 5 | 40.0% | 0.78 | +14.5% |
| `alpha_1039_nasdaq_1d_comp_heiken_ma_vwap_volum_dip_in_lo` | NASDAQ | 1d | long_only | -2.3% | -3.5% | 2.3% | -1.26 | 0.00 | -2.30 | -2.3% | 1 | 0.0% | 0.00 | +14.5% |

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

- `alpha_851_xauusd_1d_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_927_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_917_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_937_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_906_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_967_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_972_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_919_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1000_nasdaq_1d_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_966_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_894_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_960_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_942_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_934_ethusdt_1d_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1018_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1033_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_959_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_924_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_867_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_932_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_973_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_878_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_922_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_912_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_952_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_849_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_900_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_947_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_988_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_859_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_848_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_961_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_875_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_846_xauusd_1d_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1032_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_908_ethusdt_1d_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1035_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_957_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_869_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_868_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_903_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_964_nasdaq_1d_comp_rsi_regime_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1031_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_866_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_994_nasdaq_1d_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1003_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1009_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1015_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1021_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_949_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_954_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_970_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_976_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_979_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_985_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_991_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_997_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_980_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_861_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_855_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_962_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1036_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_874_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_998_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_870_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1010_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_877_xauusd_1d_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_902_ethusdt_1d_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_853_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1025_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_863_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_862_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_914_ethusdt_1d_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_921_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_963_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_909_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_916_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_993_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_974_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_969_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_852_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_931_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_858_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1012_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_873_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_865_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_975_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_999_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_895_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_897_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1024_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_926_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1005_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_944_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_901_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1030_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1011_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_876_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_933_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_886_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_990_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_918_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_928_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_986_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_958_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_845_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_923_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1022_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_984_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_940_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_945_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1026_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_950_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_898_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_978_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_911_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_948_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_953_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_955_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_982_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_899_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_913_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1007_nasdaq_1h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1038_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1002_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_935_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_951_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_907_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_905_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_893_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_987_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_887_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_956_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_938_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_910_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_943_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_904_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1023_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1008_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_996_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_939_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_946_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1028_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_941_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1020_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1014_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_989_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_885_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1029_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1034_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1019_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1037_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_920_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_936_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_915_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1027_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_925_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_930_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_995_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_981_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1017_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1039_nasdaq_1d_comp_heiken_ma_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_890_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_891_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_883_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_892_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1006_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1004_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_992_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_889_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1013_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_882_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_881_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1001_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_884_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_888_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_968_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1016_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_971_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_983_nasdaq_1h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_880_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_965_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_977_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
