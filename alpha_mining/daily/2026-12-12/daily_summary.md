# Alpha_mining — Alpha Mining Daily Summary (2026-12-12)

- **Generated (UTC):** `2026-12-12T12:36:09Z`
- **Models Tested Today:** `573` (`ETHUSDT`: 240, `NASDAQ`: 240, `XAUUSD`: 93) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `3549`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=3549` trials = `0.996224`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-12 — 573 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_2977_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +38.8% | +5.6% | 13.2% | 0.62 | 0.51 | 0.83 | +20.3% | 47 | 57.5% | 2.42 | +97.3% |
| `alpha_2978_xauusd_4h_kalman_efficiency_trend_12_5_0_55_3_30_so` | XAUUSD | 4h | short_only | -2.0% | -0.4% | 16.6% | 0.00 | -0.20 | 0.25 | +3.7% | 86 | 32.6% | 0.99 | +104.3% |
| `alpha_2979_xauusd_1d_asymmetric_semivariance_36_0_32_momentum_lo` | XAUUSD | 1d | long_only | +84.2% | +10.7% | 20.4% | 0.79 | 1.26 | 0.36 | +9.9% | 22 | 59.1% | 3.83 | +97.3% |
| `alpha_2980_xauusd_4h_comp_kalman_eff_impulse_ef_agree_ls` | XAUUSD | 4h | long_short | -14.4% | -3.1% | 28.9% | -0.20 | -0.85 | 0.61 | +14.0% | 317 | 45.7% | 0.91 | +104.3% |
| `alpha_2981_xauusd_30m_gp_max2_min2_gt10_ret_16_vo_0_5_lo` | XAUUSD | 30m | long_only | -12.7% | -4.4% | 14.1% | -0.60 | -0.36 | -1.41 | -6.8% | 105 | 49.5% | 0.58 | +80.7% |
| `alpha_2982_xauusd_1d_kalman_efficiency_trend_12_5_0_25_3_30_so` | XAUUSD | 1d | short_only | +6.4% | +1.0% | 17.6% | 0.16 | -0.07 | 0.48 | +9.7% | 24 | 45.8% | 1.30 | +97.3% |
| `alpha_2983_xauusd_4h_liquidity_sweep_reversal_24_0_38_10_lo` | XAUUSD | 4h | long_only | -8.4% | -1.7% | 17.5% | -0.18 | -0.23 | -0.12 | -2.6% | 171 | 50.9% | 0.91 | +104.3% |
| `alpha_2984_xauusd_1h_gp_sub_ema20_ret_4_min2_gt0_0_3_ls` | XAUUSD | 1h | long_short | +11.2% | +2.7% | 15.3% | 0.34 | 0.71 | 0.14 | +1.2% | 185 | 40.5% | 1.17 | +104.9% |
| `alpha_2985_xauusd_1d_hurst_variance_regime_6_36_0_16_1_8_lo` | XAUUSD | 1d | long_only | +4.3% | +0.7% | 14.6% | 0.13 | 0.05 | 0.24 | +3.9% | 68 | 51.5% | 1.13 | +97.3% |
| `alpha_2986_xauusd_1d_comp_rsi_regime_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | -12.5% | -2.2% | 25.6% | -0.10 | -0.17 | -0.02 | -3.7% | 95 | 43.2% | 0.91 | +97.3% |
| `alpha_2987_xauusd_4h_vwap_volume_dislocation_32_2_0_1_45_absorpt` | XAUUSD | 4h | long_only | +2.0% | +0.4% | 4.8% | 0.14 | -0.25 | 0.69 | +4.5% | 58 | 50.0% | 1.14 | +104.3% |
| `alpha_2988_xauusd_15m_gp_min2_min2_neg_wick_4_vol_0_35_so` | XAUUSD | 15m | short_only | -84.7% | -53.4% | 85.0% | -4.90 | -5.99 | -2.92 | -32.4% | 5,323 | 43.6% | 0.67 | +58.0% |
| `alpha_2989_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_so` | XAUUSD | 1d | short_only | -31.4% | -6.1% | 48.0% | -0.49 | -0.45 | -0.59 | -16.8% | 73 | 53.4% | 0.58 | +97.3% |
| `alpha_2990_xauusd_4h_hurst_variance_regime_3_48_0_16_1_8_ls` | XAUUSD | 4h | long_short | -60.3% | -16.9% | 61.5% | -1.62 | -1.45 | -1.98 | -36.8% | 986 | 39.5% | 0.69 | +104.3% |
| `alpha_2991_xauusd_5m_gp_min2_min2_neg_wick_1_vol_0_5_lo` | XAUUSD | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.7% |
| `alpha_2992_xauusd_4h_kalman_efficiency_trend_12_8_0_25_3_30_so` | XAUUSD | 4h | short_only | -0.3% | -0.1% | 26.5% | 0.05 | -0.53 | 0.84 | +17.8% | 126 | 33.3% | 1.03 | +104.3% |
| `alpha_2993_xauusd_1d_asymmetric_semivariance_36_0_42_momentum_lo` | XAUUSD | 1d | long_only | +52.4% | +7.3% | 21.5% | 0.63 | 1.16 | 0.06 | -0.9% | 17 | 64.7% | 3.27 | +97.3% |
| `alpha_2994_xauusd_4h_comp_kalman_eff_donchian_b_filter_ls` | XAUUSD | 4h | long_short | +25.6% | +4.7% | 17.6% | 0.36 | 0.34 | 0.43 | +11.3% | 201 | 43.3% | 1.21 | +104.3% |
| `alpha_2995_xauusd_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +54.1% | +7.5% | 13.2% | 0.76 | 0.79 | 0.79 | +20.7% | 37 | 64.9% | 2.70 | +97.3% |
| `alpha_2996_xauusd_1h_gp_min2_diff4_eff_16_diff4_0_3_ls` | XAUUSD | 1h | long_short | -92.4% | -47.6% | 93.1% | -4.11 | -5.49 | -2.14 | -40.8% | 3,454 | 30.8% | 0.58 | +104.9% |
| `alpha_2997_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_so` | XAUUSD | 1d | short_only | +3.8% | +0.6% | 17.9% | 0.12 | -0.16 | 0.50 | +9.8% | 22 | 36.4% | 1.22 | +97.3% |
| `alpha_2998_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_so` | XAUUSD | 4h | short_only | -31.2% | -7.2% | 40.7% | -0.64 | -0.60 | -0.75 | -16.1% | 233 | 48.1% | 0.73 | +104.3% |
| `alpha_2999_xauusd_30m_gp_mul_min2_gt10_ret_16_vol_0_5_lo` | XAUUSD | 30m | long_only | -1.5% | -0.5% | 1.5% | -0.61 | 0.00 | -1.12 | -1.5% | 3 | 0.0% | 0.00 | +80.7% |
| `alpha_3000_xauusd_1d_hurst_variance_regime_4_48_0_12_1_6_ls` | XAUUSD | 1d | long_short | -33.7% | -6.6% | 46.1% | -0.44 | -0.52 | -0.37 | -14.7% | 212 | 46.7% | 0.78 | +97.3% |
| `alpha_3001_xauusd_1d_comp_heiken_ma_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | +10.3% | +1.6% | 21.4% | 0.19 | 0.04 | 0.41 | +10.7% | 81 | 46.9% | 1.16 | +97.3% |
| `alpha_3002_ethusdt_4h_gp_min2_diff4_ret_8_ema20_w_0_5_lo` | ETHUSDT | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -63.7% |
| `alpha_3003_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_so` | ETHUSDT | 1d | short_only | -36.0% | -7.2% | 80.6% | -0.02 | -0.67 | 1.50 | +134.1% | 21 | 47.6% | 0.97 | +145.2% |
| `alpha_3004_ethusdt_4h_vwap_volume_dislocation_48_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +32.3% | +5.8% | 19.3% | 0.45 | 0.49 | 0.32 | +5.0% | 74 | 48.6% | 1.41 | -63.7% |
| `alpha_3005_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_so` | ETHUSDT | 30m | short_only | -37.6% | -14.5% | 41.1% | -1.42 | -1.04 | -2.76 | -18.5% | 73 | 35.6% | 0.44 | -38.7% |
| `alpha_3006_ethusdt_1d_gp_min2_min2_neg_ret_8_volr_0_3_ls` | ETHUSDT | 1d | long_short | -95.4% | -40.1% | 96.9% | -0.39 | -0.19 | -0.96 | -76.0% | 102 | 55.9% | 0.68 | +145.2% |
| `alpha_3007_ethusdt_1h_kalman_efficiency_trend_18_3_0_55_3_30_so` | ETHUSDT | 1h | short_only | -6.2% | -1.6% | 50.8% | 0.07 | 0.42 | -0.53 | -23.4% | 186 | 34.4% | 1.03 | +14.1% |
| `alpha_3008_ethusdt_4h_asymmetric_semivariance_36_0_42_contrarian` | ETHUSDT | 4h | long_short | -94.7% | -44.5% | 95.9% | -0.72 | -0.72 | -0.74 | -58.0% | 192 | 61.5% | 0.70 | -63.7% |
| `alpha_3009_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +182.5% | +18.9% | 44.9% | 0.78 | 0.41 | 1.62 | +106.5% | 37 | 59.5% | 2.43 | +145.2% |
| `alpha_3010_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_so` | ETHUSDT | 1h | short_only | -80.0% | -33.2% | 85.0% | -0.95 | -1.48 | 0.44 | +11.3% | 799 | 51.9% | 0.81 | +14.1% |
| `alpha_3011_ethusdt_4h_comp_hurst_vari_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | +8.5% | +1.6% | 26.9% | 0.19 | 0.59 | -0.93 | -16.0% | 99 | 38.4% | 1.14 | -63.7% |
| `alpha_3012_ethusdt_5m_gp_min2_gt05_ret_4_min2_neg_0_5_lo` | ETHUSDT | 5m | long_only | -0.8% | -0.5% | 1.2% | -1.38 | -0.62 | -2.42 | -0.6% | 7 | 14.3% | 0.14 | -42.5% |
| `alpha_3013_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_so` | ETHUSDT | 1d | short_only | -57.5% | -13.3% | 71.5% | -0.39 | -0.31 | -0.57 | -28.9% | 85 | 44.7% | 0.77 | +145.2% |
| `alpha_3014_ethusdt_4h_kalman_efficiency_trend_12_8_0_4_3_30_so` | ETHUSDT | 4h | short_only | +100.8% | +15.0% | 38.6% | 0.55 | 0.59 | 0.45 | +16.6% | 125 | 41.6% | 1.39 | -63.7% |
| `alpha_3015_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_lo` | ETHUSDT | 1h | long_only | -13.8% | -3.7% | 41.5% | 0.02 | 0.52 | -1.15 | -37.4% | 625 | 37.9% | 1.01 | +14.1% |
| `alpha_3016_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls` | ETHUSDT | 15m | long_short | -97.4% | -77.2% | 97.8% | -3.05 | -3.32 | -2.37 | -53.5% | 2,722 | 51.1% | 0.72 | -56.8% |
| `alpha_3017_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 1d | long_only | -86.9% | -28.7% | 89.8% | -0.33 | -0.19 | -0.65 | -61.9% | 24 | 54.2% | 0.52 | +145.2% |
| `alpha_3018_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_so` | ETHUSDT | 4h | short_only | -75.2% | -24.4% | 90.2% | -0.35 | -0.71 | 0.58 | +26.6% | 215 | 60.5% | 0.87 | -63.7% |
| `alpha_3019_ethusdt_30m_gp_ema20_min2_sub_ret_8_eff_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -38.7% |
| `alpha_3020_ethusdt_4h_hurst_variance_regime_4_48_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -93.2% | -41.7% | 94.6% | -0.99 | -0.91 | -1.16 | -62.3% | 1,269 | 40.7% | 0.83 | -63.7% |
| `alpha_3021_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_so` | ETHUSDT | 1d | short_only | +10.5% | +1.7% | 53.6% | 0.22 | -0.17 | 1.08 | +79.1% | 41 | 46.3% | 1.23 | +145.2% |
| `alpha_3022_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_so` | ETHUSDT | 1d | short_only | -38.7% | -7.8% | 67.0% | -0.06 | -0.04 | -0.17 | -9.6% | 39 | 51.3% | 0.85 | +145.2% |
| `alpha_3023_ethusdt_1h_kalman_efficiency_trend_18_8_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -62.4% | -21.7% | 75.1% | -0.20 | -0.08 | -0.46 | -40.1% | 700 | 31.7% | 0.96 | +14.1% |
| `alpha_3024_ethusdt_4h_vwap_volume_dislocation_48_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +52.7% | +8.8% | 17.3% | 0.58 | 0.67 | 0.34 | +6.5% | 68 | 48.5% | 1.50 | -63.7% |
| `alpha_3025_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 30m | long_short | -52.5% | -21.9% | 58.0% | -1.66 | -1.41 | -2.52 | -23.0% | 179 | 38.0% | 0.57 | -38.7% |
| `alpha_3026_ethusdt_1h_gp_mul_gt05_vsurge_20_min2_0_3_ls` | ETHUSDT | 1h | long_short | -80.1% | -33.2% | 80.9% | -1.52 | -1.54 | -1.50 | -42.3% | 1,679 | 36.3% | 0.78 | +14.1% |
| `alpha_3027_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 1d | long_only | -91.4% | -33.6% | 92.8% | -0.62 | -0.57 | -0.71 | -61.4% | 17 | 41.2% | 0.22 | +145.2% |
| `alpha_3028_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +56.8% | +7.8% | 65.7% | 0.40 | -0.07 | 1.73 | +125.4% | 33 | 57.6% | 1.56 | +145.2% |
| `alpha_3029_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_so` | ETHUSDT | 1h | short_only | -88.2% | -41.5% | 91.9% | -1.07 | -1.56 | 0.11 | -4.9% | 674 | 49.4% | 0.76 | +14.1% |
| `alpha_3030_ethusdt_5m_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | ETHUSDT | 5m | long_only | -1.0% | -0.7% | 1.0% | -1.92 | -1.81 | -2.21 | -0.5% | 7 | 0.0% | 0.00 | -42.5% |
| `alpha_3031_ethusdt_4h_kalman_efficiency_trend_12_8_0_55_3_30_so` | ETHUSDT | 4h | short_only | +78.4% | +12.3% | 41.0% | 0.49 | 0.50 | 0.46 | +16.8% | 117 | 38.5% | 1.35 | -63.7% |
| `alpha_3032_ethusdt_1d_hurst_variance_regime_8_36_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -88.0% | -29.8% | 94.1% | -0.21 | 0.21 | -1.40 | -82.3% | 171 | 46.2% | 0.84 | +145.2% |
| `alpha_3033_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 4h | long_only | -68.9% | -20.9% | 79.8% | -0.23 | -0.16 | -0.40 | -37.2% | 162 | 56.8% | 0.87 | -63.7% |
| `alpha_3034_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_35_so` | ETHUSDT | 15m | short_only | -97.8% | -78.6% | 97.9% | -3.94 | -3.77 | -4.48 | -66.8% | 4,052 | 41.6% | 0.74 | -56.8% |
| `alpha_3035_ethusdt_1h_comp_heiken_ma_vwap_volum_filter_lo` | ETHUSDT | 1h | long_only | -8.9% | -2.3% | 45.9% | 0.06 | 0.33 | -0.63 | -21.8% | 774 | 37.6% | 1.02 | +14.1% |
| `alpha_3036_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_so` | ETHUSDT | 1d | short_only | +1.7% | +0.3% | 74.3% | 0.18 | -0.40 | 1.54 | +136.3% | 17 | 47.1% | 1.29 | +145.2% |
| `alpha_3037_ethusdt_4h_hurst_variance_regime_4_48_0_16_1_8_ls` | ETHUSDT | 4h | long_short | -91.1% | -38.4% | 92.5% | -1.13 | -1.14 | -1.11 | -50.9% | 1,028 | 40.6% | 0.79 | -63.7% |
| `alpha_3038_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_lo` | ETHUSDT | 30m | long_only | -23.9% | -8.7% | 29.6% | -0.91 | -0.96 | -0.76 | -5.4% | 106 | 39.6% | 0.70 | -38.7% |
| `alpha_3039_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_so` | ETHUSDT | 4h | short_only | -28.1% | -6.4% | 61.9% | -0.08 | 0.07 | -0.45 | -22.4% | 287 | 53.0% | 0.97 | -63.7% |
| `alpha_3040_ethusdt_30m_gp_sub_min2_neg_vsurge_36_v_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -38.7% |
| `alpha_3041_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +112.8% | +13.4% | 24.3% | 0.74 | 0.52 | 1.15 | +56.4% | 23 | 69.6% | 3.28 | +145.2% |
| `alpha_3042_ethusdt_1h_kalman_efficiency_trend_18_8_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -61.6% | -21.3% | 73.7% | -0.23 | -0.22 | -0.24 | -29.1% | 607 | 31.5% | 0.95 | +14.1% |
| `alpha_3043_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_so` | ETHUSDT | 1d | short_only | -20.0% | -3.7% | 78.3% | 0.21 | 0.33 | -0.37 | -22.6% | 32 | 53.1% | 0.99 | +145.2% |
| `alpha_3044_ethusdt_4h_vwap_volume_dislocation_72_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +140.4% | +19.2% | 32.0% | 0.83 | 1.16 | -0.07 | -5.6% | 170 | 49.4% | 1.50 | -63.7% |
| `alpha_3045_ethusdt_5m_gp_min2_neg_zs24_eff_8_sub_0_5_lo` | ETHUSDT | 5m | long_only | +1.5% | +1.0% | 0.2% | 0.82 | 0.98 | 0.00 | +0.0% | 3 | 66.7% | 30.39 | -42.5% |
| `alpha_3046_ethusdt_4h_asymmetric_semivariance_60_0_22_contrarian` | ETHUSDT | 4h | long_short | -97.9% | -54.0% | 98.4% | -0.85 | -0.73 | -1.18 | -73.2% | 155 | 60.0% | 0.63 | -63.7% |
| `alpha_3047_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_so` | ETHUSDT | 1d | short_only | -9.0% | -1.6% | 32.6% | -0.07 | -0.09 | -0.05 | -4.1% | 9 | 22.2% | 0.89 | +145.2% |
| `alpha_3048_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_so` | ETHUSDT | 1h | short_only | -88.0% | -41.1% | 88.6% | -1.72 | -1.94 | -1.12 | -30.5% | 760 | 49.9% | 0.65 | +14.1% |
| `alpha_3049_ethusdt_15m_gp_min2_gt10_wick_4_max2_vs_0_3_ls` | ETHUSDT | 15m | long_short | -100.0% | -98.0% | 100.0% | -10.79 | -9.89 | -13.88 | -95.0% | 9,779 | 41.6% | 0.61 | -56.8% |
| `alpha_3050_ethusdt_1d_hurst_variance_regime_8_36_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -82.0% | -24.9% | 90.0% | -0.15 | 0.19 | -1.13 | -74.0% | 153 | 46.4% | 0.87 | +145.2% |
| `alpha_3051_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | -24.5% | -5.5% | 49.3% | -0.04 | 0.15 | -0.52 | -24.2% | 248 | 39.5% | 0.99 | -63.7% |
| `alpha_3052_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian` | ETHUSDT | 1d | long_only | -86.4% | -28.3% | 89.1% | -0.51 | -0.34 | -0.84 | -65.5% | 15 | 40.0% | 0.20 | +145.2% |
| `alpha_3053_ethusdt_1h_kalman_efficiency_trend_18_5_0_25_3_30_so` | ETHUSDT | 1h | short_only | -56.9% | -19.0% | 69.9% | -0.43 | -0.74 | 0.17 | -0.9% | 331 | 30.5% | 0.87 | +14.1% |
| `alpha_3054_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 30m | long_short | -43.0% | -17.0% | 58.9% | -0.71 | -0.69 | -0.79 | -15.1% | 363 | 46.8% | 0.84 | -38.7% |
| `alpha_3055_ethusdt_4h_hurst_variance_regime_6_48_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -58.6% | -16.2% | 65.8% | -0.47 | -0.76 | 0.12 | -1.5% | 393 | 38.7% | 0.84 | -63.7% |
| `alpha_3056_ethusdt_1h_gp_sub_min2_neg_wick_4_volr_0_35_so` | ETHUSDT | 1h | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +14.1% |
| `alpha_3057_ethusdt_30m_gp_min2_mul_tanh_fundz_21_t_0_5_lo` | ETHUSDT | 30m | long_only | -44.8% | -17.9% | 48.9% | -1.22 | -1.37 | -0.85 | -11.2% | 355 | 29.9% | 0.70 | -38.7% |
| `alpha_3058_ethusdt_4h_kalman_efficiency_trend_18_3_0_25_3_30_so` | ETHUSDT | 4h | short_only | +60.4% | +9.9% | 48.6% | 0.44 | 0.38 | 0.58 | +25.1% | 100 | 43.0% | 1.34 | -63.7% |
| `alpha_3059_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +62.1% | +8.4% | 42.9% | 0.45 | 0.01 | 1.36 | +78.6% | 23 | 69.6% | 1.86 | +145.2% |
| `alpha_3060_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_so` | ETHUSDT | 1h | short_only | -81.5% | -34.4% | 83.2% | -1.12 | -1.42 | -0.26 | -12.3% | 667 | 55.3% | 0.76 | +14.1% |
| `alpha_3061_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_ls` | ETHUSDT | 1h | long_short | -72.4% | -27.6% | 76.9% | -0.54 | -0.32 | -1.06 | -48.2% | 1,265 | 38.3% | 0.91 | +14.1% |
| `alpha_3062_ethusdt_4h_vwap_volume_dislocation_72_1_6_1_25_thrust` | ETHUSDT | 4h | long_only | +273.0% | +30.2% | 28.3% | 1.11 | 1.28 | 0.66 | +21.0% | 138 | 51.5% | 1.79 | -63.7% |
| `alpha_3063_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_so` | ETHUSDT | 1d | short_only | -33.0% | -6.5% | 71.4% | -0.03 | -0.65 | 1.33 | +109.8% | 15 | 53.3% | 0.95 | +145.2% |
| `alpha_3064_ethusdt_15m_gp_mul_add_wick_1_zs24_ret_0_3_ls` | ETHUSDT | 15m | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -56.8% |
| `alpha_3065_ethusdt_4h_asymmetric_semivariance_60_0_32_contrarian` | ETHUSDT | 4h | long_short | -96.5% | -49.0% | 97.3% | -0.79 | -0.70 | -1.03 | -66.2% | 122 | 55.7% | 0.61 | -63.7% |
| `alpha_3066_ethusdt_5m_gp_sub_ema20_volr_6_24_max2_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -42.5% |
| `alpha_3067_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_so` | ETHUSDT | 1d | short_only | -62.6% | -15.1% | 98.0% | 0.45 | 0.56 | -0.33 | -49.0% | 21 | 42.9% | 0.51 | +145.2% |
| `alpha_3068_ethusdt_1d_hurst_variance_regime_8_36_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -78.3% | -22.5% | 87.6% | -0.18 | 0.15 | -1.10 | -69.4% | 113 | 42.5% | 0.85 | +145.2% |
| `alpha_3069_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 30m | long_only | -8.0% | -2.7% | 25.3% | -0.11 | 0.03 | -0.49 | -6.5% | 188 | 49.5% | 0.97 | -38.7% |
| `alpha_3070_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_so` | ETHUSDT | 4h | short_only | -71.3% | -22.1% | 87.5% | -0.49 | -0.65 | -0.09 | -14.0% | 247 | 51.4% | 0.83 | -63.7% |
| `alpha_3071_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian` | ETHUSDT | 1d | long_only | -25.5% | -4.8% | 63.1% | 0.15 | 0.16 | 0.14 | -17.4% | 17 | 58.8% | 1.08 | +145.2% |
| `alpha_3072_ethusdt_4h_hurst_variance_regime_4_48_0_2_2_0_ls` | ETHUSDT | 4h | long_short | -87.5% | -34.1% | 89.4% | -1.15 | -1.13 | -1.20 | -49.4% | 794 | 40.3% | 0.75 | -63.7% |
| `alpha_3073_ethusdt_1h_kalman_efficiency_trend_18_5_0_4_3_30_so` | ETHUSDT | 1h | short_only | -30.7% | -8.8% | 53.8% | -0.11 | -0.31 | 0.24 | +2.2% | 273 | 30.8% | 0.95 | +14.1% |
| `alpha_3074_ethusdt_30m_gp_min2_gt05_vsurge_20_neg_0_5_lo` | ETHUSDT | 30m | long_only | -62.2% | -27.6% | 64.2% | -1.91 | -1.93 | -1.88 | -24.7% | 859 | 50.2% | 0.69 | -38.7% |
| `alpha_3075_ethusdt_1h_comp_rsi_regime_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -72.5% | -27.6% | 76.3% | -0.52 | -0.25 | -1.17 | -51.5% | 1,582 | 37.5% | 0.93 | +14.1% |
| `alpha_3076_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +360.1% | +29.0% | 39.0% | 0.92 | 0.84 | 1.07 | +82.0% | 56 | 53.6% | 2.57 | +145.2% |
| `alpha_3077_ethusdt_5m_gp_mul_mul_gt05_vsurge_20_w_0_5_lo` | ETHUSDT | 5m | long_only | -1.0% | -0.7% | 1.0% | -1.25 | -1.17 | -1.51 | -0.5% | 3 | 0.0% | 0.00 | -42.5% |
| `alpha_3078_ethusdt_4h_kalman_efficiency_trend_18_3_0_4_3_30_so` | ETHUSDT | 4h | short_only | +78.6% | +12.3% | 39.5% | 0.51 | 0.55 | 0.40 | +12.4% | 79 | 40.5% | 1.48 | -63.7% |
| `alpha_3079_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_ls` | ETHUSDT | 1h | long_short | -96.5% | -56.7% | 96.6% | -2.04 | -2.32 | -1.34 | -47.5% | 1,774 | 50.1% | 0.74 | +14.1% |
| `alpha_3080_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_so` | ETHUSDT | 4h | short_only | +33.7% | +6.0% | 51.7% | 0.34 | 0.10 | 0.87 | +42.1% | 190 | 46.8% | 1.17 | -63.7% |
| `alpha_3081_ethusdt_1d_asymmetric_semivariance_60_0_32_contrarian` | ETHUSDT | 1d | long_only | -46.7% | -10.0% | 74.6% | 0.00 | -0.28 | 0.42 | +14.4% | 13 | 53.9% | 0.63 | +145.2% |
| `alpha_3082_nasdaq_1d_gp_max2_min2_gt10_ret_16_vo_0_35_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_3083_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_so` | NASDAQ | 4h | short_only | +0.0% | +0.1% | 13.5% | 0.06 | -2.61 | 3.92 | +11.8% | 40 | 32.5% | 1.02 | +7.0% |
| `alpha_3084_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -9.6% | -13.8% | 13.0% | -0.94 | -0.96 | -1.11 | -5.6% | 3 | 33.3% | 0.23 | +7.2% |
| `alpha_3085_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 4h | long_short | +2.0% | +3.0% | 10.2% | 0.25 | 0.32 | 0.18 | +0.3% | 12 | 50.0% | 1.17 | +7.0% |
| `alpha_3086_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_so` | NASDAQ | 30m | short_only | -21.6% | -30.0% | 24.0% | -3.20 | -5.03 | -0.14 | -0.5% | 167 | 33.5% | 0.57 | +6.9% |
| `alpha_3087_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_so` | NASDAQ | 1d | short_only | +1.7% | +2.5% | 2.2% | 0.61 | 0.42 | 1.00 | +0.9% | 3 | 66.7% | 2.75 | +7.2% |
| `alpha_3088_nasdaq_1h_kalman_efficiency_trend_18_8_0_55_3_30_ls` | NASDAQ | 1h | long_short | -13.3% | -18.9% | 22.2% | -1.07 | 0.01 | -3.38 | -12.7% | 99 | 35.4% | 0.74 | +6.9% |
| `alpha_3089_nasdaq_4h_gp_max2_fundz_21_mul_gt05_v_0_5_lo` | NASDAQ | 4h | long_only | -2.8% | -4.0% | 14.5% | -0.23 | 1.99 | -2.88 | -11.4% | 82 | 48.8% | 0.93 | +7.0% |
| `alpha_3090_nasdaq_1h_liquidity_sweep_reversal_16_0_28_16_so` | NASDAQ | 1h | short_only | -20.2% | -28.1% | 28.1% | -1.88 | -3.73 | 1.67 | +6.3% | 117 | 38.5% | 0.66 | +6.9% |
| `alpha_3091_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | -1.9% | -2.8% | 3.4% | -0.82 | -0.98 | 0.00 | +0.0% | 7 | 42.9% | 0.45 | +7.0% |
| `alpha_3092_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_ls` | NASDAQ | 1h | long_short | -31.5% | -42.6% | 36.2% | -3.18 | -3.24 | -3.15 | -12.5% | 230 | 33.5% | 0.60 | +6.9% |
| `alpha_3093_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_so` | NASDAQ | 1d | short_only | +8.0% | +11.9% | 9.8% | 0.75 | -0.66 | 1.97 | +11.1% | 2 | 50.0% | 3.97 | +7.2% |
| `alpha_3094_nasdaq_5m_gp_ema20_min2_eff_8_sub_ret_0_5_lo` | NASDAQ | 5m | long_only | +0.3% | +0.5% | 2.3% | 0.26 | 0.15 | 0.52 | +0.2% | 29 | 34.5% | 1.11 | +6.9% |
| `alpha_3095_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_ls` | NASDAQ | 4h | long_short | -25.2% | -34.7% | 25.2% | -4.37 | -4.40 | -4.34 | -9.1% | 108 | 25.9% | 0.30 | +7.0% |
| `alpha_3096_nasdaq_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | NASDAQ | 15m | long_short | -56.3% | -70.3% | 56.7% | -11.71 | -15.50 | -7.63 | -19.9% | 905 | 23.2% | 0.34 | +7.0% |
| `alpha_3097_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_so` | NASDAQ | 1d | short_only | -0.2% | -0.3% | 2.2% | -0.10 | 0.00 | -0.19 | -0.2% | 1 | 0.0% | 0.00 | +7.2% |
| `alpha_3098_nasdaq_4h_comp_asymmetric_liquidity_dip_in_lo` | NASDAQ | 4h | long_only | -0.6% | -0.9% | 2.9% | -0.27 | -0.67 | 2.49 | +0.6% | 7 | 42.9% | 0.73 | +7.0% |
| `alpha_3099_nasdaq_30m_gp_mul_mul_gt05_ret_32_wick_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_3100_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_so` | NASDAQ | 4h | short_only | -19.5% | -27.2% | 21.7% | -2.29 | -2.14 | -2.77 | -10.8% | 20 | 20.0% | 0.19 | +7.0% |
| `alpha_3101_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_so` | NASDAQ | 1d | short_only | -14.5% | -20.5% | 14.5% | -1.44 | -1.68 | -1.34 | -6.3% | 5 | 20.0% | 0.11 | +7.2% |
| `alpha_3102_nasdaq_1h_gp_mul_ema20_ret_32_mul_gt0_0_3_ls` | NASDAQ | 1h | long_short | -1.9% | -2.7% | 1.9% | -1.77 | -1.45 | -2.40 | -0.9% | 3 | 0.0% | 0.00 | +6.9% |
| `alpha_3103_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 4h | long_only | -13.5% | -19.1% | 21.0% | -0.98 | -0.46 | -1.78 | -9.9% | 13 | 38.5% | 0.25 | +7.0% |
| `alpha_3104_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | short_only | +3.5% | +5.1% | 4.3% | 0.55 | -0.21 | 1.38 | +4.2% | 2 | 50.0% | 5.70 | +7.2% |
| `alpha_3105_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_ls` | NASDAQ | 1h | long_short | -16.6% | -23.4% | 24.7% | -1.13 | -2.72 | 0.93 | +4.8% | 224 | 47.3% | 0.83 | +6.9% |
| `alpha_3106_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_so` | NASDAQ | 1d | short_only | +0.2% | +0.3% | 0.9% | 0.23 | 0.28 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3107_nasdaq_30m_comp_kalman_eff_donchian_b_filter_so` | NASDAQ | 30m | short_only | -16.3% | -23.0% | 19.7% | -1.72 | -3.12 | 0.28 | +0.7% | 119 | 27.7% | 0.67 | +6.9% |
| `alpha_3108_nasdaq_1h_kalman_efficiency_trend_28_3_0_25_3_30_ls` | NASDAQ | 1h | long_short | -20.3% | -28.3% | 24.7% | -1.78 | -1.46 | -2.45 | -9.5% | 94 | 34.0% | 0.61 | +6.9% |
| `alpha_3109_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 4h | long_only | -1.4% | -2.1% | 6.0% | -0.28 | 0.86 | -3.25 | -4.1% | 21 | 33.3% | 0.87 | +7.0% |
| `alpha_3110_nasdaq_5m_gp_max2_sub_wick_1_fundz_42_0_5_lo` | NASDAQ | 5m | long_only | -99.7% | -100.0% | 99.7% | -45.07 | -46.32 | -43.53 | -85.1% | 6,001 | 13.2% | 0.19 | +6.9% |
| `alpha_3111_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_ls` | NASDAQ | 4h | long_short | -25.9% | -35.6% | 28.5% | -2.99 | -3.46 | -1.93 | -5.8% | 161 | 35.4% | 0.56 | +7.0% |
| `alpha_3112_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_so` | NASDAQ | 1d | short_only | +3.7% | +5.5% | 2.2% | 1.05 | 0.00 | 1.91 | +3.7% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3113_nasdaq_15m_gp_min2_neg_zs24_ret_4_sub_0_3_ls` | NASDAQ | 15m | long_short | -88.0% | -95.5% | 88.5% | -14.63 | -20.11 | -9.52 | -44.7% | 2,135 | 21.0% | 0.34 | +7.0% |
| `alpha_3114_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_lo` | NASDAQ | 1h | long_only | -13.4% | -19.0% | 18.6% | -2.05 | -0.67 | -5.02 | -10.5% | 115 | 34.8% | 0.66 | +6.9% |
| `alpha_3115_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_so` | NASDAQ | 1d | short_only | +5.2% | +7.8% | 8.8% | 0.54 | -1.77 | 2.26 | +12.5% | 2 | 50.0% | 1.93 | +7.2% |
| `alpha_3116_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 4h | long_only | -12.6% | -17.9% | 19.1% | -0.94 | -0.32 | -1.84 | -10.2% | 10 | 30.0% | 0.21 | +7.0% |
| `alpha_3117_nasdaq_30m_gp_sub_ema20_ret_4_max2_ret_0_5_lo` | NASDAQ | 30m | long_only | -0.7% | -1.0% | 2.1% | -0.52 | -0.29 | -3.35 | -0.4% | 17 | 52.9% | 0.72 | +6.9% |
| `alpha_3118_nasdaq_4h_liquidity_sweep_reversal_40_0_28_6_ls` | NASDAQ | 4h | long_short | -22.9% | -31.7% | 24.2% | -2.82 | -3.32 | -1.86 | -5.7% | 57 | 31.6% | 0.41 | +7.0% |
| `alpha_3119_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 1d | short_only | -3.9% | -5.7% | 9.3% | -0.41 | -1.47 | 0.58 | +1.9% | 2 | 50.0% | 0.33 | +7.2% |
| `alpha_3120_nasdaq_4h_kalman_efficiency_trend_40_3_0_55_3_30_ls` | NASDAQ | 4h | long_short | -4.3% | -6.2% | 16.2% | -0.37 | 0.80 | -1.86 | -8.0% | 11 | 27.3% | 0.79 | +7.0% |
| `alpha_3121_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_so` | NASDAQ | 30m | short_only | -0.7% | -1.0% | 3.6% | -0.19 | -0.16 | -0.39 | -0.2% | 14 | 35.7% | 0.74 | +6.9% |
| `alpha_3122_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_so` | NASDAQ | 1d | short_only | -4.3% | -6.2% | 7.4% | -0.71 | -1.43 | 0.50 | +1.0% | 3 | 33.3% | 0.28 | +7.2% |
| `alpha_3123_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_ls` | NASDAQ | 1h | long_short | -28.5% | -38.9% | 32.6% | -2.97 | -5.12 | -0.38 | -2.2% | 281 | 38.1% | 0.63 | +6.9% |
| `alpha_3124_nasdaq_5m_gp_min2_min2_gt05_volr_6_24_0_5_lo` | NASDAQ | 5m | long_only | -3.7% | -5.3% | 3.7% | -5.60 | -6.32 | -3.72 | -0.6% | 36 | 2.8% | 0.00 | +6.9% |
| `alpha_3125_nasdaq_1h_kalman_efficiency_trend_28_3_0_4_3_30_ls` | NASDAQ | 1h | long_short | -14.9% | -21.1% | 19.1% | -1.40 | -0.57 | -3.24 | -10.6% | 72 | 33.3% | 0.64 | +6.9% |
| `alpha_3126_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 4h | long_only | -0.7% | -1.0% | 6.7% | -0.08 | 1.33 | -2.80 | -5.5% | 17 | 41.2% | 0.96 | +7.0% |
| `alpha_3127_nasdaq_1d_comp_hurst_vari_donchian_b_filter_so` | NASDAQ | 1d | short_only | +5.6% | +8.3% | 1.3% | 0.98 | 0.00 | 1.80 | +5.6% | 2 | 50.0% | 5.70 | +7.2% |
| `alpha_3128_nasdaq_15m_gp_ema20_min2_mul_fundz_42_0_3_ls` | NASDAQ | 15m | long_short | -12.7% | -18.1% | 22.9% | -1.29 | -2.99 | 2.59 | +7.8% | 210 | 39.0% | 0.79 | +7.0% |
| `alpha_3129_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 4h | long_only | +0.1% | +0.1% | 13.0% | 0.10 | 1.22 | -1.32 | -7.5% | 9 | 55.6% | 1.05 | +7.0% |
| `alpha_3130_nasdaq_4h_hurst_variance_regime_6_48_0_12_1_6_lo` | NASDAQ | 4h | long_only | -19.9% | -27.8% | 22.5% | -2.38 | -1.97 | -3.17 | -10.5% | 72 | 34.7% | 0.37 | +7.0% |
| `alpha_3131_nasdaq_1h_comp_heiken_ma_vwap_volum_dip_in_ls` | NASDAQ | 1h | long_short | -5.1% | -7.4% | 5.9% | -2.13 | -1.94 | -3.04 | -1.5% | 23 | 17.4% | 0.12 | +6.9% |
| `alpha_3132_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_so` | NASDAQ | 1d | short_only | -0.7% | -1.0% | 2.2% | -0.42 | 0.00 | -0.77 | -0.7% | 1 | 0.0% | 0.00 | +7.2% |
| `alpha_3133_nasdaq_30m_gp_sub_ret_8_mul_eff_16_tan_0_5_lo` | NASDAQ | 30m | long_only | -18.9% | -26.5% | 22.4% | -3.32 | -3.03 | -4.03 | -7.1% | 218 | 26.6% | 0.58 | +6.9% |
| `alpha_3134_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_so` | NASDAQ | 1d | short_only | +2.8% | +4.1% | 9.1% | 0.33 | -2.49 | 2.27 | +12.5% | 2 | 50.0% | 1.44 | +7.2% |
| `alpha_3135_nasdaq_4h_comp_hurst_vari_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -13.9% | -19.7% | 15.6% | -1.63 | -1.80 | -1.54 | -5.7% | 54 | 29.6% | 0.58 | +7.0% |
| `alpha_3136_nasdaq_1h_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | NASDAQ | 1h | long_short | -11.4% | -16.2% | 11.5% | -1.22 | -1.17 | -1.34 | -5.0% | 256 | 35.5% | 0.79 | +6.9% |
| `alpha_3137_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_3138_nasdaq_1h_liquidity_sweep_reversal_24_0_28_10_ls` | NASDAQ | 1h | long_short | -18.6% | -26.1% | 27.2% | -1.51 | -3.32 | 1.13 | +5.1% | 240 | 47.1% | 0.78 | +6.9% |
| `alpha_3139_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_so` | NASDAQ | 1d | short_only | +1.2% | +1.8% | 2.2% | 0.46 | 0.56 | 0.18 | +0.1% | 3 | 100.0% | 999.00 | +7.2% |
| `alpha_3140_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_so` | NASDAQ | 30m | short_only | -1.2% | -1.7% | 4.9% | -0.26 | 0.24 | -1.79 | -1.8% | 38 | 42.1% | 0.89 | +6.9% |
| `alpha_3141_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 4h | long_only | +0.5% | +0.8% | 13.0% | 0.13 | 1.29 | -1.37 | -7.5% | 8 | 75.0% | 1.09 | +7.0% |
| `alpha_3142_nasdaq_1h_kalman_efficiency_trend_28_3_0_55_3_30_ls` | NASDAQ | 1h | long_short | -14.4% | -20.4% | 19.2% | -1.54 | -0.35 | -3.90 | -12.1% | 62 | 33.9% | 0.61 | +6.9% |
| `alpha_3143_nasdaq_5m_gp_sub_ret_8_mul_neg_eff_16_0_5_lo` | NASDAQ | 5m | long_only | -81.0% | -91.2% | 81.4% | -22.04 | -22.47 | -21.45 | -41.5% | 1,607 | 14.0% | 0.22 | +6.9% |
| `alpha_3144_nasdaq_4h_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +3.3% | +4.9% | 2.4% | 1.12 | 1.39 | -0.04 | -0.0% | 9 | 55.6% | 2.23 | +7.0% |
| `alpha_3145_nasdaq_4h_liquidity_sweep_reversal_40_0_28_10_ls` | NASDAQ | 4h | long_short | -23.2% | -32.1% | 24.2% | -2.45 | -2.65 | -2.11 | -7.5% | 41 | 39.0% | 0.39 | +7.0% |
| `alpha_3146_nasdaq_15m_gp_zs24_min2_max2_eff_16_re_0_3_ls` | NASDAQ | 15m | long_short | -89.2% | -96.2% | 89.6% | -12.96 | -13.52 | -11.79 | -47.5% | 2,193 | 23.4% | 0.46 | +7.0% |
| `alpha_3147_nasdaq_4h_hurst_variance_regime_6_48_0_16_1_8_lo` | NASDAQ | 4h | long_only | -20.1% | -28.1% | 22.3% | -2.49 | -2.05 | -3.31 | -10.7% | 73 | 35.6% | 0.37 | +7.0% |
| `alpha_3148_nasdaq_30m_comp_kalman_eff_ibs_revers_dip_in_so` | NASDAQ | 30m | short_only | -47.5% | -61.1% | 47.9% | -9.89 | -11.50 | -8.39 | -19.8% | 504 | 31.8% | 0.35 | +6.9% |
| `alpha_3149_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_so` | NASDAQ | 1d | short_only | +2.2% | +3.3% | 10.0% | 0.28 | -2.21 | 1.93 | +10.7% | 2 | 50.0% | 1.40 | +7.2% |
| `alpha_3150_nasdaq_4h_kalman_efficiency_trend_40_5_0_25_3_30_ls` | NASDAQ | 4h | long_short | -10.6% | -15.1% | 22.9% | -0.70 | -0.23 | -1.39 | -8.4% | 23 | 30.4% | 0.73 | +7.0% |
| `alpha_3151_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_3152_nasdaq_1h_liquidity_sweep_reversal_24_0_28_16_ls` | NASDAQ | 1h | long_short | -15.8% | -22.3% | 28.1% | -1.15 | -3.20 | 1.90 | +9.8% | 197 | 48.7% | 0.82 | +6.9% |
| `alpha_3153_nasdaq_30m_gp_ema8_sub_wick_12_tanh_fu_0_5_lo` | NASDAQ | 30m | long_only | -2.0% | -2.9% | 4.4% | -1.00 | 0.05 | -3.35 | -2.0% | 12 | 41.7% | 0.51 | +6.9% |
| `alpha_3154_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_so` | NASDAQ | 1d | short_only | +0.9% | +1.4% | 2.2% | 0.40 | 0.48 | 0.00 | +0.0% | 2 | 100.0% | 999.00 | +7.2% |
| `alpha_3155_nasdaq_1h_comp_rsi_regime_vwap_volum_filter_lo` | NASDAQ | 1h | long_only | -16.3% | -23.0% | 21.0% | -2.25 | -1.41 | -4.00 | -9.7% | 145 | 33.8% | 0.64 | +6.9% |
| `alpha_3156_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 4h | long_only | +10.6% | +15.9% | 7.9% | 0.96 | 2.04 | -0.14 | -1.3% | 7 | 57.1% | 2.51 | +7.0% |
| `alpha_3157_nasdaq_5m_gp_add_mul_min2_eff_32_ret_0_5_lo` | NASDAQ | 5m | long_only | -32.2% | -43.5% | 33.0% | -8.35 | -9.47 | -6.86 | -11.3% | 469 | 23.4% | 0.29 | +6.9% |
| `alpha_3158_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_so` | NASDAQ | 1d | short_only | -0.2% | -0.3% | 2.2% | -0.10 | 0.00 | -0.19 | -0.2% | 1 | 0.0% | 0.00 | +7.2% |
| `alpha_3159_nasdaq_1h_kalman_efficiency_trend_28_5_0_25_3_30_ls` | NASDAQ | 1h | long_short | -7.4% | -10.6% | 18.2% | -0.50 | -0.04 | -1.45 | -6.3% | 94 | 35.1% | 0.86 | +6.9% |
| `alpha_3160_nasdaq_1d_comp_rsi_regime_donchian_b_filter_so` | NASDAQ | 1d | short_only | +4.3% | +6.4% | 6.9% | 0.48 | -0.29 | 1.18 | +5.6% | 2 | 50.0% | 4.52 | +7.2% |
| `alpha_3161_nasdaq_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls` | NASDAQ | 15m | long_short | -82.6% | -92.3% | 83.0% | -13.54 | -17.88 | -8.94 | -38.0% | 1,743 | 18.9% | 0.33 | +7.0% |
| `alpha_3162_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +7.0% | +1.1% | 13.2% | 0.18 | 0.34 | 0.09 | +0.6% | 25 | 64.0% | 1.28 | +100.1% |
| `alpha_3163_xauusd_4h_kalman_efficiency_trend_12_8_0_4_3_30_so` | XAUUSD | 4h | short_only | +12.5% | +2.4% | 13.0% | 0.29 | -0.04 | 0.75 | +14.9% | 102 | 37.2% | 1.24 | +107.3% |
| `alpha_3164_xauusd_4h_gp_min2_diff4_sub_ret_32_vo_0_5_lo` | XAUUSD | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +107.3% |
| `alpha_3165_xauusd_1d_comp_rsi_regime_donchian_b_filter_ls` | XAUUSD | 1d | long_short | +55.9% | +7.7% | 21.5% | 0.56 | 0.49 | 0.71 | +26.5% | 52 | 42.3% | 1.87 | +100.1% |
| `alpha_3166_xauusd_1d_asymmetric_semivariance_60_0_22_momentum_lo` | XAUUSD | 1d | long_only | +32.4% | +4.8% | 20.4% | 0.41 | 0.38 | 0.51 | +16.5% | 19 | 42.1% | 2.11 | +100.1% |
| `alpha_3167_xauusd_1d_kalman_efficiency_trend_12_5_0_55_3_30_so` | XAUUSD | 1d | short_only | -6.6% | -1.1% | 18.0% | -0.10 | -0.32 | 0.19 | +2.7% | 18 | 38.9% | 0.66 | +100.1% |
| `alpha_3168_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_ls` | XAUUSD | 4h | long_short | -34.8% | -8.2% | 52.1% | -0.59 | -0.24 | -1.21 | -26.6% | 462 | 51.3% | 0.83 | +107.3% |
| `alpha_3169_xauusd_1h_gp_sub_ema20_ret_4_min2_gt0_0_3_ls` | XAUUSD | 1h | long_short | +13.0% | +3.1% | 14.2% | 0.43 | 0.59 | 0.40 | +5.2% | 191 | 39.3% | 1.23 | +107.8% |
| `alpha_3170_xauusd_1d_hurst_variance_regime_6_36_0_2_2_0_lo` | XAUUSD | 1d | long_only | +1.0% | +0.2% | 14.7% | 0.06 | 0.05 | 0.08 | +0.5% | 57 | 56.1% | 1.06 | +100.1% |
| `alpha_3171_xauusd_4h_comp_asymmetric_ibs_revers_dip_in_lo` | XAUUSD | 4h | long_only | -15.7% | -3.4% | 17.2% | -0.39 | -0.34 | -0.48 | -7.4% | 436 | 62.2% | 0.87 | +107.3% |
| `alpha_3172_xauusd_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | XAUUSD | 30m | long_only | +3.6% | +1.2% | 2.8% | 0.68 | 1.03 | -0.92 | -0.8% | 16 | 56.2% | 2.45 | +83.3% |
| `alpha_3173_xauusd_1h_comp_kalman_eff_liquidity_dip_in_ls` | XAUUSD | 1h | long_short | -10.8% | -2.8% | 21.2% | -0.44 | 0.47 | -1.93 | -16.5% | 240 | 50.4% | 0.87 | +107.8% |
| `alpha_3174_xauusd_4h_vwap_volume_dislocation_32_2_0_1_45_absorpt` | XAUUSD | 4h | long_only | +7.2% | +1.4% | 6.1% | 0.32 | 0.07 | 0.67 | +6.5% | 57 | 59.6% | 1.39 | +107.3% |
| `alpha_3175_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_so` | XAUUSD | 1d | short_only | -43.7% | -9.1% | 57.3% | -0.63 | -0.50 | -0.85 | -27.7% | 55 | 45.5% | 0.47 | +100.1% |
| `alpha_3176_xauusd_5m_gp_ema20_min2_diff4_ret_8_m_0_45_so` | XAUUSD | 5m | short_only | -73.3% | -59.1% | 73.8% | -5.47 | -5.43 | -5.59 | -31.2% | 2,913 | 37.3% | 0.66 | +9.2% |
| `alpha_3177_xauusd_4h_hurst_variance_regime_3_48_0_2_2_0_ls` | XAUUSD | 4h | long_short | -46.2% | -11.7% | 47.8% | -1.19 | -1.25 | -1.26 | -24.4% | 747 | 37.9% | 0.72 | +107.3% |
| `alpha_3178_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_so` | XAUUSD | 1d | short_only | -7.7% | -1.3% | 23.2% | -0.10 | -0.25 | 0.15 | +1.9% | 26 | 46.1% | 0.77 | +100.1% |
| `alpha_3179_xauusd_15m_gp_ema8_min2_eff_8_sub_ret_0_3_ls` | XAUUSD | 15m | long_short | -74.2% | -42.3% | 75.0% | -3.44 | -4.06 | -2.48 | -30.1% | 2,870 | 26.2% | 0.71 | +60.3% |
| `alpha_3180_xauusd_4h_kalman_efficiency_trend_12_8_0_55_3_30_so` | XAUUSD | 4h | short_only | +6.3% | +1.2% | 17.1% | 0.17 | -0.18 | 0.67 | +12.6% | 90 | 40.0% | 1.15 | +107.3% |
| `alpha_3181_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_thrust` | XAUUSD | 1d | long_only | -0.5% | -0.1% | 13.2% | 0.04 | 0.23 | -0.12 | -4.8% | 22 | 63.6% | 1.03 | +100.1% |
| `alpha_3182_xauusd_1h_comp_kalman_eff_liquidity_dip_in_so` | XAUUSD | 1h | short_only | -15.6% | -4.2% | 16.4% | -1.00 | -0.25 | -2.29 | -13.3% | 110 | 43.6% | 0.61 | +107.8% |
| `alpha_3183_xauusd_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls` | XAUUSD | 1d | long_short | +5.6% | +0.9% | 32.8% | 0.14 | -0.42 | 0.79 | +30.1% | 25 | 40.0% | 1.21 | +100.1% |
| `alpha_3184_xauusd_4h_liquidity_sweep_reversal_24_0_38_16_lo` | XAUUSD | 4h | long_only | -5.9% | -1.2% | 20.7% | -0.08 | -0.27 | 0.19 | +2.3% | 146 | 52.0% | 0.96 | +107.3% |
| `alpha_3185_xauusd_30m_gp_min2_diff4_sub_ret_32_wi_0_5_lo` | XAUUSD | 30m | long_only | +1.9% | +0.6% | 0.5% | 0.76 | 0.91 | 0.17 | +0.1% | 26 | 46.1% | 2.18 | +83.3% |
| `alpha_3186_xauusd_1d_hurst_variance_regime_4_48_0_16_1_8_ls` | XAUUSD | 1d | long_short | -39.3% | -8.0% | 42.8% | -0.68 | -0.46 | -1.07 | -25.7% | 174 | 46.5% | 0.69 | +100.1% |
| `alpha_3187_xauusd_4h_vwap_volume_dislocation_32_2_3_1_7_absorpti` | XAUUSD | 4h | long_only | +2.0% | +0.4% | 3.9% | 0.23 | 0.44 | -0.32 | -0.8% | 23 | 56.5% | 1.32 | +107.3% |
| `alpha_3188_xauusd_15m_gp_mul_min2_gt10_ret_16_vol_0_35_so` | XAUUSD | 15m | short_only | -54.6% | -27.4% | 54.7% | -6.48 | -7.88 | -4.66 | -19.8% | 1,625 | 21.2% | 0.40 | +60.3% |
| `alpha_3189_xauusd_4h_comp_asymmetric_liquidity_dip_in_ls` | XAUUSD | 4h | long_short | -27.2% | -6.2% | 36.0% | -0.81 | -0.72 | -0.98 | -14.2% | 124 | 41.9% | 0.61 | +107.3% |
| `alpha_3190_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_so` | XAUUSD | 1d | short_only | -61.4% | -14.7% | 67.6% | -0.92 | -0.79 | -1.17 | -39.7% | 45 | 40.0% | 0.32 | +100.1% |
| `alpha_3191_xauusd_5m_gp_diff4_max2_min2_ret_16_v_0_5_lo` | XAUUSD | 5m | long_only | -98.9% | -95.2% | 98.9% | -28.27 | -26.98 | -31.86 | -77.7% | 11,088 | 19.0% | 0.29 | +9.2% |
| `alpha_3192_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_so` | XAUUSD | 1d | short_only | +1.1% | +0.2% | 35.9% | 0.07 | -0.21 | 0.43 | +11.1% | 25 | 40.0% | 1.09 | +100.1% |
| `alpha_3193_xauusd_4h_hurst_variance_regime_3_72_0_12_1_6_ls` | XAUUSD | 4h | long_short | -65.3% | -19.1% | 65.4% | -1.77 | -1.49 | -2.30 | -43.3% | 1,083 | 40.5% | 0.67 | +107.3% |
| `alpha_3194_xauusd_1h_gp_ema20_min2_ret_32_sub_re_0_3_ls` | XAUUSD | 1h | long_short | +7.3% | +1.8% | 16.5% | 0.21 | -0.50 | 0.96 | +20.2% | 243 | 41.6% | 1.09 | +107.8% |
| `alpha_3195_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_so` | XAUUSD | 1d | short_only | -2.2% | -0.4% | 4.2% | -0.18 | -0.29 | 0.73 | +0.7% | 5 | 40.0% | 0.68 | +100.1% |
| `alpha_3196_xauusd_4h_kalman_efficiency_trend_18_3_0_25_3_30_so` | XAUUSD | 4h | short_only | +0.2% | +0.0% | 19.6% | 0.05 | -0.34 | 0.56 | +9.7% | 85 | 34.1% | 1.04 | +107.3% |
| `alpha_3197_xauusd_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | XAUUSD | 1d | long_only | -3.7% | -0.6% | 13.4% | -0.07 | 0.08 | -0.23 | -4.6% | 15 | 53.3% | 0.89 | +100.1% |
| `alpha_3198_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_ls` | XAUUSD | 4h | long_short | -36.4% | -8.7% | 52.4% | -0.52 | -0.19 | -1.07 | -28.4% | 403 | 52.4% | 0.85 | +107.3% |
| `alpha_3199_xauusd_30m_gp_sub_min2_neg_vsurge_36_v_0_5_lo` | XAUUSD | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +83.3% |
| `alpha_3200_xauusd_1d_kalman_efficiency_trend_12_8_0_25_3_30_so` | XAUUSD | 1d | short_only | +1.2% | +0.2% | 23.8% | 0.07 | -0.24 | 0.48 | +10.0% | 25 | 36.0% | 1.08 | +100.1% |
| `alpha_3201_xauusd_1d_hurst_variance_regime_6_48_0_12_1_6_lo` | XAUUSD | 1d | long_only | +1.9% | +0.3% | 25.2% | 0.08 | -0.02 | 0.20 | +3.3% | 76 | 51.3% | 1.08 | +100.1% |
| `alpha_3202_ethusdt_4h_gp_sub_ema20_volr_6_24_max2_0_5_lo` | ETHUSDT | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -63.7% |
| `alpha_3203_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_so` | ETHUSDT | 1d | short_only | -38.9% | -7.9% | 68.3% | -0.07 | -0.62 | 1.06 | +80.8% | 15 | 33.3% | 0.86 | +145.2% |
| `alpha_3204_ethusdt_4h_vwap_volume_dislocation_72_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +54.0% | +9.0% | 27.7% | 0.57 | 0.99 | -0.51 | -13.9% | 102 | 51.0% | 1.41 | -63.7% |
| `alpha_3205_ethusdt_30m_comp_kalman_eff_donchian_b_filter_so` | ETHUSDT | 30m | short_only | -15.1% | -5.3% | 47.9% | 0.01 | -0.02 | 0.08 | -2.4% | 513 | 36.6% | 1.00 | -38.7% |
| `alpha_3206_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | ETHUSDT | 1d | long_short | +186.3% | +19.2% | 63.0% | 0.63 | 0.28 | 1.40 | +152.8% | 48 | 52.1% | 1.97 | +145.2% |
| `alpha_3207_ethusdt_1h_kalman_efficiency_trend_18_5_0_55_3_30_so` | ETHUSDT | 1h | short_only | -19.6% | -5.3% | 45.4% | -0.03 | 0.04 | -0.15 | -13.3% | 229 | 32.8% | 0.98 | +14.1% |
| `alpha_3208_ethusdt_5m_gp_ema20_min2_max2_wick_12_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -42.5% |
| `alpha_3209_ethusdt_4h_asymmetric_semivariance_60_0_42_contrarian` | ETHUSDT | 4h | long_short | -96.0% | -47.5% | 96.7% | -0.88 | -0.63 | -1.50 | -74.9% | 93 | 54.8% | 0.54 | -63.7% |
| `alpha_3210_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_so` | ETHUSDT | 1h | short_only | -85.9% | -38.7% | 88.5% | -1.10 | -1.14 | -1.01 | -40.2% | 556 | 52.9% | 0.73 | +14.1% |
| `alpha_3211_ethusdt_1d_comp_hurst_vari_donchian_b_filter_so` | ETHUSDT | 1d | short_only | +42.4% | +6.1% | 21.8% | 0.44 | 0.13 | 0.88 | +37.2% | 16 | 37.5% | 2.39 | +145.2% |
| `alpha_3212_ethusdt_15m_gp_sub_ema20_wick_4_max2_gt_0_3_ls` | ETHUSDT | 15m | long_short | -99.6% | -89.1% | 99.6% | -5.18 | -4.93 | -5.84 | -82.1% | 4,470 | 48.0% | 0.62 | -56.8% |
| `alpha_3213_ethusdt_1d_hurst_variance_regime_8_48_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -93.7% | -36.9% | 98.2% | -0.56 | 0.04 | -1.97 | -89.1% | 177 | 40.1% | 0.74 | +145.2% |
| `alpha_3214_ethusdt_4h_comp_hurst_vari_donchian_b_filter_lo` | ETHUSDT | 4h | long_only | -25.0% | -5.6% | 42.3% | -0.14 | 0.13 | -0.85 | -25.7% | 192 | 34.9% | 0.94 | -63.7% |
| `alpha_3215_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_so` | ETHUSDT | 4h | short_only | -19.5% | -4.2% | 60.9% | 0.04 | 0.19 | -0.32 | -21.6% | 69 | 39.1% | 1.01 | -63.7% |
| `alpha_3216_ethusdt_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | ETHUSDT | 30m | long_only | +24.0% | +7.4% | 4.8% | 0.99 | 0.94 | 1.09 | +8.3% | 16 | 56.2% | 8.10 | -38.7% |
| `alpha_3217_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian` | ETHUSDT | 1d | short_only | -100.0% | -32.9% | 100.0% | 0.50 | 0.59 | 0.09 | -74.0% | 38 | 47.4% | 0.72 | +145.2% |
| `alpha_3218_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp` | ETHUSDT | 1h | long_short | -88.1% | -41.3% | 88.6% | -1.67 | -1.75 | -1.50 | -43.6% | 1,227 | 52.0% | 0.75 | +14.1% |
| `alpha_3219_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_so` | ETHUSDT | 4h | short_only | -76.4% | -25.1% | 89.7% | -0.41 | -0.70 | 0.31 | +6.4% | 202 | 59.9% | 0.84 | -63.7% |
| `alpha_3220_ethusdt_1h_comp_hurst_vari_donchian_b_filter_lo` | ETHUSDT | 1h | long_only | -26.5% | -7.4% | 39.1% | -0.30 | -0.19 | -0.56 | -14.1% | 492 | 33.3% | 0.91 | +14.1% |
| `alpha_3221_ethusdt_4h_hurst_variance_regime_6_72_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -80.5% | -27.9% | 82.9% | -0.85 | -1.08 | -0.32 | -21.0% | 519 | 36.0% | 0.75 | -63.7% |
| `alpha_3222_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_so` | ETHUSDT | 1d | short_only | -49.1% | -10.6% | 61.1% | -0.34 | -0.33 | -0.40 | -16.1% | 34 | 50.0% | 0.68 | +145.2% |
| `alpha_3223_ethusdt_1h_gp_add_min2_gt10_ret_16_vol_0_3_ls` | ETHUSDT | 1h | long_short | +21.7% | +5.0% | 9.2% | 0.64 | 0.55 | 0.83 | +11.2% | 90 | 56.7% | 1.53 | +14.1% |
| `alpha_3224_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_so` | ETHUSDT | 1h | short_only | -96.5% | -56.8% | 97.2% | -2.40 | -2.50 | -2.22 | -64.8% | 2,349 | 39.9% | 0.72 | +14.1% |
| `alpha_3225_ethusdt_30m_comp_kalman_eff_ibs_revers_dip_in_lo` | ETHUSDT | 30m | long_only | -86.3% | -48.4% | 87.8% | -2.55 | -2.15 | -3.58 | -54.0% | 1,942 | 50.9% | 0.72 | -38.7% |
| `alpha_3226_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +106.8% | +12.9% | 40.7% | 0.61 | 0.26 | 1.36 | +80.6% | 35 | 60.0% | 2.15 | +145.2% |
| `alpha_3227_ethusdt_5m_gp_mul_ema20_vsurge_20_sub_0_5_lo` | ETHUSDT | 5m | long_only | -21.3% | -15.0% | 27.0% | -0.99 | -0.97 | -1.04 | -8.3% | 414 | 32.4% | 0.81 | -42.5% |
| `alpha_3228_ethusdt_4h_kalman_efficiency_trend_40_3_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +59.9% | +9.9% | 53.1% | 0.44 | 0.16 | 1.16 | +69.6% | 70 | 40.0% | 1.38 | -63.7% |
| `alpha_3229_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 1d | short_only | -100.0% | -28.6% | 100.0% | 0.30 | 0.41 | -0.35 | -74.9% | 31 | 48.4% | 0.69 | +145.2% |
| `alpha_3230_ethusdt_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls` | ETHUSDT | 15m | long_short | -100.0% | -96.1% | 100.0% | -6.93 | -6.48 | -8.35 | -91.3% | 8,488 | 34.5% | 0.67 | -56.8% |
| `alpha_3231_ethusdt_4h_vwap_volume_dislocation_72_2_0_1_45_thrust` | ETHUSDT | 4h | long_only | +154.4% | +20.6% | 25.8% | 0.98 | 1.41 | -0.17 | -7.2% | 85 | 54.1% | 1.93 | -63.7% |
| `alpha_3232_ethusdt_1h_liquidity_sweep_reversal_24_0_38_6_lo` | ETHUSDT | 1h | long_only | -31.0% | -8.9% | 44.4% | -0.28 | 0.00 | -0.82 | -26.5% | 648 | 52.5% | 0.94 | +14.1% |
| `alpha_3233_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_so` | ETHUSDT | 1d | short_only | +6.6% | +1.1% | 49.4% | 0.18 | 0.13 | 0.27 | +5.3% | 10 | 50.0% | 1.40 | +145.2% |
| `alpha_3234_ethusdt_4h_asymmetric_semivariance_24_0_22_contrarian` | ETHUSDT | 4h | short_only | -77.9% | -26.1% | 90.3% | -0.30 | -0.41 | -0.00 | -16.9% | 176 | 54.5% | 0.86 | -63.7% |
| `alpha_3235_ethusdt_1d_hurst_variance_regime_8_48_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -90.9% | -33.0% | 96.2% | -0.56 | 0.04 | -1.85 | -86.2% | 149 | 39.6% | 0.75 | +145.2% |
| `alpha_3236_ethusdt_30m_gp_min2_neg_zs24_eff_8_sub_0_5_lo` | ETHUSDT | 30m | long_only | -18.0% | -6.4% | 24.4% | -0.52 | -0.53 | -0.51 | -5.1% | 340 | 51.5% | 0.87 | -38.7% |
| `alpha_3237_ethusdt_1h_kalman_efficiency_trend_18_8_0_55_3_30_ls` | ETHUSDT | 1h | long_short | -20.8% | -5.7% | 56.1% | 0.12 | 0.37 | -0.38 | -33.8% | 524 | 34.0% | 1.03 | +14.1% |
| `alpha_3238_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_so` | ETHUSDT | 30m | short_only | -39.6% | -15.4% | 44.4% | -0.41 | -0.26 | -0.83 | -21.2% | 699 | 37.2% | 0.92 | -38.7% |
| `alpha_3239_ethusdt_4h_liquidity_sweep_reversal_60_0_38_16_ls` | ETHUSDT | 4h | long_short | -84.9% | -31.6% | 88.1% | -0.62 | -0.59 | -0.69 | -44.2% | 186 | 55.9% | 0.76 | -63.7% |
| `alpha_3240_ethusdt_1h_comp_rsi_regime_donchian_b_filter_lo` | ETHUSDT | 1h | long_only | -26.8% | -7.5% | 55.9% | -0.05 | 0.05 | -0.31 | -17.5% | 506 | 30.2% | 1.00 | +14.1% |
| `alpha_3241_ethusdt_1d_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | ETHUSDT | 1d | long_short | -59.2% | -13.9% | 63.2% | -0.43 | -0.16 | -1.01 | -44.9% | 78 | 50.0% | 0.72 | +145.2% |
| `alpha_3242_ethusdt_4h_hurst_variance_regime_6_72_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -78.0% | -26.1% | 79.1% | -0.98 | -1.44 | -0.02 | -6.7% | 415 | 36.6% | 0.71 | -63.7% |
| `alpha_3243_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp` | ETHUSDT | 1h | short_only | -71.5% | -26.9% | 72.2% | -1.36 | -1.57 | -0.85 | -21.1% | 610 | 50.7% | 0.71 | +14.1% |
| `alpha_3244_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_so` | ETHUSDT | 1d | short_only | -28.3% | -5.4% | 78.3% | 0.17 | 0.24 | -0.23 | -14.4% | 28 | 46.4% | 0.88 | +145.2% |
| `alpha_3245_ethusdt_5m_gp_sub_ret_8_mul_gt05_volr_0_5_lo` | ETHUSDT | 5m | long_only | -88.4% | -76.8% | 88.7% | -5.52 | -5.39 | -5.84 | -53.8% | 2,197 | 26.7% | 0.61 | -42.5% |
| `alpha_3246_ethusdt_4h_comp_hurst_vari_donchian_b_filter_ls` | ETHUSDT | 4h | long_short | -70.3% | -21.6% | 76.4% | -0.60 | -0.52 | -0.84 | -31.7% | 344 | 34.0% | 0.80 | -63.7% |
| `alpha_3247_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_so` | ETHUSDT | 1h | short_only | -93.9% | -50.4% | 95.1% | -2.26 | -2.24 | -2.33 | -63.5% | 1,869 | 39.0% | 0.70 | +14.1% |
| `alpha_3248_ethusdt_1d_asymmetric_semivariance_60_0_42_contrarian` | ETHUSDT | 1d | long_only | +51.9% | +7.2% | 61.4% | 0.37 | 0.13 | 0.75 | +61.5% | 10 | 70.0% | 2.06 | +145.2% |
| `alpha_3249_ethusdt_15m_gp_sub_ema20_vsurge_20_max2_0_3_ls` | ETHUSDT | 15m | long_short | -99.7% | -90.2% | 99.7% | -5.85 | -5.73 | -6.43 | -77.4% | 4,595 | 47.8% | 0.62 | -56.8% |
| `alpha_3250_ethusdt_4h_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +56.0% | +9.3% | 17.8% | 0.67 | 0.88 | 0.12 | +1.0% | 62 | 58.1% | 1.68 | -63.7% |
| `alpha_3251_ethusdt_1h_kalman_efficiency_trend_28_3_0_25_3_30_ls` | ETHUSDT | 1h | long_short | -38.4% | -11.4% | 63.8% | -0.04 | 0.19 | -0.50 | -36.5% | 444 | 31.8% | 0.99 | +14.1% |
| `alpha_3252_ethusdt_1d_comp_rsi_regime_donchian_b_filter_so` | ETHUSDT | 1d | short_only | -24.0% | -4.5% | 69.1% | 0.03 | -0.32 | 0.70 | +41.9% | 25 | 32.0% | 1.06 | +145.2% |
| `alpha_3253_ethusdt_4h_asymmetric_semivariance_24_0_32_contrarian` | ETHUSDT | 4h | short_only | -76.9% | -25.4% | 89.2% | -0.35 | -0.37 | -0.29 | -30.3% | 163 | 65.0% | 0.84 | -63.7% |
| `alpha_3254_ethusdt_1h_liquidity_sweep_reversal_24_0_38_10_lo` | ETHUSDT | 1h | long_only | -43.8% | -13.4% | 57.7% | -0.37 | 0.04 | -1.15 | -39.8% | 567 | 53.6% | 0.91 | +14.1% |
| `alpha_3255_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | ETHUSDT | 1d | long_short | +272.7% | +24.5% | 32.3% | 0.89 | 0.46 | 1.80 | +156.1% | 31 | 74.2% | 4.24 | +145.2% |
| `alpha_3256_ethusdt_30m_gp_ema20_min2_fundz_21_sub_0_5_lo` | ETHUSDT | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -38.7% |
| `alpha_3257_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_so` | ETHUSDT | 4h | short_only | +25.4% | +4.6% | 57.8% | 0.31 | 0.17 | 0.65 | +29.9% | 109 | 36.7% | 1.22 | -63.7% |
| `alpha_3258_ethusdt_30m_comp_kalman_eff_ibs_revers_dip_in_ls` | ETHUSDT | 30m | long_short | -96.8% | -68.3% | 97.0% | -2.80 | -2.75 | -2.93 | -66.7% | 3,930 | 51.5% | 0.78 | -38.7% |
| `alpha_3259_ethusdt_1d_hurst_variance_regime_8_48_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -90.0% | -31.9% | 95.4% | -0.66 | -0.19 | -1.62 | -79.9% | 109 | 36.7% | 0.69 | +145.2% |
| `alpha_3260_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_so` | ETHUSDT | 1d | short_only | -15.4% | -2.8% | 43.6% | 0.05 | -0.04 | 0.17 | -2.5% | 9 | 44.4% | 0.98 | +145.2% |
| `alpha_3261_ethusdt_5m_gp_ema20_min2_ema20_ret_32_0_5_lo` | ETHUSDT | 5m | long_only | -2.0% | -1.4% | 4.9% | -0.48 | -0.52 | -0.36 | -0.4% | 21 | 38.1% | 0.72 | -42.5% |
| `alpha_3262_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_so` | ETHUSDT | 4h | short_only | -22.0% | -4.8% | 57.9% | -0.03 | 0.34 | -0.88 | -35.7% | 244 | 57.4% | 1.00 | -63.7% |
| `alpha_3263_ethusdt_4h_hurst_variance_regime_6_72_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -76.5% | -25.2% | 79.0% | -1.06 | -1.52 | -0.09 | -8.1% | 334 | 34.7% | 0.67 | -63.7% |
| `alpha_3264_ethusdt_1h_comp_heiken_ma_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -66.7% | -24.1% | 72.1% | -0.44 | -0.07 | -1.31 | -53.6% | 1,548 | 37.7% | 0.94 | +14.1% |
| `alpha_3265_ethusdt_15m_gp_sub_gt05_ret_4_max2_gt05_0_3_ls` | ETHUSDT | 15m | long_short | -100.0% | -97.2% | 100.0% | -9.25 | -9.12 | -9.64 | -91.8% | 7,799 | 28.8% | 0.59 | -56.8% |
| `alpha_3266_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 1d | short_only | -85.7% | -27.7% | 94.2% | -0.01 | 0.12 | -0.34 | -61.0% | 28 | 50.0% | 0.58 | +145.2% |
| `alpha_3267_ethusdt_4h_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 4h | long_only | +115.0% | +16.6% | 16.4% | 1.02 | 1.34 | 0.12 | +1.1% | 57 | 59.6% | 2.11 | -63.7% |
| `alpha_3268_ethusdt_1h_liquidity_sweep_reversal_24_0_38_16_lo` | ETHUSDT | 1h | long_only | -44.7% | -13.8% | 67.0% | -0.26 | 0.35 | -1.38 | -53.2% | 499 | 53.3% | 0.93 | +14.1% |
| `alpha_3269_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_so` | ETHUSDT | 30m | short_only | -41.9% | -16.5% | 51.9% | -0.45 | -0.48 | -0.35 | -11.1% | 842 | 37.5% | 0.92 | -38.7% |
| `alpha_3270_ethusdt_1h_kalman_efficiency_trend_28_3_0_4_3_30_ls` | ETHUSDT | 1h | long_short | -4.6% | -1.2% | 56.3% | 0.18 | 0.30 | -0.08 | -15.2% | 338 | 34.9% | 1.06 | +14.1% |
| `alpha_3271_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 4h | short_only | -81.8% | -28.9% | 90.2% | -0.49 | -0.59 | -0.25 | -27.2% | 148 | 62.2% | 0.78 | -63.7% |
| `alpha_3272_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +78.2% | +10.1% | 19.0% | 0.59 | 0.48 | 0.83 | +30.1% | 21 | 61.9% | 2.65 | +145.2% |
| `alpha_3273_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_so` | ETHUSDT | 1d | short_only | -59.0% | -13.8% | 97.7% | 0.44 | 0.54 | -0.46 | -30.1% | 20 | 50.0% | 0.51 | +145.2% |
| `alpha_3274_ethusdt_30m_gp_max2_add_ret_16_wick_1_g_0_5_lo` | ETHUSDT | 30m | long_only | -75.3% | -37.2% | 76.6% | -1.15 | -0.98 | -1.60 | -39.8% | 2,017 | 40.5% | 0.85 | -38.7% |
| `alpha_3275_ethusdt_1d_hurst_variance_regime_8_72_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -93.8% | -37.1% | 94.9% | -0.70 | -0.38 | -1.40 | -78.7% | 136 | 42.6% | 0.67 | +145.2% |
| `alpha_3276_ethusdt_4h_comp_rsi_regime_donchian_b_filter_lo` | ETHUSDT | 4h | long_only | +16.0% | +3.0% | 48.2% | 0.26 | 0.17 | 0.49 | +17.9% | 159 | 28.3% | 1.17 | -63.7% |
| `alpha_3277_ethusdt_1h_gp_ema20_max2_add_volr_6_24_0_3_ls` | ETHUSDT | 1h | long_short | +3.3% | +0.8% | 60.1% | 0.24 | 0.88 | -1.11 | -53.5% | 530 | 52.6% | 1.06 | +14.1% |
| `alpha_3278_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_so` | ETHUSDT | 4h | short_only | +51.7% | +8.7% | 55.6% | 0.41 | 0.22 | 0.86 | +45.5% | 89 | 39.3% | 1.34 | -63.7% |
| `alpha_3279_ethusdt_5m_gp_min2_min2_neg_fundz_21_v_0_5_lo` | ETHUSDT | 5m | long_only | -7.9% | -5.5% | 8.9% | -2.49 | -2.13 | -3.32 | -3.3% | 31 | 19.4% | 0.18 | -42.5% |
| `alpha_3280_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_so` | ETHUSDT | 1d | short_only | -31.6% | -6.1% | 75.3% | -0.01 | -0.50 | 1.08 | +80.5% | 15 | 40.0% | 0.94 | +145.2% |
| `alpha_3281_ethusdt_4h_hurst_variance_regime_6_96_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -87.7% | -34.2% | 88.3% | -1.14 | -1.26 | -0.83 | -36.1% | 487 | 38.8% | 0.69 | -63.7% |
| `alpha_3282_nasdaq_1d_gp_mul_ema20_wick_12_sub_ta_0_35_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_3283_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_so` | NASDAQ | 4h | short_only | +0.2% | +0.3% | 15.7% | 0.09 | -1.84 | 2.91 | +11.1% | 28 | 42.9% | 1.04 | +7.0% |
| `alpha_3284_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_so` | NASDAQ | 1d | short_only | -4.3% | -6.2% | 7.4% | -0.71 | -1.43 | 0.50 | +1.0% | 3 | 33.3% | 0.28 | +7.2% |
| `alpha_3285_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 4h | long_short | +0.7% | +1.0% | 9.7% | 0.14 | 1.12 | -1.23 | -5.0% | 50 | 46.0% | 1.05 | +7.0% |
| `alpha_3286_nasdaq_30m_comp_kalman_eff_impulse_ef_agree_so` | NASDAQ | 30m | short_only | -18.8% | -26.3% | 20.9% | -2.73 | -4.41 | 0.07 | +0.0% | 151 | 31.1% | 0.58 | +6.9% |
| `alpha_3287_nasdaq_1h_kalman_efficiency_trend_28_5_0_4_3_30_ls` | NASDAQ | 1h | long_short | -15.4% | -21.7% | 22.2% | -1.33 | -0.74 | -2.75 | -9.3% | 83 | 31.3% | 0.67 | +6.9% |
| `alpha_3288_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian` | NASDAQ | 4h | short_only | -5.1% | -7.4% | 15.5% | -0.34 | -2.04 | 2.29 | +10.8% | 27 | 55.6% | 0.82 | +7.0% |
| `alpha_3289_nasdaq_30m_gp_ema20_min2_mul_fundz_42_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_3290_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_ls` | NASDAQ | 1h | long_short | -24.9% | -34.3% | 28.8% | -2.58 | -4.80 | -0.15 | -1.2% | 249 | 37.8% | 0.64 | +6.9% |
| `alpha_3291_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -1.7% | -2.5% | 8.3% | -0.11 | -0.96 | 0.71 | +2.7% | 3 | 66.7% | 0.63 | +7.2% |
| `alpha_3292_nasdaq_4h_comp_asymmetric_ibs_revers_dip_in_lo` | NASDAQ | 4h | long_only | +4.3% | +6.4% | 5.3% | 0.97 | 1.69 | 0.41 | +0.8% | 58 | 53.5% | 1.41 | +7.0% |
| `alpha_3293_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_so` | NASDAQ | 1d | short_only | +9.7% | +14.6% | 6.9% | 0.98 | 0.00 | 1.80 | +9.7% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3294_nasdaq_15m_gp_sub_ema20_ret_4_min2_add_0_3_ls` | NASDAQ | 15m | long_short | -35.0% | -46.8% | 35.8% | -4.39 | -3.62 | -6.04 | -17.4% | 418 | 33.2% | 0.58 | +7.0% |
| `alpha_3295_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_ls` | NASDAQ | 1h | long_short | -65.0% | -78.6% | 66.0% | -9.33 | -8.17 | -11.94 | -35.8% | 792 | 31.6% | 0.43 | +6.9% |
| `alpha_3296_nasdaq_5m_gp_sub_vsurge_12_min2_gt05_0_5_lo` | NASDAQ | 5m | long_only | -99.6% | -100.0% | 99.6% | -52.92 | -54.36 | -50.34 | -79.9% | 5,678 | 7.5% | 0.09 | +6.9% |
| `alpha_3297_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_so` | NASDAQ | 1d | short_only | +3.7% | +5.5% | 2.2% | 1.05 | 0.00 | 1.91 | +3.7% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3298_nasdaq_4h_hurst_variance_regime_6_48_0_2_2_0_lo` | NASDAQ | 4h | long_only | -17.3% | -24.3% | 20.0% | -2.39 | -2.05 | -3.05 | -9.4% | 67 | 32.8% | 0.37 | +7.0% |
| `alpha_3299_nasdaq_1h_comp_asymmetric_vwap_volum_dip_in_so` | NASDAQ | 1h | short_only | -7.0% | -10.2% | 7.0% | -3.05 | -4.01 | -1.01 | -0.8% | 15 | 6.7% | 0.10 | +6.9% |
| `alpha_3300_nasdaq_4h_kalman_efficiency_trend_40_5_0_4_3_30_ls` | NASDAQ | 4h | long_short | -8.9% | -12.8% | 22.6% | -0.65 | -0.49 | -0.93 | -5.1% | 18 | 27.8% | 0.72 | +7.0% |
| `alpha_3301_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1h | long_short | -14.9% | -21.1% | 17.9% | -1.85 | -2.01 | -1.64 | -5.2% | 151 | 50.3% | 0.69 | +6.9% |
| `alpha_3302_nasdaq_1d_comp_heiken_ma_donchian_b_filter_so` | NASDAQ | 1d | short_only | +4.3% | +6.4% | 6.9% | 0.48 | -0.29 | 1.18 | +5.6% | 2 | 50.0% | 4.52 | +7.2% |
| `alpha_3303_nasdaq_4h_gp_sub_ema20_ret_4_max2_gt0_0_5_lo` | NASDAQ | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.0% |
| `alpha_3304_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian` | NASDAQ | 4h | short_only | -8.0% | -11.6% | 14.2% | -0.62 | -1.95 | 1.37 | +6.0% | 24 | 58.3% | 0.71 | +7.0% |
| `alpha_3305_nasdaq_1h_gp_max2_min2_gt10_ret_16_ta_0_3_ls` | NASDAQ | 1h | long_short | -17.3% | -24.4% | 21.8% | -2.18 | -1.61 | -3.19 | -10.2% | 182 | 34.6% | 0.60 | +6.9% |
| `alpha_3306_nasdaq_30m_comp_hurst_vari_vwap_volum_filter_lo` | NASDAQ | 30m | long_only | -8.3% | -11.9% | 9.3% | -3.45 | -3.23 | -3.93 | -3.5% | 92 | 30.4% | 0.44 | +6.9% |
| `alpha_3307_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_so` | NASDAQ | 1d | short_only | -0.0% | -0.0% | 3.0% | 0.02 | 0.31 | -0.65 | -0.6% | 2 | 50.0% | 0.98 | +7.2% |
| `alpha_3308_nasdaq_1h_liquidity_sweep_reversal_24_0_38_10_ls` | NASDAQ | 1h | long_short | -20.6% | -28.8% | 28.9% | -1.78 | -3.86 | 1.22 | +5.4% | 218 | 44.0% | 0.74 | +6.9% |
| `alpha_3309_nasdaq_4h_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 4h | long_only | +4.3% | +6.3% | 2.3% | 1.26 | 1.37 | 0.98 | +0.8% | 8 | 62.5% | 2.80 | +7.0% |
| `alpha_3310_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_so` | NASDAQ | 1d | short_only | +2.5% | +3.7% | 8.0% | 0.32 | 0.00 | 0.58 | +2.5% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3311_nasdaq_5m_gp_sub_min2_neg_wick_4_volr_0_5_lo` | NASDAQ | 5m | long_only | -83.7% | -93.0% | 83.8% | -23.25 | -26.26 | -19.29 | -43.2% | 1,886 | 13.0% | 0.13 | +6.9% |
| `alpha_3312_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -6.7% | -9.7% | 10.2% | -0.63 | -0.96 | -0.45 | -2.6% | 3 | 33.3% | 0.17 | +7.2% |
| `alpha_3313_nasdaq_15m_gp_sub_min2_neg_ret_4_volr_0_3_ls` | NASDAQ | 15m | long_short | -77.1% | -88.5% | 77.6% | -15.33 | -16.38 | -13.29 | -34.3% | 1,538 | 30.6% | 0.36 | +7.0% |
| `alpha_3314_nasdaq_4h_liquidity_sweep_reversal_60_0_38_10_lo` | NASDAQ | 4h | long_only | -7.2% | -10.4% | 9.1% | -1.14 | 0.27 | -3.13 | -7.9% | 14 | 35.7% | 0.36 | +7.0% |
| `alpha_3315_nasdaq_1h_kalman_efficiency_trend_28_5_0_55_3_30_ls` | NASDAQ | 1h | long_short | -15.5% | -21.9% | 21.2% | -1.52 | -0.61 | -3.52 | -11.2% | 73 | 28.8% | 0.62 | +6.9% |
| `alpha_3316_nasdaq_4h_hurst_variance_regime_6_72_0_12_1_6_lo` | NASDAQ | 4h | long_only | -21.6% | -30.0% | 23.3% | -2.55 | -1.94 | -3.65 | -12.2% | 81 | 40.7% | 0.45 | +7.0% |
| `alpha_3317_nasdaq_30m_comp_hurst_vari_vwap_volum_filter_ls` | NASDAQ | 30m | long_short | -18.6% | -26.1% | 18.9% | -4.28 | -4.98 | -3.40 | -6.1% | 173 | 27.2% | 0.41 | +6.9% |
| `alpha_3318_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian` | NASDAQ | 4h | short_only | -10.0% | -14.3% | 14.7% | -0.89 | -2.46 | 1.01 | +4.2% | 22 | 54.5% | 0.61 | +7.0% |
| `alpha_3319_nasdaq_30m_gp_ema20_min2_eff_8_sub_ret_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_3320_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 1h | long_short | +2.1% | +3.1% | 2.7% | 0.64 | 1.99 | -1.74 | -2.1% | 38 | 50.0% | 1.31 | +6.9% |
| `alpha_3321_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_so` | NASDAQ | 1d | short_only | -5.5% | -8.0% | 9.2% | -0.45 | -1.45 | 0.56 | +2.1% | 9 | 33.3% | 0.49 | +7.2% |
| `alpha_3322_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_so` | NASDAQ | 1h | short_only | -40.8% | -53.6% | 42.6% | -6.25 | -7.56 | -4.89 | -15.4% | 421 | 31.4% | 0.43 | +6.9% |
| `alpha_3323_nasdaq_4h_kalman_efficiency_trend_40_5_0_55_3_30_ls` | NASDAQ | 4h | long_short | -2.6% | -3.9% | 17.0% | -0.15 | 0.58 | -1.13 | -5.7% | 14 | 35.7% | 0.92 | +7.0% |
| `alpha_3324_nasdaq_1h_liquidity_sweep_reversal_24_0_38_16_ls` | NASDAQ | 1h | long_short | -19.4% | -27.1% | 31.0% | -1.54 | -3.80 | 1.71 | +8.4% | 182 | 47.2% | 0.76 | +6.9% |
| `alpha_3325_nasdaq_5m_gp_sub_gt05_ret_32_mul_gt05_0_5_lo` | NASDAQ | 5m | long_only | -91.9% | -97.5% | 92.1% | -25.75 | -26.17 | -24.92 | -50.7% | 2,531 | 9.9% | 0.20 | +6.9% |
| `alpha_3326_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_so` | NASDAQ | 1d | short_only | +0.6% | +0.9% | 2.2% | 0.25 | 0.31 | -1.58 | -0.0% | 2 | 50.0% | 4.52 | +7.2% |
| `alpha_3327_nasdaq_1h_comp_heiken_ma_vwap_volum_filter_lo` | NASDAQ | 1h | long_only | -13.1% | -18.6% | 19.3% | -1.91 | -0.92 | -4.13 | -8.9% | 138 | 32.6% | 0.69 | +6.9% |
| `alpha_3328_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | short_only | +3.5% | +5.1% | 4.3% | 0.55 | -0.21 | 1.38 | +4.2% | 2 | 50.0% | 5.70 | +7.2% |
| `alpha_3329_nasdaq_15m_gp_sub_min2_neg_eff_16_volr_0_3_ls` | NASDAQ | 15m | long_short | -75.5% | -87.3% | 76.2% | -14.06 | -16.04 | -11.01 | -32.9% | 1,384 | 30.7% | 0.32 | +7.0% |
| `alpha_3330_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian` | NASDAQ | 4h | short_only | -3.7% | -5.4% | 13.5% | -0.20 | -1.15 | 1.23 | +5.7% | 21 | 57.1% | 0.89 | +7.0% |
| `alpha_3331_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_so` | NASDAQ | 1d | short_only | +3.7% | +5.4% | 10.6% | 0.40 | -1.74 | 1.93 | +10.7% | 2 | 50.0% | 1.68 | +7.2% |
| `alpha_3332_nasdaq_4h_liquidity_sweep_reversal_60_0_38_16_lo` | NASDAQ | 4h | long_only | -7.9% | -11.4% | 14.4% | -0.84 | 0.81 | -2.49 | -10.5% | 13 | 46.1% | 0.44 | +7.0% |
| `alpha_3333_nasdaq_30m_comp_kalman_eff_ibs_revers_dip_in_lo` | NASDAQ | 30m | long_only | -40.4% | -53.2% | 41.0% | -8.58 | -9.24 | -7.43 | -14.3% | 610 | 33.1% | 0.35 | +6.9% |
| `alpha_3334_nasdaq_1h_kalman_efficiency_trend_28_8_0_25_3_30_ls` | NASDAQ | 1h | long_short | -7.5% | -10.8% | 18.0% | -0.48 | 0.24 | -1.87 | -8.7% | 94 | 34.0% | 0.86 | +6.9% |
| `alpha_3335_nasdaq_4h_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +1.0% | +1.5% | 1.1% | 0.72 | 0.56 | 2.05 | +0.4% | 5 | 80.0% | 3.85 | +7.0% |
| `alpha_3336_nasdaq_30m_gp_min2_diff4_zs24_fundz_9_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_3337_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_so` | NASDAQ | 1h | short_only | -36.3% | -48.3% | 38.0% | -5.71 | -6.61 | -4.87 | -14.4% | 342 | 33.0% | 0.43 | +6.9% |
| `alpha_3338_nasdaq_4h_comp_rsi_regime_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -3.8% | -5.6% | 15.4% | -0.18 | 0.90 | -1.81 | -10.0% | 43 | 41.9% | 0.93 | +7.0% |
| `alpha_3339_nasdaq_1d_gp_min2_diff4_ret_32_ema20_0_3_ls` | NASDAQ | 1d | long_short | -12.1% | -17.3% | 15.5% | -1.15 | -1.42 | -0.90 | -4.2% | 10 | 40.0% | 0.29 | +7.2% |
| `alpha_3340_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 1h | long_short | +3.5% | +5.2% | 3.1% | 0.99 | 1.78 | -0.30 | -0.4% | 38 | 57.9% | 1.51 | +6.9% |
| `alpha_3341_nasdaq_4h_hurst_variance_regime_6_72_0_16_1_8_lo` | NASDAQ | 4h | long_only | -17.1% | -24.0% | 18.0% | -2.24 | -1.50 | -3.63 | -10.2% | 71 | 36.6% | 0.46 | +7.0% |
| `alpha_3342_nasdaq_1h_liquidity_sweep_reversal_16_0_38_6_so` | NASDAQ | 1h | short_only | -14.9% | -21.1% | 18.2% | -1.93 | -3.54 | 0.65 | +1.8% | 159 | 38.4% | 0.68 | +6.9% |
| `alpha_3343_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_so` | NASDAQ | 1d | short_only | +9.7% | +14.6% | 6.9% | 0.98 | 0.00 | 1.80 | +9.7% | 1 | 100.0% | 999.00 | +7.2% |
| `alpha_3344_nasdaq_5m_gp_diff4_add_neg_ret_32_tan_0_5_lo` | NASDAQ | 5m | long_only | -49.3% | -63.1% | 49.6% | -16.21 | -18.04 | -12.97 | -17.0% | 695 | 14.7% | 0.14 | +6.9% |
| `alpha_3345_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian` | NASDAQ | 4h | short_only | -0.7% | -1.0% | 13.6% | 0.04 | -1.00 | 1.45 | +6.9% | 15 | 60.0% | 1.02 | +7.0% |
| `alpha_3346_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +7.2% |
| `alpha_3347_nasdaq_15m_gp_min2_diff4_wick_4_ema20_0_3_ls` | NASDAQ | 15m | long_short | -74.9% | -86.9% | 75.4% | -17.88 | -23.96 | -11.55 | -31.0% | 1,407 | 18.5% | 0.25 | +7.0% |
| `alpha_3348_nasdaq_4h_kalman_efficiency_trend_40_8_0_25_3_30_ls` | NASDAQ | 4h | long_short | -5.7% | -8.3% | 19.8% | -0.31 | -0.05 | -0.70 | -4.6% | 23 | 26.1% | 0.83 | +7.0% |
| `alpha_3349_nasdaq_30m_comp_hurst_vari_vwap_volum_dip_in_lo` | NASDAQ | 30m | long_only | -0.3% | -0.5% | 10.0% | -0.01 | 0.50 | -0.69 | -2.0% | 97 | 49.5% | 1.00 | +6.9% |
| `alpha_3350_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_so` | NASDAQ | 1d | short_only | -3.5% | -5.0% | 7.4% | -0.55 | -0.11 | -2.02 | -2.8% | 6 | 33.3% | 0.52 | +7.2% |
| `alpha_3351_nasdaq_4h_liquidity_sweep_reversal_40_0_28_16_ls` | NASDAQ | 4h | long_short | -27.0% | -36.9% | 30.6% | -2.25 | -2.79 | -1.70 | -9.6% | 36 | 47.2% | 0.38 | +7.0% |
| `alpha_3352_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust` | NASDAQ | 1d | short_only | -3.9% | -5.7% | 9.3% | -0.41 | -1.47 | 0.58 | +1.9% | 2 | 50.0% | 0.33 | +7.2% |
| `alpha_3353_nasdaq_1h_comp_kalman_eff_ibs_revers_dip_in_lo` | NASDAQ | 1h | long_only | -18.2% | -25.5% | 18.9% | -3.67 | -3.65 | -3.95 | -8.2% | 280 | 38.9% | 0.55 | +6.9% |
| `alpha_3354_nasdaq_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +6.9% |
| `alpha_3355_nasdaq_1h_kalman_efficiency_trend_28_8_0_4_3_30_ls` | NASDAQ | 1h | long_short | -12.0% | -17.1% | 20.6% | -0.88 | -0.08 | -2.40 | -10.7% | 84 | 35.7% | 0.76 | +6.9% |
| `alpha_3356_nasdaq_4h_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 4h | long_only | +0.7% | +1.1% | 1.5% | 0.45 | 0.45 | 0.61 | +0.2% | 5 | 60.0% | 1.83 | +7.0% |
| `alpha_3357_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_ls` | NASDAQ | 1h | long_short | -24.9% | -34.3% | 28.1% | -2.74 | -4.66 | -0.25 | -1.4% | 216 | 43.1% | 0.61 | +6.9% |
| `alpha_3358_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian` | NASDAQ | 4h | short_only | -2.4% | -3.4% | 13.4% | -0.11 | -1.27 | 1.46 | +6.7% | 12 | 58.3% | 0.91 | +7.0% |
| `alpha_3359_nasdaq_5m_gp_ema20_ltm05_add_ret_32_v_0_5_lo` | NASDAQ | 5m | long_only | -23.7% | -32.8% | 23.7% | -3.75 | -3.07 | -5.08 | -12.3% | 408 | 40.0% | 0.56 | +6.9% |
| `alpha_3360_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_so` | NASDAQ | 1h | short_only | -29.2% | -39.7% | 31.5% | -5.40 | -6.09 | -4.91 | -12.1% | 280 | 31.4% | 0.44 | +6.9% |
| `alpha_3361_nasdaq_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | NASDAQ | 15m | long_short | -32.6% | -44.0% | 33.5% | -4.48 | -7.38 | -0.45 | -1.8% | 318 | 20.8% | 0.46 | +7.0% |
| `alpha_3362_xauusd_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | XAUUSD | 1d | long_only | +2.9% | +0.5% | 13.2% | 0.10 | -0.17 | 0.36 | +6.4% | 14 | 57.1% | 1.25 | +100.1% |
| `alpha_3363_xauusd_4h_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | XAUUSD | 4h | long_only | -0.3% | -0.1% | 0.9% | -0.15 | -0.53 | 1.40 | +0.6% | 4 | 75.0% | 0.65 | +107.3% |
| `alpha_3364_xauusd_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls` | XAUUSD | 1d | long_short | +19.0% | +2.9% | 36.8% | 0.26 | -0.32 | 1.00 | +45.6% | 34 | 38.2% | 1.42 | +100.1% |
| `alpha_3365_xauusd_4h_comp_asymmetric_vwap_volum_dip_in_so` | XAUUSD | 4h | short_only | -4.0% | -0.8% | 10.7% | -0.35 | -0.81 | 0.13 | +0.6% | 20 | 40.0% | 0.67 | +107.3% |
| `alpha_3366_xauusd_1d_asymmetric_semivariance_60_0_32_momentum_lo` | XAUUSD | 1d | long_only | +32.7% | +4.8% | 21.0% | 0.42 | 0.60 | 0.34 | +9.4% | 14 | 57.1% | 2.51 | +100.1% |
| `alpha_3367_xauusd_4h_kalman_efficiency_trend_18_3_0_55_3_30_ls` | XAUUSD | 4h | long_short | +23.9% | +4.4% | 19.3% | 0.40 | -0.00 | 0.97 | +26.2% | 123 | 39.0% | 1.32 | +107.3% |
| `alpha_3368_xauusd_30m_gp_ema20_mul_gt05_wick_1_re_0_5_lo` | XAUUSD | 30m | long_only | -0.0% | -0.0% | 0.3% | -0.11 | -0.13 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +83.3% |
| `alpha_3369_xauusd_1d_hurst_variance_regime_6_48_0_16_1_8_lo` | XAUUSD | 1d | long_only | -2.9% | -0.5% | 19.7% | -0.02 | -0.23 | 0.23 | +3.8% | 68 | 51.5% | 0.98 | +100.1% |
| `alpha_3370_xauusd_1h_comp_kalman_eff_vwap_volum_filter_ls` | XAUUSD | 1h | long_short | -33.6% | -9.7% | 35.3% | -0.85 | -1.76 | 0.06 | -0.5% | 998 | 39.4% | 0.85 | +107.8% |
| `alpha_3371_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_so` | XAUUSD | 4h | short_only | -44.5% | -11.1% | 50.8% | -0.83 | -0.64 | -1.17 | -27.8% | 195 | 48.7% | 0.65 | +107.3% |
| `alpha_3372_xauusd_1h_gp_min2_diff4_ret_4_ema20_w_0_3_ls` | XAUUSD | 1h | long_short | -88.2% | -41.4% | 89.0% | -3.76 | -5.91 | -1.07 | -22.9% | 3,803 | 34.2% | 0.65 | +107.8% |
| `alpha_3373_xauusd_1d_comp_kalman_eff_donchian_b_filter_so` | XAUUSD | 1d | short_only | +9.1% | +1.5% | 17.1% | 0.23 | -0.39 | 1.05 | +21.5% | 16 | 43.8% | 1.48 | +100.1% |
| `alpha_3374_xauusd_4h_vwap_volume_dislocation_32_2_3_1_7_absorpti` | XAUUSD | 4h | long_only | +3.0% | +0.6% | 2.6% | 0.28 | 0.33 | 0.17 | +0.5% | 23 | 56.5% | 1.44 | +107.3% |
| `alpha_3375_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_so` | XAUUSD | 1d | short_only | -26.6% | -5.0% | 46.5% | -0.42 | -0.44 | -0.42 | -12.3% | 67 | 49.2% | 0.59 | +100.1% |
| `alpha_3376_xauusd_5m_gp_sub_ema20_ema20_ret_4_mi_0_5_lo` | XAUUSD | 5m | long_only | -0.0% | -0.0% | 1.4% | -0.02 | -0.05 | 0.14 | +0.0% | 43 | 27.9% | 0.99 | +9.2% |
| `alpha_3377_xauusd_4h_hurst_variance_regime_3_72_0_2_2_0_lo` | XAUUSD | 4h | long_only | -22.5% | -5.0% | 26.5% | -0.80 | -1.02 | -0.68 | -9.5% | 260 | 37.3% | 0.68 | +107.3% |
| `alpha_3378_xauusd_15m_gp_mul_ema20_volr_6_24_sub_0_3_ls` | XAUUSD | 15m | long_short | -7.3% | -3.0% | 10.0% | -1.10 | -0.57 | -1.85 | -5.4% | 84 | 23.8% | 0.46 | +60.3% |
| `alpha_3379_xauusd_1d_asymmetric_semivariance_36_0_32_momentum_so` | XAUUSD | 1d | short_only | -8.8% | -1.5% | 33.8% | -0.10 | -0.45 | 0.38 | +7.9% | 20 | 40.0% | 0.79 | +100.1% |
| `alpha_3380_xauusd_4h_kalman_efficiency_trend_18_5_0_25_3_30_ls` | XAUUSD | 4h | long_short | +31.0% | +5.5% | 20.4% | 0.41 | 0.31 | 0.59 | +17.3% | 209 | 39.7% | 1.23 | +107.3% |
| `alpha_3381_xauusd_1d_vwap_volume_dislocation_72_1_6_1_25_thrust` | XAUUSD | 1d | long_only | +31.0% | +4.6% | 19.6% | 0.52 | 0.57 | 0.54 | +12.3% | 39 | 61.5% | 2.06 | +100.1% |
| `alpha_3382_xauusd_1h_comp_kalman_eff_vwap_volum_filter_so` | XAUUSD | 1h | short_only | -26.4% | -7.4% | 30.5% | -0.91 | -2.10 | -0.04 | -1.5% | 446 | 38.3% | 0.76 | +107.8% |
| `alpha_3383_xauusd_1d_kalman_efficiency_trend_28_8_0_4_3_30_ls` | XAUUSD | 1d | long_short | +21.9% | +3.4% | 34.6% | 0.28 | -0.39 | 1.14 | +53.1% | 31 | 29.0% | 1.49 | +100.1% |
| `alpha_3384_xauusd_4h_liquidity_sweep_reversal_24_0_28_6_so` | XAUUSD | 4h | short_only | -26.0% | -5.9% | 36.4% | -0.64 | -0.47 | -0.95 | -14.8% | 256 | 44.9% | 0.74 | +107.3% |
| `alpha_3385_xauusd_30m_gp_ema20_min2_mul_ret_8_vsu_0_5_lo` | XAUUSD | 30m | long_only | +8.5% | +2.7% | 3.9% | 1.01 | 1.59 | 0.03 | +0.0% | 51 | 51.0% | 2.01 | +83.3% |
| `alpha_3386_xauusd_1d_hurst_variance_regime_6_48_0_2_2_0_lo` | XAUUSD | 1d | long_only | +2.5% | +0.4% | 16.2% | 0.09 | 0.01 | 0.19 | +2.8% | 54 | 61.1% | 1.10 | +100.1% |
| `alpha_3387_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | XAUUSD | 4h | long_short | -7.8% | -1.6% | 11.2% | -0.31 | -0.38 | -0.42 | -5.8% | 39 | 53.9% | 0.55 | +107.3% |
| `alpha_3388_xauusd_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls` | XAUUSD | 15m | long_short | -66.7% | -36.0% | 67.3% | -4.49 | -5.78 | -2.20 | -17.3% | 2,645 | 40.3% | 0.65 | +60.3% |
| `alpha_3389_xauusd_4h_comp_kalman_eff_donchian_b_filter_so` | XAUUSD | 4h | short_only | -3.8% | -0.8% | 22.7% | -0.04 | -0.37 | 0.37 | +6.2% | 91 | 37.4% | 0.97 | +107.3% |
| `alpha_3390_ethusdt_4h_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | ETHUSDT | 4h | long_only | +25.7% | +4.7% | 6.2% | 0.66 | 0.55 | 0.90 | +10.8% | 3 | 100.0% | 999.00 | -63.7% |
| `alpha_3391_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_so` | ETHUSDT | 1d | short_only | -41.8% | -8.6% | 67.8% | -0.08 | -0.60 | 1.00 | +74.3% | 13 | 30.8% | 0.78 | +145.2% |
| `alpha_3392_ethusdt_4h_comp_kalman_eff_donchian_b_filter_so` | ETHUSDT | 4h | short_only | +50.9% | +8.6% | 48.1% | 0.41 | 0.29 | 0.67 | +31.3% | 101 | 39.6% | 1.29 | -63.7% |
| `alpha_3393_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust` | ETHUSDT | 1d | long_short | +69.3% | +9.2% | 29.7% | 0.50 | 0.12 | 1.41 | +67.5% | 18 | 66.7% | 2.27 | +145.2% |
| `alpha_3394_ethusdt_5m_gp_ema20_min2_mul_fundz_42_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -42.5% |
| `alpha_3395_ethusdt_1h_liquidity_sweep_reversal_24_0_38_6_so` | ETHUSDT | 1h | short_only | -85.0% | -37.8% | 85.9% | -1.71 | -1.79 | -1.49 | -35.5% | 699 | 50.2% | 0.65 | +14.1% |
| `alpha_3396_ethusdt_30m_comp_hurst_vari_donchian_b_filter_lo` | ETHUSDT | 30m | long_only | -66.2% | -30.3% | 66.5% | -1.66 | -1.95 | -0.89 | -15.4% | 741 | 28.6% | 0.70 | -38.7% |
| `alpha_3397_ethusdt_4h_kalman_efficiency_trend_18_5_0_55_3_30_so` | ETHUSDT | 4h | short_only | +81.7% | +12.7% | 54.7% | 0.51 | 0.45 | 0.66 | +28.9% | 79 | 36.7% | 1.48 | -63.7% |
| `alpha_3398_ethusdt_1d_gp_sub_ema20_ret_32_min2_gt_0_3_ls` | ETHUSDT | 1d | long_short | +39.9% | +5.8% | 68.2% | 0.35 | 0.17 | 0.79 | +59.0% | 26 | 46.1% | 1.51 | +145.2% |
| `alpha_3399_ethusdt_4h_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 4h | long_only | -53.8% | -14.3% | 72.0% | -0.04 | 0.29 | -0.80 | -56.6% | 135 | 62.2% | 0.99 | -63.7% |
| `alpha_3400_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 4h | long_short | +155.2% | +20.6% | 32.4% | 0.76 | 0.52 | 1.31 | +71.5% | 298 | 46.3% | 1.32 | -63.7% |
| `alpha_3401_ethusdt_1d_hurst_variance_regime_8_72_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -84.4% | -26.7% | 87.7% | -0.50 | -0.24 | -1.01 | -66.4% | 118 | 42.4% | 0.72 | +145.2% |
| `alpha_3402_ethusdt_1h_kalman_efficiency_trend_18_8_0_25_3_30_so` | ETHUSDT | 1h | short_only | -38.9% | -11.6% | 55.0% | -0.15 | -0.35 | 0.25 | +2.3% | 342 | 31.9% | 0.95 | +14.1% |
| `alpha_3403_ethusdt_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | ETHUSDT | 30m | long_only | -23.8% | -8.6% | 26.8% | -1.34 | -1.07 | -1.93 | -11.5% | 144 | 41.7% | 0.51 | -38.7% |
| `alpha_3404_ethusdt_1h_comp_asymmetric_liquidity_dip_in_so` | ETHUSDT | 1h | short_only | -43.5% | -13.3% | 51.5% | -0.61 | -0.84 | -0.01 | -2.1% | 254 | 47.2% | 0.80 | +14.1% |
| `alpha_3405_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 1d | short_only | -100.0% | -31.7% | 100.0% | 0.37 | 0.48 | -0.49 | -71.6% | 24 | 50.0% | 0.40 | +145.2% |
| `alpha_3406_ethusdt_15m_gp_sub_ema20_ret_4_min2_gt0_0_3_ls` | ETHUSDT | 15m | long_short | +1.5% | +0.6% | 26.2% | 0.16 | 0.43 | -0.66 | -12.3% | 471 | 34.8% | 1.03 | -56.8% |
| `alpha_3407_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_so` | ETHUSDT | 4h | short_only | -63.5% | -18.2% | 83.7% | -0.38 | -0.28 | -0.62 | -34.1% | 204 | 55.9% | 0.86 | -63.7% |
| `alpha_3408_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp` | ETHUSDT | 1h | long_short | -91.4% | -45.9% | 91.6% | -1.53 | -1.52 | -1.56 | -55.0% | 1,141 | 59.0% | 0.76 | +14.1% |
| `alpha_3409_ethusdt_4h_hurst_variance_regime_6_96_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -87.3% | -33.8% | 87.5% | -1.35 | -1.62 | -0.73 | -29.5% | 371 | 35.0% | 0.58 | -63.7% |
| `alpha_3410_ethusdt_1d_comp_heiken_ma_donchian_b_filter_so` | ETHUSDT | 1d | short_only | -22.2% | -4.1% | 68.3% | 0.03 | -0.33 | 0.70 | +41.8% | 25 | 36.0% | 1.06 | +145.2% |
| `alpha_3411_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_ls` | ETHUSDT | 1h | long_short | -99.6% | -74.8% | 99.7% | -3.06 | -2.83 | -3.55 | -87.6% | 3,785 | 38.8% | 0.70 | +14.1% |
| `alpha_3412_ethusdt_30m_comp_hurst_vari_vwap_volum_filter_lo` | ETHUSDT | 30m | long_only | -44.2% | -17.6% | 46.6% | -1.28 | -0.86 | -2.60 | -24.7% | 415 | 31.8% | 0.71 | -38.7% |
| `alpha_3413_ethusdt_5m_gp_ema20_min2_gt05_ret_32_r_0_5_lo` | ETHUSDT | 5m | long_only | -50.7% | -38.1% | 59.6% | -1.63 | -1.35 | -2.24 | -26.3% | 739 | 31.0% | 0.78 | -42.5% |
| `alpha_3414_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_so` | ETHUSDT | 1d | short_only | -14.3% | -2.5% | 63.3% | 0.07 | -0.21 | 0.52 | +26.1% | 11 | 54.5% | 1.03 | +145.2% |
| `alpha_3415_ethusdt_1h_liquidity_sweep_reversal_40_0_28_6_lo` | ETHUSDT | 1h | long_only | +26.9% | +6.1% | 26.4% | 0.38 | 0.35 | 0.44 | +9.5% | 502 | 56.8% | 1.11 | +14.1% |
| `alpha_3416_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 4h | long_short | +157.0% | +20.8% | 42.2% | 0.68 | 0.69 | 0.68 | +33.8% | 265 | 44.9% | 1.28 | -63.7% |
| `alpha_3417_ethusdt_4h_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 4h | long_only | -54.3% | -14.5% | 76.0% | -0.07 | 0.49 | -1.36 | -69.8% | 116 | 62.9% | 0.96 | -63.7% |
| `alpha_3418_ethusdt_15m_gp_ema20_min2_mul_ret_8_ret_0_3_ls` | ETHUSDT | 15m | long_short | -13.5% | -5.7% | 28.0% | -0.24 | -0.83 | 0.93 | +13.2% | 218 | 46.8% | 0.92 | -56.8% |
| `alpha_3419_ethusdt_1h_kalman_efficiency_trend_18_8_0_4_3_30_so` | ETHUSDT | 1h | short_only | -39.4% | -11.8% | 59.7% | -0.18 | -0.54 | 0.51 | +16.4% | 291 | 32.3% | 0.94 | +14.1% |
| `alpha_3420_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | short_only | +121.6% | +14.2% | 32.0% | 0.62 | 0.34 | 1.11 | +78.4% | 36 | 52.8% | 2.25 | +145.2% |
| `alpha_3421_ethusdt_1d_hurst_variance_regime_8_72_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -92.9% | -35.6% | 94.6% | -0.95 | -0.76 | -1.31 | -71.9% | 99 | 36.4% | 0.52 | +145.2% |
| `alpha_3422_ethusdt_30m_gp_add_ema20_wick_4_fundz_4_0_5_lo` | ETHUSDT | 30m | long_only | -47.0% | -19.0% | 56.1% | -0.37 | -0.04 | -1.23 | -35.8% | 624 | 45.8% | 0.92 | -38.7% |
| `alpha_3423_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_so` | ETHUSDT | 4h | short_only | -74.4% | -23.8% | 84.9% | -0.41 | -0.46 | -0.28 | -23.5% | 171 | 61.4% | 0.85 | -63.7% |
| `alpha_3424_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 1d | short_only | -88.8% | -30.6% | 97.6% | 0.34 | 0.50 | -0.61 | -75.5% | 23 | 47.8% | 0.43 | +145.2% |
| `alpha_3425_ethusdt_1h_comp_heiken_ma_donchian_b_filter_lo` | ETHUSDT | 1h | long_only | -29.8% | -8.5% | 57.6% | -0.07 | 0.11 | -0.52 | -24.9% | 483 | 30.0% | 0.99 | +14.1% |
| `alpha_3426_ethusdt_4h_kalman_efficiency_trend_40_5_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +52.5% | +8.8% | 65.3% | 0.42 | 0.38 | 0.51 | +21.7% | 129 | 41.1% | 1.27 | -63.7% |
| `alpha_3427_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_short | -58.1% | -19.6% | 59.3% | -1.28 | -1.11 | -1.66 | -29.6% | 418 | 51.4% | 0.68 | +14.1% |
| `alpha_3428_ethusdt_30m_comp_hurst_vari_vwap_volum_dip_in_lo` | ETHUSDT | 30m | long_only | -66.7% | -30.6% | 74.4% | -1.15 | -0.77 | -1.93 | -43.9% | 549 | 50.1% | 0.77 | -38.7% |
| `alpha_3429_ethusdt_1h_gp_ema20_min2_eff_8_mul_ret_0_3_ls` | ETHUSDT | 1h | long_short | -6.7% | -1.7% | 65.1% | 0.16 | -0.24 | 0.97 | +51.1% | 478 | 39.3% | 1.05 | +14.1% |
| `alpha_3430_ethusdt_4h_hurst_variance_regime_6_96_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -70.9% | -21.9% | 73.9% | -0.85 | -1.17 | -0.13 | -9.4% | 308 | 36.7% | 0.69 | -63.7% |
| `alpha_3431_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_so` | ETHUSDT | 1d | short_only | -6.9% | -1.2% | 60.7% | 0.15 | -0.22 | 1.01 | +70.8% | 42 | 45.2% | 1.13 | +145.2% |
| `alpha_3432_ethusdt_5m_gp_ema20_min2_mul_ret_8_vol_0_5_lo` | ETHUSDT | 5m | long_only | +13.4% | +8.9% | 8.8% | 1.03 | 0.97 | 1.17 | +4.1% | 65 | 46.1% | 1.61 | -42.5% |
| `alpha_3433_ethusdt_1h_hurst_variance_regime_3_36_0_2_2_0_ls` | ETHUSDT | 1h | long_short | -99.3% | -70.9% | 99.3% | -3.14 | -2.58 | -4.35 | -88.5% | 2,987 | 36.9% | 0.66 | +14.1% |
| `alpha_3434_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian` | ETHUSDT | 1d | short_only | -76.0% | -21.2% | 97.5% | 0.38 | 0.50 | -0.29 | -55.9% | 18 | 38.9% | 0.34 | +145.2% |
| `alpha_3435_ethusdt_1h_liquidity_sweep_reversal_40_0_28_10_lo` | ETHUSDT | 1h | long_only | +6.0% | +1.5% | 33.5% | 0.19 | 0.36 | -0.15 | -9.8% | 447 | 55.0% | 1.05 | +14.1% |
| `alpha_3436_ethusdt_15m_gp_ema20_min2_mul_ret_8_vsu_0_3_ls` | ETHUSDT | 15m | long_short | +16.7% | +6.5% | 56.8% | 0.37 | 0.38 | 0.35 | +4.7% | 833 | 38.7% | 1.06 | -56.8% |
| `alpha_3437_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_so` | ETHUSDT | 4h | short_only | +13.0% | +2.5% | 61.7% | 0.26 | 0.21 | 0.39 | +11.9% | 113 | 34.5% | 1.17 | -63.7% |
| `alpha_3438_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_thrust` | ETHUSDT | 1d | short_only | +70.7% | +9.3% | 37.9% | 0.44 | 0.08 | 1.11 | +83.3% | 32 | 46.9% | 1.70 | +145.2% |
| `alpha_3439_ethusdt_4h_asymmetric_semivariance_36_0_42_contrarian` | ETHUSDT | 4h | long_only | -80.6% | -28.0% | 83.3% | -0.48 | -0.13 | -1.25 | -65.6% | 93 | 61.3% | 0.68 | -63.7% |
| `alpha_3440_ethusdt_4h_comp_rsi_regime_donchian_b_filter_ls` | ETHUSDT | 4h | long_short | +38.1% | +6.7% | 59.5% | 0.38 | 0.17 | 0.89 | +62.5% | 302 | 32.8% | 1.16 | -63.7% |
| `alpha_3441_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_so` | ETHUSDT | 1d | short_only | -15.3% | -2.7% | 72.4% | 0.10 | -0.36 | 1.28 | +96.6% | 16 | 43.8% | 1.15 | +145.2% |
| `alpha_3442_ethusdt_30m_gp_min2_diff4_min2_eff_16_v_0_5_lo` | ETHUSDT | 30m | long_only | +4.8% | +1.6% | 1.4% | 0.46 | -0.72 | 1.05 | +6.1% | 2 | 50.0% | 5.12 | -38.7% |
| `alpha_3443_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_so` | ETHUSDT | 4h | short_only | -35.6% | -8.4% | 58.2% | -0.20 | 0.09 | -0.85 | -32.9% | 229 | 53.7% | 0.93 | -63.7% |
| `alpha_3444_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp` | ETHUSDT | 1h | long_short | -60.6% | -20.8% | 63.0% | -0.98 | -0.74 | -1.44 | -36.9% | 412 | 59.7% | 0.73 | +14.1% |
| `alpha_3445_ethusdt_1d_hurst_variance_regime_8_96_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -93.9% | -37.3% | 95.5% | -0.83 | -0.73 | -1.04 | -68.2% | 130 | 38.5% | 0.56 | +145.2% |
| `alpha_3446_ethusdt_30m_comp_hurst_vari_donchian_b_filter_ls` | ETHUSDT | 30m | long_short | -86.0% | -48.0% | 86.8% | -1.95 | -1.88 | -2.17 | -43.2% | 1,484 | 29.8% | 0.75 | -38.7% |
| `alpha_3447_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_lo` | ETHUSDT | 1h | long_only | -48.7% | -15.4% | 62.3% | -0.29 | 0.29 | -1.70 | -54.4% | 385 | 33.0% | 0.92 | +14.1% |
| `alpha_3448_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 4h | long_short | +6.3% | +1.2% | 29.2% | 0.17 | 0.27 | -0.08 | -6.3% | 178 | 45.5% | 1.08 | -63.7% |
| `alpha_3449_ethusdt_5m_gp_ema20_ret_32_0_5_lo` | ETHUSDT | 5m | long_only | -62.2% | -48.2% | 65.9% | -2.02 | -2.03 | -2.02 | -26.9% | 843 | 30.1% | 0.75 | -42.5% |
| `alpha_3450_ethusdt_1h_liquidity_sweep_reversal_24_0_38_10_so` | ETHUSDT | 1h | short_only | -78.4% | -31.8% | 81.6% | -1.10 | -1.28 | -0.61 | -21.0% | 618 | 55.2% | 0.77 | +14.1% |
| `alpha_3451_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian` | ETHUSDT | 1d | short_only | -100.0% | -31.4% | 100.0% | 0.37 | 0.47 | 0.54 | -100.0% | 18 | 50.0% | 0.51 | +145.2% |
| `alpha_3452_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_ls` | ETHUSDT | 1h | long_short | -99.7% | -76.6% | 99.7% | -3.00 | -3.07 | -2.82 | -81.5% | 4,367 | 40.2% | 0.73 | +14.1% |
| `alpha_3453_ethusdt_15m_gp_ema20_min2_eff_8_mul_fun_0_35_so` | ETHUSDT | 15m | short_only | -42.7% | -20.3% | 68.4% | -0.19 | -0.37 | 0.36 | +4.8% | 813 | 38.5% | 0.96 | -56.8% |
| `alpha_3454_ethusdt_4h_hurst_variance_regime_8_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -60.6% | -17.0% | 70.5% | -0.24 | -0.23 | -0.27 | -26.1% | 441 | 44.9% | 0.91 | -63.7% |
| `alpha_3455_ethusdt_30m_comp_hurst_vari_liquidity_dip_in_lo` | ETHUSDT | 30m | long_only | -64.8% | -29.3% | 72.0% | -0.95 | -0.55 | -1.88 | -44.2% | 857 | 49.8% | 0.83 | -38.7% |
| `alpha_3456_ethusdt_4h_asymmetric_semivariance_60_0_22_contrarian` | ETHUSDT | 4h | long_only | -74.8% | -24.1% | 78.8% | -0.31 | -0.13 | -0.75 | -49.8% | 79 | 58.2% | 0.76 | -63.7% |
| `alpha_3457_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_so` | ETHUSDT | 1d | short_only | -37.8% | -7.6% | 70.5% | -0.04 | -0.58 | 1.13 | +87.5% | 14 | 50.0% | 0.91 | +145.2% |
| `alpha_3458_ethusdt_1d_gp_sub_ema20_ret_4_max2_min_0_3_ls` | ETHUSDT | 1d | long_short | -17.5% | -3.2% | 45.0% | 0.01 | -0.16 | 0.50 | +16.9% | 16 | 31.2% | 0.80 | +145.2% |
| `alpha_3459_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_so` | ETHUSDT | 4h | short_only | -74.7% | -24.1% | 86.8% | -0.63 | -0.59 | -0.73 | -36.3% | 196 | 53.6% | 0.77 | -63.7% |
| `alpha_3460_ethusdt_1h_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 1h | long_only | +16.1% | +3.8% | 14.7% | 0.36 | 0.26 | 0.70 | +7.7% | 121 | 53.7% | 1.18 | +14.1% |
| `alpha_3461_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | short_only | +4.7% | +0.8% | 47.2% | 0.15 | 0.10 | 0.25 | +5.8% | 24 | 41.7% | 1.21 | +145.2% |
| `alpha_3462_ethusdt_1h_kalman_efficiency_trend_28_3_0_55_3_30_ls` | ETHUSDT | 1h | long_short | +54.7% | +11.5% | 42.9% | 0.47 | 0.74 | -0.09 | -13.2% | 267 | 37.5% | 1.18 | +14.1% |
| `alpha_3463_ethusdt_30m_gp_ema20_fundz_21_0_5_lo` | ETHUSDT | 30m | long_only | -78.1% | -39.6% | 83.5% | -1.04 | -0.89 | -1.38 | -44.1% | 872 | 46.7% | 0.83 | -38.7% |
| `alpha_3464_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 4h | long_short | +81.2% | +12.6% | 36.0% | 0.56 | 0.76 | 0.12 | -1.7% | 169 | 45.6% | 1.29 | -63.7% |
| `alpha_3465_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_so` | ETHUSDT | 1d | short_only | -53.9% | -12.1% | 54.4% | -0.62 | -0.63 | -0.65 | -29.1% | 9 | 33.3% | 0.20 | +145.2% |
| `alpha_3466_ethusdt_1d_hurst_variance_regime_8_96_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -87.5% | -29.3% | 91.8% | -0.68 | -0.39 | -1.22 | -70.3% | 102 | 38.2% | 0.57 | +145.2% |
| `alpha_3467_ethusdt_1h_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 1h | long_only | -12.3% | -3.2% | 46.8% | 0.05 | 0.53 | -0.86 | -35.7% | 386 | 55.7% | 1.01 | +14.1% |
| `alpha_3468_ethusdt_15m_gp_min2_ema20_volr_8_32_min_0_3_ls` | ETHUSDT | 15m | long_short | -98.3% | -80.9% | 98.8% | -3.04 | -3.19 | -2.68 | -59.2% | 4,048 | 32.4% | 0.79 | -56.8% |
| `alpha_3469_ethusdt_4h_asymmetric_semivariance_60_0_32_contrarian` | ETHUSDT | 4h | long_only | -73.9% | -23.5% | 77.8% | -0.37 | -0.32 | -0.47 | -38.1% | 65 | 56.9% | 0.71 | -63.7% |
| `alpha_3470_nasdaq_1d_gp_sub_ema20_ret_4_max2_fun_0_35_so` | NASDAQ | 1d | short_only | -1.6% | -2.4% | 7.2% | -0.08 | -1.67 | 0.98 | +4.5% | 14 | 42.9% | 0.86 | +9.4% |
| `alpha_3471_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_so` | NASDAQ | 4h | short_only | +2.3% | +3.4% | 16.4% | 0.29 | -1.76 | 3.62 | +15.0% | 24 | 62.5% | 1.15 | +9.2% |
| `alpha_3472_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | -6.0% | -8.7% | 6.0% | -1.57 | 0.00 | -2.88 | -6.0% | 1 | 0.0% | 0.00 | +9.4% |
| `alpha_3473_nasdaq_4h_comp_kalman_eff_donchian_b_filter_so` | NASDAQ | 4h | short_only | -5.6% | -8.0% | 11.4% | -0.51 | -1.81 | 0.58 | +2.2% | 18 | 38.9% | 0.66 | +9.2% |
| `alpha_3474_nasdaq_1h_gp_ema20_min2_mul_fundz_9_r_0_3_ls` | NASDAQ | 1h | long_short | -6.3% | -9.1% | 15.6% | -0.57 | -2.05 | 2.27 | +7.8% | 78 | 39.7% | 0.85 | +9.0% |
| `alpha_3475_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_so` | NASDAQ | 1d | short_only | +2.0% | +3.0% | 3.2% | 0.42 | 0.97 | -1.24 | -1.6% | 7 | 57.1% | 1.55 | +9.4% |
| `alpha_3476_nasdaq_4h_kalman_efficiency_trend_40_8_0_4_3_30_ls` | NASDAQ | 4h | long_short | -10.6% | -15.1% | 21.9% | -0.74 | -0.50 | -1.12 | -6.6% | 20 | 20.0% | 0.67 | +9.2% |
| `alpha_3477_nasdaq_30m_comp_asymmetric_vwap_volum_filter_so` | NASDAQ | 30m | short_only | -14.0% | -19.7% | 17.0% | -1.87 | -3.73 | 0.56 | +1.5% | 178 | 32.0% | 0.72 | +9.0% |
| `alpha_3478_nasdaq_1h_liquidity_sweep_reversal_40_0_28_10_ls` | NASDAQ | 1h | long_short | -19.8% | -27.6% | 28.1% | -1.78 | -3.59 | 0.99 | +4.0% | 185 | 48.6% | 0.73 | +9.0% |
| `alpha_3479_nasdaq_30m_gp_ema20_min2_max2_volr_8_3_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.0% |
| `alpha_3480_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian` | NASDAQ | 4h | short_only | -5.2% | -7.5% | 10.6% | -0.62 | -1.93 | 1.65 | +4.6% | 15 | 46.7% | 0.62 | +9.2% |
| `alpha_3481_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust` | NASDAQ | 4h | long_short | +4.2% | +6.2% | 11.0% | 0.47 | 1.40 | -0.92 | -4.0% | 39 | 51.3% | 1.18 | +9.2% |
| `alpha_3482_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_so` | NASDAQ | 1d | short_only | +6.1% | +9.0% | 7.2% | 0.63 | 0.00 | 1.15 | +6.1% | 1 | 100.0% | 999.00 | +9.4% |
| `alpha_3483_nasdaq_5m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo` | NASDAQ | 5m | long_only | -0.9% | -1.3% | 2.4% | -0.52 | -0.89 | 0.69 | +0.3% | 44 | 29.6% | 0.83 | +9.1% |
| `alpha_3484_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_ls` | NASDAQ | 1h | long_short | -58.2% | -72.0% | 59.2% | -7.98 | -7.95 | -8.37 | -28.5% | 626 | 28.6% | 0.41 | +9.0% |
| `alpha_3485_nasdaq_1h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | NASDAQ | 1h | long_only | -3.9% | -5.6% | 7.0% | -0.60 | 0.61 | -3.08 | -6.1% | 77 | 54.5% | 0.84 | +9.0% |
| `alpha_3486_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_so` | NASDAQ | 1d | short_only | +1.2% | +1.8% | 8.7% | 0.21 | -0.84 | 1.24 | +4.7% | 10 | 50.0% | 1.15 | +9.4% |
| `alpha_3487_nasdaq_15m_gp_ema20_min2_sub_ret_8_wic_0_3_ls` | NASDAQ | 15m | long_short | -31.4% | -42.4% | 32.3% | -3.58 | -6.20 | -0.13 | -0.9% | 270 | 32.2% | 0.54 | +9.2% |
| `alpha_3488_nasdaq_4h_hurst_variance_regime_6_72_0_2_2_0_lo` | NASDAQ | 4h | long_only | -10.5% | -14.9% | 13.9% | -1.40 | -0.71 | -2.72 | -7.1% | 64 | 35.9% | 0.59 | +9.2% |
| `alpha_3489_nasdaq_1h_kalman_efficiency_trend_18_3_0_4_3_30_so` | NASDAQ | 1h | short_only | -10.0% | -14.2% | 12.2% | -1.04 | -1.73 | 0.07 | -0.0% | 45 | 37.8% | 0.59 | +9.0% |
| `alpha_3490_nasdaq_1h_comp_hurst_vari_vwap_volum_dip_in_lo` | NASDAQ | 1h | long_only | -9.6% | -13.7% | 15.2% | -1.68 | -0.30 | -3.75 | -8.6% | 50 | 54.0% | 0.51 | +9.0% |
| `alpha_3491_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 4h | short_only | -7.4% | -10.6% | 10.2% | -1.14 | -2.19 | 0.99 | +2.0% | 7 | 28.6% | 0.15 | +9.2% |
| `alpha_3492_nasdaq_1h_liquidity_sweep_reversal_40_0_28_16_ls` | NASDAQ | 1h | long_short | -20.4% | -28.4% | 32.0% | -1.74 | -3.74 | 1.47 | +6.5% | 152 | 45.4% | 0.72 | +9.0% |
| `alpha_3493_nasdaq_4h_gp_ema20_min2_eff_8_mul_ret_0_5_lo` | NASDAQ | 4h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.2% |
| `alpha_3494_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b` | NASDAQ | 1d | short_only | -3.2% | -4.7% | 7.3% | -0.53 | 0.00 | -0.96 | -3.2% | 1 | 0.0% | 0.00 | +9.4% |
| `alpha_3495_nasdaq_30m_comp_hurst_vari_impulse_ef_agree_ls` | NASDAQ | 30m | long_short | -28.7% | -39.0% | 30.7% | -6.60 | -8.29 | -2.96 | -4.6% | 281 | 26.0% | 0.36 | +9.0% |
| `alpha_3496_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_so` | NASDAQ | 1d | short_only | -1.7% | -2.5% | 3.2% | -0.53 | 0.06 | -1.33 | -1.8% | 6 | 50.0% | 0.59 | +9.4% |
| `alpha_3497_nasdaq_5m_gp_ema20_min2_mul_eff_16_re_0_5_lo` | NASDAQ | 5m | long_only | -1.2% | -1.7% | 2.2% | -1.97 | -2.11 | -2.39 | -0.7% | 5 | 0.0% | 0.00 | +9.1% |
| `alpha_3498_nasdaq_4h_liquidity_sweep_reversal_40_0_38_6_ls` | NASDAQ | 4h | long_short | -17.4% | -24.3% | 20.4% | -2.16 | -2.42 | -1.69 | -5.1% | 48 | 33.3% | 0.45 | +9.2% |
| `alpha_3499_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_so` | NASDAQ | 1d | short_only | +5.0% | +7.4% | 9.8% | 0.50 | -0.80 | 1.65 | +9.0% | 2 | 50.0% | 2.46 | +9.4% |
| `alpha_3500_nasdaq_15m_gp_ema20_min2_eff_16_ret_16_0_3_ls` | NASDAQ | 15m | long_short | -34.6% | -46.2% | 37.8% | -3.27 | -4.37 | -1.74 | -8.6% | 419 | 27.7% | 0.64 | +9.2% |
| `alpha_3501_nasdaq_1h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | NASDAQ | 1h | long_only | -3.7% | -5.4% | 8.5% | -0.54 | 0.51 | -2.69 | -5.6% | 65 | 53.9% | 0.85 | +9.0% |
| `alpha_3502_nasdaq_4h_hurst_variance_regime_6_96_0_12_1_6_lo` | NASDAQ | 4h | long_only | -17.4% | -24.4% | 21.5% | -2.02 | -1.85 | -2.38 | -8.1% | 72 | 40.3% | 0.46 | +9.2% |
| `alpha_3503_nasdaq_1h_kalman_efficiency_trend_28_8_0_55_3_30_ls` | NASDAQ | 1h | long_short | -20.5% | -28.5% | 27.0% | -1.83 | -1.06 | -3.48 | -12.8% | 79 | 27.9% | 0.58 | +9.0% |
| `alpha_3504_nasdaq_30m_comp_asymmetric_liquidity_dip_in_lo` | NASDAQ | 30m | long_only | -2.2% | -3.2% | 9.2% | -0.38 | 1.32 | -3.54 | -6.3% | 71 | 47.9% | 0.89 | +9.0% |
| `alpha_3505_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 4h | short_only | -7.7% | -11.1% | 10.6% | -1.26 | -2.32 | 0.83 | +1.6% | 5 | 40.0% | 0.14 | +9.2% |
| `alpha_3506_nasdaq_30m_gp_sub_ema20_zs24_ret_8_min_0_5_lo` | NASDAQ | 30m | long_only | -9.5% | -13.5% | 15.7% | -1.37 | -1.66 | -0.91 | -2.4% | 166 | 34.9% | 0.76 | +9.0% |
| `alpha_3507_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +9.1% | +13.6% | 4.2% | 1.62 | 3.28 | -0.85 | -1.9% | 25 | 56.0% | 2.46 | +9.2% |
| `alpha_3508_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.4% |
| `alpha_3509_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_ls` | NASDAQ | 1h | long_short | -51.8% | -65.6% | 52.5% | -8.22 | -8.41 | -8.04 | -22.1% | 513 | 26.3% | 0.39 | +9.0% |
| `alpha_3510_nasdaq_1h_liquidity_sweep_reversal_16_0_38_10_so` | NASDAQ | 1h | short_only | -15.6% | -21.9% | 22.9% | -1.63 | -3.65 | 2.16 | +7.2% | 138 | 41.3% | 0.70 | +9.0% |
| `alpha_3511_nasdaq_4h_kalman_efficiency_trend_40_8_0_55_3_30_ls` | NASDAQ | 4h | long_short | -11.8% | -16.8% | 25.1% | -0.88 | -0.51 | -1.48 | -7.7% | 18 | 22.2% | 0.60 | +9.2% |
| `alpha_3512_nasdaq_5m_gp_ema20_min2_eff_16_ret_32_0_5_lo` | NASDAQ | 5m | long_only | -2.8% | -4.0% | 4.5% | -1.41 | -1.10 | -2.33 | -1.2% | 52 | 26.9% | 0.66 | +9.1% |
| `alpha_3513_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_so` | NASDAQ | 1d | short_only | +7.2% | +10.7% | 2.2% | 1.42 | 1.63 | 0.81 | +0.9% | 5 | 80.0% | 6.95 | +9.4% |
| `alpha_3514_nasdaq_4h_liquidity_sweep_reversal_40_0_38_10_ls` | NASDAQ | 4h | long_short | -19.2% | -26.8% | 21.8% | -2.11 | -2.44 | -1.53 | -5.3% | 39 | 38.5% | 0.41 | +9.2% |
| `alpha_3515_nasdaq_1h_comp_rsi_regime_vwap_volum_dip_in_lo` | NASDAQ | 1h | long_only | +0.3% | +0.5% | 0.2% | 1.21 | 1.45 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +9.0% |
| `alpha_3516_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_so` | NASDAQ | 1d | short_only | +0.1% | +0.1% | 10.5% | 0.09 | -2.32 | 1.65 | +9.0% | 2 | 50.0% | 1.10 | +9.4% |
| `alpha_3517_nasdaq_15m_gp_sub_ema20_ret_4_min2_gt0_0_3_ls` | NASDAQ | 15m | long_short | -10.4% | -14.9% | 13.8% | -1.57 | -1.50 | -1.76 | -4.6% | 154 | 29.9% | 0.74 | +9.2% |
| `alpha_3518_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1d | short_only | -3.7% | -5.3% | 4.6% | -1.10 | -1.31 | 0.00 | +0.0% | 3 | 33.3% | 0.06 | +9.4% |
| `alpha_3519_nasdaq_4h_comp_hurst_vari_donchian_b_filter_lo` | NASDAQ | 4h | long_only | -8.0% | -11.5% | 10.7% | -1.55 | -1.16 | -4.59 | -3.2% | 24 | 29.2% | 0.46 | +9.2% |
| `alpha_3520_nasdaq_30m_gp_min2_ema20_ret_4_max2_gt_0_5_lo` | NASDAQ | 30m | long_only | -5.4% | -7.8% | 8.4% | -1.67 | 0.25 | -6.62 | -5.9% | 80 | 31.2% | 0.64 | +9.0% |
| `alpha_3521_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_ls` | NASDAQ | 1h | long_short | -59.3% | -73.1% | 60.1% | -7.46 | -7.53 | -7.54 | -27.7% | 701 | 32.1% | 0.46 | +9.0% |
| `alpha_3522_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust` | NASDAQ | 4h | long_short | +4.7% | +7.0% | 7.1% | 0.71 | 1.64 | -0.75 | -2.1% | 24 | 45.8% | 1.37 | +9.2% |
| `alpha_3523_nasdaq_1h_kalman_efficiency_trend_18_3_0_55_3_30_so` | NASDAQ | 1h | short_only | -8.3% | -11.9% | 10.3% | -0.94 | -0.75 | -1.30 | -4.2% | 35 | 34.3% | 0.60 | +9.0% |
| `alpha_3524_nasdaq_30m_comp_hurst_vari_donchian_b_filter_lo` | NASDAQ | 30m | long_only | -16.8% | -23.5% | 18.0% | -4.43 | -2.84 | -7.57 | -10.3% | 190 | 26.3% | 0.49 | +9.0% |
| `alpha_3525_nasdaq_1d_gp_min2_diff4_mul_eff_8_ret_0_3_ls` | NASDAQ | 1d | long_short | +6.4% | +9.4% | 5.3% | 0.92 | 1.35 | 0.50 | +1.3% | 8 | 62.5% | 1.85 | +9.4% |
| `alpha_3526_nasdaq_1h_liquidity_sweep_reversal_16_0_38_16_so` | NASDAQ | 1h | short_only | -18.2% | -25.5% | 24.2% | -1.87 | -3.75 | 1.61 | +5.5% | 107 | 38.3% | 0.65 | +9.0% |
| `alpha_3527_nasdaq_4h_hurst_variance_regime_6_96_0_16_1_8_lo` | NASDAQ | 4h | long_only | -12.5% | -17.8% | 17.2% | -1.64 | -2.02 | -0.99 | -2.9% | 61 | 39.3% | 0.51 | +9.2% |
| `alpha_3528_nasdaq_1h_vwap_volume_dislocation_32_2_0_1_45_absorpt` | NASDAQ | 1h | long_only | +0.3% | +0.4% | 5.5% | 0.10 | 0.51 | -0.79 | -1.1% | 30 | 53.3% | 1.04 | +9.0% |
| `alpha_3529_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_so` | NASDAQ | 1d | short_only | +7.5% | +11.2% | 7.0% | 0.77 | 0.00 | 1.40 | +7.5% | 1 | 100.0% | 999.00 | +9.4% |
| `alpha_3530_nasdaq_5m_gp_mul_eff_32_ema20_ema8_wi_0_5_lo` | NASDAQ | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.1% |
| `alpha_3531_nasdaq_4h_liquidity_sweep_reversal_40_0_38_16_ls` | NASDAQ | 4h | long_short | -23.9% | -32.9% | 29.1% | -2.06 | -2.68 | -1.49 | -8.3% | 33 | 45.5% | 0.35 | +9.2% |
| `alpha_3532_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_so` | NASDAQ | 1d | short_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.4% |
| `alpha_3533_nasdaq_15m_gp_mul_ema20_wick_12_sub_ta_0_3_ls` | NASDAQ | 15m | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.2% |
| `alpha_3534_nasdaq_4h_kalman_efficiency_trend_12_3_0_55_3_30_so` | NASDAQ | 4h | short_only | -18.9% | -26.4% | 20.2% | -2.64 | -3.62 | -2.56 | -9.6% | 17 | 17.6% | 0.16 | +9.2% |
| `alpha_3535_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_so` | NASDAQ | 1d | short_only | +2.2% | +3.3% | 2.2% | 0.78 | 0.42 | 1.49 | +1.5% | 3 | 66.7% | 4.70 | +9.4% |
| `alpha_3536_nasdaq_30m_comp_hurst_vari_impulse_ef_agree_lo` | NASDAQ | 30m | long_only | -11.3% | -16.1% | 13.9% | -3.30 | -4.93 | 0.86 | +0.8% | 151 | 29.1% | 0.52 | +9.0% |
| `alpha_3537_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | NASDAQ | 1h | long_short | -1.1% | -1.6% | 2.8% | -1.02 | 1.24 | -2.66 | -1.5% | 6 | 50.0% | 0.35 | +9.0% |
| `alpha_3538_nasdaq_1h_liquidity_sweep_reversal_40_0_38_6_ls` | NASDAQ | 1h | long_short | -22.0% | -30.5% | 24.5% | -2.43 | -4.23 | -0.29 | -1.6% | 194 | 41.8% | 0.63 | +9.0% |
| `alpha_3539_nasdaq_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo` | NASDAQ | 30m | long_only | +2.0% | +2.9% | 1.7% | 0.93 | 1.21 | -0.43 | -0.1% | 24 | 41.7% | 1.61 | +9.0% |
| `alpha_3540_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 1d | short_only | +1.6% | +2.3% | 3.6% | 0.32 | 0.39 | 0.00 | +0.0% | 3 | 33.3% | 1.54 | +9.4% |
| `alpha_3541_nasdaq_4h_comp_rsi_regime_donchian_b_filter_lo` | NASDAQ | 4h | long_only | +6.4% | +9.5% | 8.1% | 0.84 | 2.34 | -3.16 | -6.6% | 20 | 35.0% | 1.46 | +9.2% |
| `alpha_3542_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_ls` | NASDAQ | 1h | long_short | -49.5% | -63.1% | 51.3% | -6.20 | -6.69 | -5.45 | -19.2% | 515 | 31.3% | 0.46 | +9.0% |
| `alpha_3543_nasdaq_4h_kalman_efficiency_trend_12_5_0_25_3_30_so` | NASDAQ | 4h | short_only | -20.5% | -28.5% | 23.9% | -1.75 | -2.32 | -1.22 | -6.9% | 28 | 28.6% | 0.29 | +9.2% |
| `alpha_3544_nasdaq_5m_gp_min2_diff4_sub_vsurge_36_0_5_lo` | NASDAQ | 5m | long_only | -43.3% | -56.4% | 43.3% | -12.00 | -13.17 | -10.53 | -16.9% | 582 | 20.3% | 0.22 | +9.1% |
| `alpha_3545_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 4h | long_short | +0.9% | +1.3% | 3.6% | 0.27 | 1.36 | -1.81 | -2.2% | 15 | 53.3% | 1.21 | +9.2% |
| `alpha_3546_nasdaq_1h_comp_kalman_eff_donchian_b_filter_so` | NASDAQ | 1h | short_only | -5.0% | -7.3% | 10.8% | -0.43 | -0.84 | 0.09 | -0.0% | 58 | 44.8% | 0.84 | +9.0% |
| `alpha_3547_nasdaq_15m_gp_ema20_neg_wick_4_0_3_ls` | NASDAQ | 15m | long_short | -0.2% | -0.3% | 0.5% | -0.82 | -1.53 | 2.22 | +0.1% | 3 | 33.3% | 0.32 | +9.2% |
| `alpha_3548_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_so` | NASDAQ | 1d | short_only | +1.7% | +2.5% | 1.1% | 0.83 | 0.28 | 1.49 | +1.5% | 3 | 66.7% | 3.81 | +9.4% |
| `alpha_3549_nasdaq_4h_liquidity_sweep_reversal_60_0_28_6_ls` | NASDAQ | 4h | long_short | -5.2% | -7.5% | 10.7% | -0.62 | -0.31 | -1.12 | -3.7% | 46 | 39.1% | 0.78 | +9.2% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_3083_nasdaq_4h_liquidity_sweep_reversal_24_0_28_6_so` | NASDAQ | 4h | 3.92 | +11.8% | 13.5% | 40 | 0.00 | `2026-12-12` |
| **#2** | `alpha_1698_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 4h | 3.49 | +11.1% | 13.5% | 51 | 0.00 | `2026-12-10` |
| **#3** | `alpha_1699_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | 3.34 | +6.9% | 16.8% | 141 | 0.00 | `2026-12-10` |
| **#4** | `alpha_2179_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 4h | 3.19 | +5.6% | 10.7% | 34 | 0.00 | `2026-12-10` |
| **#5** | `alpha_1771_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | 2.96 | +6.2% | 16.8% | 128 | 0.00 | `2026-12-10` |
| **#6** | `alpha_2571_nasdaq_4h_vwap_volume_dislocation_20_2_3_1_7_thrust_b` | NASDAQ | 4h | 2.62 | +6.9% | 4.6% | 35 | 0.00 | `2026-12-11` |
| **#7** | `alpha_3128_nasdaq_15m_gp_ema20_min2_mul_fundz_42_0_3_ls` | NASDAQ | 15m | 2.59 | +7.8% | 22.9% | 210 | 0.00 | `2026-12-12` |
| **#8** | `alpha_2534_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_so` | NASDAQ | 4h | 2.59 | +11.0% | 18.3% | 30 | 0.00 | `2026-12-11` |
| **#9** | `alpha_2320_nasdaq_4h_liquidity_sweep_reversal_16_0_28_10_so` | NASDAQ | 4h | 2.51 | +10.0% | 17.7% | 38 | 0.00 | `2026-12-10` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_3471_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_3283_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_so`: เหตุผล `TRADES_LT_30`
- `alpha_3098_nasdaq_4h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3288_nasdaq_4h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3134_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3115_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3547_nasdaq_15m_gp_ema20_neg_wick_4_0_3_ls`: เหตุผล `TRADES_LT_30`
- `alpha_3335_nasdaq_4h_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_3093_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3149_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3331_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3112_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_3297_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_3127_nasdaq_1d_comp_hurst_vari_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3293_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3343_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3028_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3480_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3499_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3516_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3036_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3003_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3548_nasdaq_1d_hurst_variance_regime_6_48_0_2_2_0_so`: เหตุผล `TRADES_LT_30`
- `alpha_3535_nasdaq_1d_hurst_variance_regime_6_48_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_3358_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3345_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3393_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3529_nasdaq_1d_kalman_efficiency_trend_28_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3363_xauusd_4h_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3206_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3104_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3328_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3304_nasdaq_4h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3059_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3063_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3441_ethusdt_1d_kalman_efficiency_trend_28_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3486_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_3330_nasdaq_4h_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3160_nasdaq_1d_comp_rsi_regime_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3302_nasdaq_1d_comp_heiken_ma_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3228_ethusdt_4h_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3482_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3041_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3457_ethusdt_1d_kalman_efficiency_trend_28_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3216_ethusdt_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3021_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3280_ethusdt_1d_kalman_efficiency_trend_28_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3203_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3373_xauusd_1d_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3442_ethusdt_30m_gp_min2_diff4_min2_eff_16_v_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3318_nasdaq_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3431_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3391_ethusdt_1d_kalman_efficiency_trend_28_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3087_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_3491_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3309_nasdaq_4h_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3470_nasdaq_1d_gp_sub_ema20_ret_4_max2_fun_0_35_so`: เหตุผล `TRADES_LT_30`
- `alpha_3429_ethusdt_1h_gp_ema20_min2_eff_8_mul_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3390_ethusdt_4h_gp_sub_ema20_ret_4_min2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3440_ethusdt_4h_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3211_ethusdt_1d_comp_hurst_vari_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3080_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3278_ethusdt_4h_kalman_efficiency_trend_18_5_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3272_ethusdt_1d_vwap_volume_dislocation_72_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3505_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3513_nasdaq_1d_hurst_variance_regime_6_48_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_3398_ethusdt_1d_gp_sub_ema20_ret_32_min2_gt_0_3_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3183_xauusd_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_3248_ethusdt_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3195_xauusd_1d_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_3291_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3252_ethusdt_1d_comp_rsi_regime_donchian_b_filter_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3410_ethusdt_1d_comp_heiken_ma_donchian_b_filter_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3397_ethusdt_4h_kalman_efficiency_trend_18_5_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3257_ethusdt_4h_kalman_efficiency_trend_18_5_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3356_nasdaq_4h_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_3310_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3119_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3352_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3018_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3473_nasdaq_4h_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3321_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3451_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3414_ethusdt_1d_kalman_efficiency_trend_28_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3094_nasdaq_5m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3426_ethusdt_4h_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3419_ethusdt_1h_kalman_efficiency_trend_18_8_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3166_xauusd_1d_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3525_nasdaq_1d_gp_min2_diff4_mul_eff_8_ret_0_3_ls`: เหตุผล `TRADES_LT_30`
- `alpha_2997_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3122_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_3284_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_3458_ethusdt_1d_gp_sub_ema20_ret_4_max2_min_0_3_ls`: เหตุผล `TRADES_LT_30`
- `alpha_3200_xauusd_1d_kalman_efficiency_trend_12_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_2982_xauusd_1d_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3010_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3192_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_3081_ethusdt_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3437_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3379_xauusd_1d_asymmetric_semivariance_36_0_32_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_3453_ethusdt_15m_gp_ema20_min2_eff_8_mul_fun_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_2979_xauusd_1d_asymmetric_semivariance_36_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3362_xauusd_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_3436_ethusdt_15m_gp_ema20_min2_mul_ret_8_vsu_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3366_xauusd_1d_asymmetric_semivariance_60_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3219_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3233_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3461_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3402_ethusdt_1h_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3073_ethusdt_1h_kalman_efficiency_trend_18_5_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3167_xauusd_1d_kalman_efficiency_trend_12_5_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3085_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3139_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_3053_ethusdt_1h_kalman_efficiency_trend_18_5_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3185_xauusd_30m_gp_min2_diff4_sub_ret_32_wi_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3374_xauusd_4h_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_3260_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_3178_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_so`: เหตุผล `TRADES_LT_30`
- `alpha_3071_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3365_xauusd_4h_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30`
- `alpha_3055_ethusdt_4h_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3464_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_3029_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3162_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3217_ethusdt_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3546_nasdaq_1h_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_3205_ethusdt_30m_comp_kalman_eff_donchian_b_filter_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_3489_nasdaq_1h_kalman_efficiency_trend_18_3_0_4_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2993_xauusd_1d_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_3370_xauusd_1h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_2991_xauusd_5m_gp_min2_min2_neg_wick_1_vol_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3002_ethusdt_4h_gp_min2_diff4_ret_8_ema20_w_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3019_ethusdt_30m_gp_ema20_min2_sub_ret_8_eff_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3040_ethusdt_30m_gp_sub_min2_neg_vsurge_36_v_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3056_ethusdt_1h_gp_sub_min2_neg_wick_4_volr_0_35_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3064_ethusdt_15m_gp_mul_add_wick_1_zs24_ret_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3066_ethusdt_5m_gp_sub_ema20_volr_6_24_max2_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3082_nasdaq_1d_gp_max2_min2_gt10_ret_16_vo_0_35_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3099_nasdaq_30m_gp_mul_mul_gt05_ret_32_wick_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3137_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3151_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3164_xauusd_4h_gp_min2_diff4_sub_ret_32_vo_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3199_xauusd_30m_gp_sub_min2_neg_vsurge_36_v_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3202_ethusdt_4h_gp_sub_ema20_volr_6_24_max2_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3208_ethusdt_5m_gp_ema20_min2_max2_wick_12_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3256_ethusdt_30m_gp_ema20_min2_fundz_21_sub_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3282_nasdaq_1d_gp_mul_ema20_wick_12_sub_ta_0_35_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3289_nasdaq_30m_gp_ema20_min2_mul_fundz_42_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3303_nasdaq_4h_gp_sub_ema20_ret_4_max2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3319_nasdaq_30m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3336_nasdaq_30m_gp_min2_diff4_zs24_fundz_9_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3346_nasdaq_1d_comp_kalman_eff_liquidity_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3354_nasdaq_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3394_ethusdt_5m_gp_ema20_min2_mul_fundz_42_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3479_nasdaq_30m_gp_ema20_min2_max2_volr_8_3_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3493_nasdaq_4h_gp_ema20_min2_eff_8_mul_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3508_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3530_nasdaq_5m_gp_mul_eff_32_ema20_ema8_wi_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3532_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3533_nasdaq_15m_gp_mul_ema20_wick_12_sub_ta_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3045_ethusdt_5m_gp_min2_neg_zs24_eff_8_sub_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3515_nasdaq_1h_comp_rsi_regime_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3368_xauusd_30m_gp_ema20_mul_gt05_wick_1_re_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3106_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3154_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3091_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3540_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3518_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3234_ethusdt_4h_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3404_ethusdt_1h_comp_asymmetric_liquidity_dip_in_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3242_ethusdt_4h_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2986_xauusd_1d_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3382_xauusd_1h_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3144_nasdaq_4h_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3047_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3044_ethusdt_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3448_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3270_ethusdt_1h_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3263_ethusdt_4h_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3462_ethusdt_1h_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3070_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2983_xauusd_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3181_xauusd_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3430_ethusdt_4h_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3487_nasdaq_15m_gp_ema20_min2_sub_ret_8_wic_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3086_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3156_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3207_ethusdt_1h_kalman_efficiency_trend_18_5_0_55_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3290_nasdaq_1h_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3435_ethusdt_1h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3231_ethusdt_4h_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3022_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3097_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3158_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3197_xauusd_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3244_ethusdt_1d_liquidity_sweep_reversal_60_0_38_10_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3042_ethusdt_1h_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3357_nasdaq_1h_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3271_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3060_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3454_ethusdt_4h_hurst_variance_regime_8_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3423_ethusdt_4h_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3434_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3253_ethusdt_4h_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3538_nasdaq_1h_liquidity_sweep_reversal_40_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3340_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3240_ethusdt_1h_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3221_ethusdt_4h_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3215_ethusdt_4h_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3187_xauusd_4h_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3067_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3266_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3229_ethusdt_1d_asymmetric_semivariance_24_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3269_ethusdt_30m_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3261_ethusdt_5m_gp_ema20_min2_ema20_ret_32_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3043_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3000_xauusd_1d_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3123_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3237_ethusdt_1h_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3121_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3033_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3222_ethusdt_1d_liquidity_sweep_reversal_60_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3375_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3387_xauusd_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3539_nasdaq_30m_gp_ema20_min2_ret_32_sub_re_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3039_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3361_nasdaq_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3312_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3023_ethusdt_1h_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3273_ethusdt_1d_liquidity_sweep_reversal_60_0_38_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3469_ethusdt_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3171_xauusd_4h_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3405_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3069_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3251_ethusdt_1h_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3204_ethusdt_4h_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3236_ethusdt_30m_gp_min2_neg_zs24_eff_8_sub_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3051_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3425_ethusdt_1h_comp_heiken_ma_donchian_b_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3007_ethusdt_1h_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3220_ethusdt_1h_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3013_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2989_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3424_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3450_ethusdt_1h_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3407_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3035_ethusdt_1h_comp_heiken_ma_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3307_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3465_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3017_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3406_ethusdt_15m_gp_sub_ema20_ret_4_min2_gt0_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3377_xauusd_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3239_ethusdt_4h_liquidity_sweep_reversal_60_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3349_nasdaq_30m_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3348_nasdaq_4h_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3027_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3409_ethusdt_4h_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3459_ethusdt_4h_liquidity_sweep_reversal_24_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3008_ethusdt_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3456_ethusdt_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3522_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2998_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3038_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3132_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3528_nasdaq_1h_vwap_volume_dislocation_32_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3054_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3399_ethusdt_4h_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3232_ethusdt_1h_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3281_ethusdt_4h_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3238_ethusdt_30m_comp_kalman_eff_impulse_ef_agree_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3052_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3246_ethusdt_4h_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3507_nasdaq_4h_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3214_ethusdt_4h_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3057_ethusdt_30m_gp_min2_mul_tanh_fundz_21_t_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3175_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3243_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3443_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3467_ethusdt_1h_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3262_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3396_ethusdt_30m_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3339_nasdaq_1d_gp_min2_diff4_ret_32_ema20_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3506_nasdaq_30m_gp_sub_ema20_zs24_ret_8_min_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3172_xauusd_30m_gp_sub_ema20_ret_4_min2_gt0_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3481_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3011_ethusdt_4h_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3300_nasdaq_4h_kalman_efficiency_trend_40_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3384_xauusd_4h_liquidity_sweep_reversal_24_0_28_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3494_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3006_ethusdt_1d_gp_min2_min2_neg_ret_8_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3189_xauusd_4h_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3527_nasdaq_4h_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3241_ethusdt_1d_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3401_ethusdt_1d_hurst_variance_regime_8_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3210_ethusdt_1h_liquidity_sweep_reversal_24_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3299_nasdaq_1h_comp_asymmetric_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3065_ethusdt_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3227_ethusdt_5m_gp_mul_ema20_vsurge_20_sub_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3445_ethusdt_1d_hurst_variance_regime_8_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3061_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3186_xauusd_1d_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3372_xauusd_1h_gp_min2_diff4_ret_4_ema20_w_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3198_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3068_ethusdt_1d_hurst_variance_regime_8_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3037_ethusdt_4h_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3084_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3277_ethusdt_1h_gp_ema20_max2_add_volr_6_24_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2999_xauusd_30m_gp_mul_min2_gt10_ret_16_vol_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3048_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3476_nasdaq_4h_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3549_nasdaq_4h_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3323_nasdaq_4h_kalman_efficiency_trend_40_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3050_ethusdt_1d_hurst_variance_regime_8_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3254_ethusdt_1h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3015_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3020_ethusdt_4h_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3371_xauusd_4h_liquidity_sweep_reversal_16_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3190_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3075_ethusdt_1h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3046_ethusdt_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3072_ethusdt_4h_hurst_variance_regime_4_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3168_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3543_nasdaq_4h_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3466_ethusdt_1d_hurst_variance_regime_8_96_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3285_nasdaq_4h_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3422_ethusdt_30m_gp_add_ema20_wick_4_fundz_4_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3475_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3439_ethusdt_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3177_xauusd_4h_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3523_nasdaq_1h_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3421_ethusdt_1d_hurst_variance_regime_8_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3264_ethusdt_1h_comp_heiken_ma_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3129_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3496_nasdaq_1d_hurst_variance_regime_6_36_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3079_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3101_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3136_nasdaq_1h_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3417_ethusdt_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3141_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3268_ethusdt_1h_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3463_ethusdt_30m_gp_ema20_fundz_21_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3150_nasdaq_4h_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3275_ethusdt_1d_hurst_variance_regime_8_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3032_ethusdt_1d_hurst_variance_regime_8_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2981_xauusd_30m_gp_max2_min2_gt10_ret_16_vo_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3444_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3159_nasdaq_1h_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3511_nasdaq_4h_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3531_nasdaq_4h_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3395_ethusdt_1h_liquidity_sweep_reversal_24_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3218_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3026_ethusdt_1h_gp_mul_gt05_vsurge_20_min2_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3209_ethusdt_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3077_ethusdt_5m_gp_mul_mul_gt05_vsurge_20_w_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3514_nasdaq_4h_liquidity_sweep_reversal_40_0_38_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3135_nasdaq_4h_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3408_ethusdt_1h_vwap_volume_dislocation_20_1_6_1_25_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3326_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3274_ethusdt_30m_gp_max2_add_ret_16_wick_1_g_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3259_ethusdt_1d_hurst_variance_regime_8_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3301_nasdaq_1h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3427_ethusdt_1h_vwap_volume_dislocation_20_2_0_1_45_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3498_nasdaq_4h_liquidity_sweep_reversal_40_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3351_nasdaq_4h_liquidity_sweep_reversal_40_0_28_16_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3447_ethusdt_1h_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3320_nasdaq_1h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3500_nasdaq_15m_gp_ema20_min2_eff_16_ret_16_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3517_nasdaq_15m_gp_sub_ema20_ret_4_min2_gt0_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3103_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3140_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3545_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3338_nasdaq_4h_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3116_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3378_xauusd_15m_gp_mul_ema20_volr_6_24_sub_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3235_ethusdt_1d_hurst_variance_regime_8_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3120_nasdaq_4h_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3118_nasdaq_4h_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3334_nasdaq_1h_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3074_ethusdt_30m_gp_min2_gt05_vsurge_20_neg_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3455_ethusdt_30m_comp_hurst_vari_liquidity_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3428_ethusdt_30m_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3173_xauusd_1h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3111_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3403_ethusdt_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3213_ethusdt_1d_hurst_variance_regime_8_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2990_xauusd_4h_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3350_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3449_ethusdt_5m_gp_ema20_ret_32_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3145_nasdaq_4h_liquidity_sweep_reversal_40_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2996_xauusd_1h_gp_min2_diff4_eff_16_diff4_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3446_ethusdt_30m_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3388_xauusd_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3030_ethusdt_5m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3224_ethusdt_1h_hurst_variance_regime_3_36_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3413_ethusdt_5m_gp_ema20_min2_gt05_ret_32_r_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3182_xauusd_1h_comp_kalman_eff_liquidity_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3193_xauusd_4h_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3512_nasdaq_5m_gp_ema20_min2_eff_16_ret_32_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3247_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3016_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3502_nasdaq_4h_hurst_variance_regime_6_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3497_nasdaq_5m_gp_ema20_min2_mul_eff_16_re_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3355_nasdaq_1h_kalman_efficiency_trend_28_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3102_nasdaq_1h_gp_mul_ema20_ret_32_mul_gt0_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3012_ethusdt_5m_gp_min2_gt05_ret_4_min2_neg_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3108_nasdaq_1h_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3179_xauusd_15m_gp_ema8_min2_eff_8_sub_ret_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3332_nasdaq_4h_liquidity_sweep_reversal_60_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3025_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3534_nasdaq_4h_kalman_efficiency_trend_12_3_0_55_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3412_ethusdt_30m_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3537_nasdaq_1h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3468_ethusdt_15m_gp_min2_ema20_volr_8_32_min_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3501_nasdaq_1h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3488_nasdaq_4h_hurst_variance_regime_6_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3287_nasdaq_1h_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3005_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3100_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3126_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3452_ethusdt_1h_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3089_nasdaq_4h_gp_max2_fundz_21_mul_gt05_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3472_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2988_xauusd_15m_gp_min2_min2_neg_wick_4_vol_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3258_ethusdt_30m_comp_kalman_eff_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3495_nasdaq_30m_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3131_nasdaq_1h_comp_heiken_ma_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3298_nasdaq_4h_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3485_nasdaq_1h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3314_nasdaq_4h_liquidity_sweep_reversal_60_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3092_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3541_nasdaq_4h_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3130_nasdaq_4h_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3305_nasdaq_1h_gp_max2_min2_gt10_ret_16_ta_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3125_nasdaq_1h_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3109_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3147_nasdaq_4h_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3279_ethusdt_5m_gp_min2_min2_neg_fundz_21_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3117_nasdaq_30m_gp_sub_ema20_ret_4_max2_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3153_nasdaq_30m_gp_ema8_sub_wick_12_tanh_fu_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3088_nasdaq_1h_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3317_nasdaq_30m_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3503_nasdaq_1h_kalman_efficiency_trend_28_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3315_nasdaq_1h_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3504_nasdaq_30m_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3411_ethusdt_1h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3225_ethusdt_30m_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3341_nasdaq_4h_hurst_variance_regime_6_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3316_nasdaq_4h_hurst_variance_regime_6_72_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3124_nasdaq_5m_gp_min2_min2_gt05_volr_6_24_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3490_nasdaq_1h_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3142_nasdaq_1h_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3306_nasdaq_30m_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3353_nasdaq_1h_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3155_nasdaq_1h_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3133_nasdaq_30m_gp_sub_ret_8_mul_eff_16_tan_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3327_nasdaq_1h_comp_heiken_ma_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3095_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3433_ethusdt_1h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3034_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3519_nasdaq_4h_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3188_xauusd_15m_gp_mul_min2_gt10_ret_16_vol_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3337_nasdaq_1h_hurst_variance_regime_3_36_0_16_1_8_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3322_nasdaq_1h_hurst_variance_regime_3_36_0_12_1_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3360_nasdaq_1h_hurst_variance_regime_3_36_0_2_2_0_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3114_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3359_nasdaq_5m_gp_ema20_ltm05_add_ret_32_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3542_nasdaq_1h_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3176_xauusd_5m_gp_ema20_min2_diff4_ret_8_m_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3212_ethusdt_15m_gp_sub_ema20_wick_4_max2_gt_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3245_ethusdt_5m_gp_sub_ret_8_mul_gt05_volr_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3294_nasdaq_15m_gp_sub_ema20_ret_4_min2_add_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3249_ethusdt_15m_gp_sub_ema20_vsurge_20_max2_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3520_nasdaq_30m_gp_min2_ema20_ret_4_max2_gt_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3157_nasdaq_5m_gp_add_mul_min2_eff_32_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3333_nasdaq_30m_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3521_nasdaq_1h_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3524_nasdaq_30m_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3096_nasdaq_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3509_nasdaq_1h_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3230_ethusdt_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3484_nasdaq_1h_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3148_nasdaq_30m_comp_kalman_eff_ibs_revers_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3161_nasdaq_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3113_nasdaq_15m_gp_min2_neg_zs24_ret_4_sub_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3265_ethusdt_15m_gp_sub_gt05_ret_4_max2_gt05_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3544_nasdaq_5m_gp_min2_diff4_sub_vsurge_36_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3329_nasdaq_15m_gp_sub_min2_neg_eff_16_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3347_nasdaq_15m_gp_min2_diff4_wick_4_ema20_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3146_nasdaq_15m_gp_zs24_min2_max2_eff_16_re_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3295_nasdaq_1h_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3344_nasdaq_5m_gp_diff4_add_neg_ret_32_tan_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3313_nasdaq_15m_gp_sub_min2_neg_ret_4_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3049_ethusdt_15m_gp_min2_gt10_wick_4_max2_vs_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3311_nasdaq_5m_gp_sub_min2_neg_wick_4_volr_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3143_nasdaq_5m_gp_sub_ret_8_mul_neg_eff_16_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3325_nasdaq_5m_gp_sub_gt05_ret_32_mul_gt05_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3191_xauusd_5m_gp_diff4_max2_min2_ret_16_v_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3110_nasdaq_5m_gp_max2_sub_wick_1_fundz_42_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3296_nasdaq_5m_gp_sub_vsurge_12_min2_gt05_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
