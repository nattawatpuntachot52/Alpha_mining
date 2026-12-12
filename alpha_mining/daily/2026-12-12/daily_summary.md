# Alpha_mining — Alpha Mining Daily Summary (2026-12-12)

- **Generated (UTC):** `2026-12-12T00:36:05Z`
- **Models Tested Today:** `185` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 25) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `3161`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=3161` trials = `1.010837`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-12 — 185 โมเดล)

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

- `alpha_3098_nasdaq_4h_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3134_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3115_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3093_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3149_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3112_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_so`: เหตุผล `TRADES_LT_30`
- `alpha_3127_nasdaq_1d_comp_hurst_vari_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3028_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3036_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3003_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3104_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3059_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3063_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_3160_nasdaq_1d_comp_rsi_regime_donchian_b_filter_so`: เหตุผล `TRADES_LT_30`
- `alpha_3041_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3021_ethusdt_1d_comp_heiken_ma_impulse_ef_agree_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3087_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_3080_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3119_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_3018_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3094_nasdaq_5m_gp_ema20_min2_eff_8_sub_ret_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_2997_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3122_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_2982_xauusd_1d_kalman_efficiency_trend_12_5_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_3010_ethusdt_1h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3081_ethusdt_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_2979_xauusd_1d_asymmetric_semivariance_36_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_3073_ethusdt_1h_kalman_efficiency_trend_18_5_0_4_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_3085_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30`
- `alpha_3139_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_so`: เหตุผล `TRADES_LT_30`
- `alpha_3053_ethusdt_1h_kalman_efficiency_trend_18_5_0_25_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3071_ethusdt_1d_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3055_ethusdt_4h_hurst_variance_regime_6_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_3029_ethusdt_1h_liquidity_sweep_reversal_16_0_38_16_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_2993_xauusd_1d_asymmetric_semivariance_36_0_42_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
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
- `alpha_3045_ethusdt_5m_gp_min2_neg_zs24_eff_8_sub_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3106_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3154_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3091_nasdaq_4h_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2986_xauusd_1d_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3144_nasdaq_4h_vwap_volume_dislocation_72_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3047_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3044_ethusdt_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3070_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2983_xauusd_4h_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3086_nasdaq_30m_comp_kalman_eff_vwap_volum_filter_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3156_nasdaq_4h_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3022_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3097_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3158_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3042_ethusdt_1h_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3060_ethusdt_1h_liquidity_sweep_reversal_24_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3067_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_so`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3043_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3000_xauusd_1d_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3123_nasdaq_1h_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3121_nasdaq_30m_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3033_ethusdt_4h_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3039_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3023_ethusdt_1h_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3069_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3051_ethusdt_4h_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3007_ethusdt_1h_kalman_efficiency_trend_18_3_0_55_3_30_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3013_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2989_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3035_ethusdt_1h_comp_heiken_ma_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3017_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3027_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3008_ethusdt_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2998_xauusd_4h_liquidity_sweep_reversal_16_0_38_10_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3038_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3132_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3054_ethusdt_30m_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3052_ethusdt_1d_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3057_ethusdt_30m_gp_min2_mul_tanh_fundz_21_t_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3011_ethusdt_4h_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3006_ethusdt_1d_gp_min2_min2_neg_ret_8_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3065_ethusdt_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3061_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3068_ethusdt_1d_hurst_variance_regime_8_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3037_ethusdt_4h_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3084_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2999_xauusd_30m_gp_mul_min2_gt10_ret_16_vol_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3048_ethusdt_1h_liquidity_sweep_reversal_24_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3050_ethusdt_1d_hurst_variance_regime_8_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3015_ethusdt_1h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3020_ethusdt_4h_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3075_ethusdt_1h_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3046_ethusdt_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3072_ethusdt_4h_hurst_variance_regime_4_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3129_nasdaq_4h_asymmetric_semivariance_60_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3079_ethusdt_1h_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3101_nasdaq_1d_comp_heiken_ma_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3136_nasdaq_1h_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3141_nasdaq_4h_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3150_nasdaq_4h_kalman_efficiency_trend_40_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3032_ethusdt_1d_hurst_variance_regime_8_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2981_xauusd_30m_gp_max2_min2_gt10_ret_16_vo_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3159_nasdaq_1h_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3026_ethusdt_1h_gp_mul_gt05_vsurge_20_min2_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3077_ethusdt_5m_gp_mul_mul_gt05_vsurge_20_w_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3135_nasdaq_4h_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3103_nasdaq_4h_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3140_nasdaq_30m_comp_kalman_eff_liquidity_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3116_nasdaq_4h_asymmetric_semivariance_36_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3120_nasdaq_4h_kalman_efficiency_trend_40_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3118_nasdaq_4h_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3074_ethusdt_30m_gp_min2_gt05_vsurge_20_neg_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3111_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2990_xauusd_4h_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3145_nasdaq_4h_liquidity_sweep_reversal_40_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2996_xauusd_1h_gp_min2_diff4_eff_16_diff4_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3030_ethusdt_5m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3016_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3102_nasdaq_1h_gp_mul_ema20_ret_32_mul_gt0_0_3_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3012_ethusdt_5m_gp_min2_gt05_ret_4_min2_neg_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3108_nasdaq_1h_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3025_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3005_ethusdt_30m_comp_kalman_eff_vwap_volum_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3100_nasdaq_4h_kalman_efficiency_trend_12_3_0_4_3_30_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3126_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3089_nasdaq_4h_gp_max2_fundz_21_mul_gt05_v_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_2988_xauusd_15m_gp_min2_min2_neg_wick_4_vol_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3131_nasdaq_1h_comp_heiken_ma_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3092_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3130_nasdaq_4h_hurst_variance_regime_6_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3125_nasdaq_1h_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3109_nasdaq_4h_vwap_volume_dislocation_72_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3147_nasdaq_4h_hurst_variance_regime_6_48_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3117_nasdaq_30m_gp_sub_ema20_ret_4_max2_ret_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3153_nasdaq_30m_gp_ema8_sub_wick_12_tanh_fu_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3088_nasdaq_1h_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3124_nasdaq_5m_gp_min2_min2_gt05_volr_6_24_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3142_nasdaq_1h_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3155_nasdaq_1h_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3133_nasdaq_30m_gp_sub_ret_8_mul_eff_16_tan_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3095_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3034_ethusdt_15m_gp_min2_min2_neg_fundz_21_v_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3114_nasdaq_1h_comp_heiken_ma_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3157_nasdaq_5m_gp_add_mul_min2_eff_32_ret_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3096_nasdaq_15m_gp_min2_diff4_sub_ret_32_ef_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3148_nasdaq_30m_comp_kalman_eff_ibs_revers_dip_in_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3161_nasdaq_15m_gp_sub_min2_neg_vsurge_36_v_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3113_nasdaq_15m_gp_min2_neg_zs24_ret_4_sub_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3146_nasdaq_15m_gp_zs24_min2_max2_eff_16_re_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3049_ethusdt_15m_gp_min2_gt10_wick_4_max2_vs_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3143_nasdaq_5m_gp_sub_ret_8_mul_neg_eff_16_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_3110_nasdaq_5m_gp_max2_sub_wick_1_fundz_42_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
