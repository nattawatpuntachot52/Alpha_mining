# Alpha_mining — Alpha Mining Daily Summary (2026-12-04)

- **Generated (UTC):** `2026-12-04T20:46:01Z`
- **Models Tested Today:** `383` (`ETHUSDT`: 160, `NASDAQ`: 160, `XAUUSD`: 63) | **Rounds:** `[1, 2]` | **Cumulative Trials (`N_trials`):** `1039`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=1039` trials = `0.857904`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-04 — 383 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_657_xauusd_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 4h | long_only | +4.4% | +0.9% | 17.4% | 0.14 | 0.48 | -0.20 | -5.2% | 170 | 64.7% | 1.09 | +103.9% |
| `alpha_658_xauusd_4h_hurst_variance_regime_3_36_0_16_1_8_lo` | XAUUSD | 4h | long_only | -23.6% | -5.2% | 30.3% | -0.62 | -0.90 | -0.35 | -6.8% | 570 | 42.5% | 0.82 | +103.9% |
| `alpha_659_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 4h | long_only | +0.7% | +0.1% | 11.4% | 0.06 | -0.25 | 0.44 | +6.0% | 154 | 57.1% | 1.03 | +103.9% |
| `alpha_660_xauusd_4h_kalman_efficiency_trend_12_3_0_4_3_30_lo` | XAUUSD | 4h | long_only | +34.8% | +6.2% | 15.0% | 0.57 | 0.44 | 0.80 | +17.8% | 122 | 41.8% | 1.47 | +103.9% |
| `alpha_661_xauusd_4h_liquidity_sweep_reversal_16_0_28_10_lo` | XAUUSD | 4h | long_only | +11.8% | +2.3% | 15.0% | 0.28 | 0.65 | -0.29 | -6.2% | 249 | 54.6% | 1.12 | +103.9% |
| `alpha_662_xauusd_4h_comp_kalman_eff_vwap_volum_dip_in_lo` | XAUUSD | 4h | long_only | +8.3% | +1.6% | 6.1% | 0.45 | 0.44 | 0.51 | +3.8% | 14 | 42.9% | 2.07 | +103.9% |
| `alpha_663_xauusd_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 4h | long_only | +4.5% | +0.9% | 16.1% | 0.14 | 0.33 | -0.03 | -2.0% | 141 | 61.0% | 1.10 | +103.9% |
| `alpha_664_xauusd_4h_hurst_variance_regime_3_36_0_16_1_8_ls` | XAUUSD | 4h | long_short | -54.0% | -14.4% | 56.4% | -1.27 | -1.35 | -1.29 | -28.1% | 1,142 | 41.8% | 0.76 | +103.9% |
| `alpha_665_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 4h | long_short | -30.9% | -7.1% | 39.8% | -0.65 | -0.73 | -0.63 | -14.6% | 321 | 53.9% | 0.76 | +103.9% |
| `alpha_666_xauusd_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | XAUUSD | 4h | long_short | +35.1% | +6.2% | 19.8% | 0.48 | 0.07 | 1.09 | +34.3% | 217 | 38.7% | 1.28 | +103.9% |
| `alpha_667_xauusd_4h_liquidity_sweep_reversal_16_0_28_10_ls` | XAUUSD | 4h | long_short | -35.3% | -8.3% | 53.6% | -0.56 | -0.27 | -1.06 | -25.9% | 514 | 51.6% | 0.84 | +103.9% |
| `alpha_668_xauusd_4h_comp_kalman_eff_vwap_volum_dip_in_ls` | XAUUSD | 4h | long_short | +1.1% | +0.2% | 8.6% | 0.07 | 0.02 | 0.15 | +1.1% | 23 | 30.4% | 1.09 | +103.9% |
| `alpha_669_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_lo` | XAUUSD | 4h | long_only | -6.5% | -1.3% | 19.2% | -0.07 | 0.10 | -0.37 | -8.0% | 445 | 41.6% | 0.97 | +103.9% |
| `alpha_670_xauusd_4h_hurst_variance_regime_3_36_0_2_2_0_lo` | XAUUSD | 4h | long_only | -19.1% | -4.2% | 27.8% | -0.56 | -1.19 | 0.19 | +2.2% | 437 | 40.0% | 0.82 | +103.9% |
| `alpha_671_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 4h | long_only | +4.4% | +0.9% | 6.4% | 0.27 | 1.03 | -0.51 | -4.0% | 62 | 61.3% | 1.25 | +103.9% |
| `alpha_672_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_lo` | XAUUSD | 4h | long_only | +58.9% | +9.7% | 15.6% | 0.92 | 0.71 | 1.31 | +29.0% | 96 | 43.8% | 2.24 | +103.9% |
| `alpha_673_xauusd_4h_liquidity_sweep_reversal_16_0_28_16_lo` | XAUUSD | 4h | long_only | +15.4% | +2.9% | 20.1% | 0.30 | 0.47 | 0.06 | -0.4% | 211 | 55.9% | 1.14 | +103.9% |
| `alpha_674_xauusd_4h_comp_kalman_eff_vwap_volum_filter_lo` | XAUUSD | 4h | long_only | +13.2% | +2.5% | 13.2% | 0.32 | -0.10 | 0.96 | +17.2% | 212 | 52.4% | 1.17 | +103.9% |
| `alpha_675_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_lo` | XAUUSD | 4h | long_only | -16.5% | -3.5% | 28.3% | -0.37 | -0.00 | -1.09 | -15.4% | 259 | 44.0% | 0.82 | +103.9% |
| `alpha_676_xauusd_4h_hurst_variance_regime_3_36_0_2_2_0_ls` | XAUUSD | 4h | long_short | -53.0% | -14.0% | 56.9% | -1.52 | -1.76 | -1.26 | -22.2% | 869 | 37.9% | 0.69 | +103.9% |
| `alpha_677_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 4h | long_short | -6.9% | -1.4% | 17.4% | -0.19 | 0.52 | -1.01 | -13.9% | 130 | 53.9% | 0.87 | +103.9% |
| `alpha_678_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | XAUUSD | 4h | long_short | +68.7% | +11.0% | 20.2% | 0.85 | 0.44 | 1.47 | +45.8% | 166 | 41.6% | 1.71 | +103.9% |
| `alpha_679_xauusd_4h_liquidity_sweep_reversal_16_0_28_16_ls` | XAUUSD | 4h | long_short | -40.6% | -9.9% | 54.5% | -0.57 | -0.24 | -1.10 | -31.0% | 448 | 53.6% | 0.84 | +103.9% |
| `alpha_680_xauusd_4h_comp_kalman_eff_vwap_volum_filter_ls` | XAUUSD | 4h | long_short | +9.7% | +1.9% | 18.9% | 0.22 | -0.18 | 0.75 | +17.3% | 371 | 48.8% | 1.08 | +103.9% |
| `alpha_681_xauusd_4h_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 4h | long_only | +17.0% | +3.2% | 15.6% | 0.39 | -0.29 | 1.24 | +26.1% | 201 | 32.3% | 1.28 | +103.9% |
| `alpha_682_xauusd_4h_hurst_variance_regime_3_48_0_12_1_6_lo` | XAUUSD | 4h | long_only | -34.5% | -8.1% | 36.6% | -0.90 | -0.64 | -1.31 | -22.8% | 625 | 42.2% | 0.76 | +103.9% |
| `alpha_683_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti` | XAUUSD | 4h | long_only | +4.7% | +0.9% | 7.7% | 0.22 | 0.94 | -0.43 | -5.0% | 62 | 61.3% | 1.22 | +103.9% |
| `alpha_684_xauusd_4h_kalman_efficiency_trend_12_5_0_25_3_30_lo` | XAUUSD | 4h | long_only | +28.6% | +5.2% | 23.5% | 0.45 | 0.47 | 0.43 | +9.2% | 144 | 42.4% | 1.30 | +103.9% |
| `alpha_685_ethusdt_4h_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -98.2% | -55.4% | 98.7% | -1.64 | -1.12 | -2.84 | -86.7% | 1,513 | 40.8% | 0.74 | -60.4% |
| `alpha_686_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 4h | long_short | -88.7% | -35.4% | 90.6% | -1.15 | -1.32 | -0.73 | -34.3% | 402 | 50.8% | 0.70 | -60.4% |
| `alpha_687_ethusdt_4h_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +78.3% | +12.3% | 57.9% | 0.48 | 0.75 | -0.19 | -28.4% | 287 | 32.8% | 1.22 | -60.4% |
| `alpha_688_ethusdt_4h_liquidity_sweep_reversal_16_0_28_6_ls` | ETHUSDT | 4h | long_short | -50.2% | -13.0% | 71.8% | -0.05 | 0.25 | -0.80 | -50.8% | 621 | 56.8% | 0.99 | -60.4% |
| `alpha_689_ethusdt_4h_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 4h | long_short | +71.3% | +11.4% | 26.6% | 0.61 | 0.70 | 0.36 | +7.0% | 74 | 58.1% | 1.46 | -60.4% |
| `alpha_690_ethusdt_4h_hurst_variance_regime_3_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -84.1% | -30.8% | 86.2% | -0.94 | -0.44 | -2.21 | -67.2% | 759 | 41.1% | 0.78 | -60.4% |
| `alpha_691_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 4h | long_only | -61.8% | -17.5% | 69.2% | -0.63 | -0.84 | -0.15 | -10.3% | 218 | 52.3% | 0.76 | -60.4% |
| `alpha_692_ethusdt_4h_kalman_efficiency_trend_12_3_0_25_3_30_lo` | ETHUSDT | 4h | long_only | -17.2% | -3.7% | 57.1% | 0.08 | 0.34 | -0.59 | -32.2% | 150 | 26.0% | 1.08 | -60.4% |
| `alpha_693_ethusdt_4h_liquidity_sweep_reversal_16_0_28_6_lo` | ETHUSDT | 4h | long_only | -53.2% | -14.1% | 68.3% | -0.22 | -0.16 | -0.37 | -24.5% | 307 | 55.0% | 0.91 | -60.4% |
| `alpha_694_ethusdt_4h_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 4h | long_only | +34.7% | +6.2% | 19.8% | 0.48 | 0.51 | 0.40 | +6.3% | 36 | 55.6% | 1.51 | -60.4% |
| `alpha_695_ethusdt_4h_hurst_variance_regime_3_36_0_16_1_8_ls` | ETHUSDT | 4h | long_short | -94.0% | -43.2% | 95.5% | -1.31 | -0.78 | -2.62 | -78.1% | 1,179 | 40.1% | 0.76 | -60.4% |
| `alpha_696_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 4h | long_short | -89.2% | -36.0% | 93.3% | -0.90 | -0.96 | -0.75 | -43.9% | 369 | 56.6% | 0.74 | -60.4% |
| `alpha_697_ethusdt_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +51.7% | +8.7% | 50.8% | 0.41 | 0.54 | 0.09 | -9.0% | 231 | 34.2% | 1.20 | -60.4% |
| `alpha_698_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_ls` | ETHUSDT | 4h | long_short | -81.8% | -28.9% | 91.3% | -0.31 | -0.28 | -0.38 | -43.5% | 513 | 58.5% | 0.92 | -60.4% |
| `alpha_699_ethusdt_4h_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 4h | long_short | +30.4% | +5.5% | 19.9% | 0.49 | 0.61 | -0.02 | -0.4% | 26 | 53.9% | 1.65 | -60.4% |
| `alpha_700_ethusdt_4h_hurst_variance_regime_3_36_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -69.0% | -20.9% | 74.5% | -0.68 | -0.14 | -2.08 | -58.3% | 602 | 39.7% | 0.82 | -60.4% |
| `alpha_701_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 4h | long_only | -59.7% | -16.6% | 72.4% | -0.41 | -0.38 | -0.46 | -26.9% | 202 | 54.0% | 0.81 | -60.4% |
| `alpha_702_ethusdt_4h_kalman_efficiency_trend_12_3_0_4_3_30_lo` | ETHUSDT | 4h | long_only | +2.6% | +0.5% | 46.8% | 0.18 | 0.31 | -0.21 | -13.9% | 118 | 28.0% | 1.15 | -60.4% |
| `alpha_703_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_lo` | ETHUSDT | 4h | long_only | -48.8% | -12.5% | 70.5% | -0.08 | -0.01 | -0.25 | -25.5% | 251 | 60.2% | 0.96 | -60.4% |
| `alpha_704_ethusdt_4h_comp_kalman_eff_vwap_volum_dip_in_lo` | ETHUSDT | 4h | long_only | +11.2% | +2.1% | 16.3% | 0.27 | 0.31 | 0.17 | +0.7% | 15 | 46.7% | 1.43 | -60.4% |
| `alpha_705_ethusdt_4h_hurst_variance_regime_3_36_0_2_2_0_ls` | ETHUSDT | 4h | long_short | -89.0% | -35.8% | 92.4% | -1.26 | -0.96 | -1.97 | -62.4% | 883 | 37.6% | 0.74 | -60.4% |
| `alpha_706_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 4h | long_short | -59.2% | -16.4% | 67.0% | -0.74 | -0.82 | -0.52 | -13.8% | 166 | 54.8% | 0.70 | -60.4% |
| `alpha_707_ethusdt_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +22.9% | +4.2% | 47.7% | 0.32 | 0.41 | 0.06 | -8.8% | 191 | 32.5% | 1.17 | -60.4% |
| `alpha_708_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_ls` | ETHUSDT | 4h | long_short | -82.7% | -29.6% | 93.0% | -0.23 | -0.31 | -0.04 | -27.0% | 450 | 62.0% | 0.94 | -60.4% |
| `alpha_709_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 4h | long_short | -13.3% | -2.8% | 57.1% | 0.13 | 0.05 | 0.33 | +8.7% | 378 | 42.9% | 1.05 | -60.4% |
| `alpha_710_ethusdt_4h_hurst_variance_regime_3_36_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -62.5% | -17.8% | 71.5% | -0.72 | -0.52 | -1.23 | -35.5% | 435 | 36.3% | 0.78 | -60.4% |
| `alpha_711_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 4h | long_only | -33.1% | -7.7% | 46.9% | -0.42 | -0.62 | 0.25 | +3.3% | 91 | 55.0% | 0.76 | -60.4% |
| `alpha_712_ethusdt_4h_kalman_efficiency_trend_12_3_0_55_3_30_lo` | ETHUSDT | 4h | long_only | +16.5% | +3.1% | 42.8% | 0.25 | 0.28 | 0.17 | +1.5% | 99 | 27.3% | 1.20 | -60.4% |
| `alpha_713_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_lo` | ETHUSDT | 4h | long_only | -34.2% | -8.0% | 64.1% | 0.08 | 0.15 | -0.12 | -20.6% | 224 | 59.4% | 1.04 | -60.4% |
| `alpha_714_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | -21.0% | -4.6% | 55.3% | -0.05 | 0.05 | -0.31 | -14.7% | 186 | 39.8% | 0.98 | -60.4% |
| `alpha_715_ethusdt_4h_hurst_variance_regime_3_48_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -95.9% | -47.3% | 96.8% | -1.31 | -1.16 | -1.64 | -70.0% | 1,378 | 39.8% | 0.77 | -60.4% |
| `alpha_716_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 4h | long_short | -71.2% | -22.1% | 78.4% | -0.86 | -1.00 | -0.47 | -17.9% | 161 | 59.6% | 0.68 | -60.4% |
| `alpha_717_ethusdt_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +79.8% | +12.5% | 58.1% | 0.48 | 0.74 | -0.15 | -27.6% | 297 | 32.0% | 1.21 | -60.4% |
| `alpha_718_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_ls` | ETHUSDT | 4h | long_short | -67.2% | -20.0% | 79.5% | -0.28 | -0.11 | -0.70 | -45.4% | 566 | 53.7% | 0.92 | -60.4% |
| `alpha_719_ethusdt_4h_comp_kalman_eff_donchian_b_filter_ls` | ETHUSDT | 4h | long_short | +48.2% | +8.2% | 55.2% | 0.41 | 0.41 | 0.40 | +12.1% | 212 | 36.8% | 1.21 | -60.4% |
| `alpha_720_ethusdt_4h_hurst_variance_regime_3_48_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -66.0% | -19.4% | 76.8% | -0.54 | -0.61 | -0.39 | -21.2% | 677 | 39.7% | 0.85 | -60.4% |
| `alpha_721_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | ETHUSDT | 4h | long_only | -40.3% | -9.8% | 54.9% | -0.44 | -0.58 | -0.08 | -4.1% | 87 | 60.9% | 0.76 | -60.4% |
| `alpha_722_ethusdt_4h_kalman_efficiency_trend_12_5_0_25_3_30_lo` | ETHUSDT | 4h | long_only | -33.2% | -7.8% | 60.6% | -0.02 | 0.24 | -0.69 | -37.3% | 156 | 25.0% | 1.04 | -60.4% |
| `alpha_723_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_lo` | ETHUSDT | 4h | long_only | -58.0% | -16.0% | 70.2% | -0.34 | -0.35 | -0.33 | -22.2% | 278 | 53.2% | 0.86 | -60.4% |
| `alpha_724_ethusdt_4h_comp_kalman_eff_donchian_b_filter_lo` | ETHUSDT | 4h | long_only | +16.7% | +3.1% | 49.4% | 0.26 | 0.33 | 0.08 | -4.2% | 110 | 35.5% | 1.20 | -60.4% |
| `alpha_725_ethusdt_4h_hurst_variance_regime_3_48_0_16_1_8_ls` | ETHUSDT | 4h | long_short | -89.7% | -36.6% | 91.5% | -1.16 | -0.65 | -2.41 | -72.2% | 1,004 | 38.9% | 0.78 | -60.4% |
| `alpha_726_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 4h | long_short | -32.1% | -7.5% | 39.0% | -0.58 | -0.70 | -0.11 | -1.3% | 56 | 57.1% | 0.63 | -60.4% |
| `alpha_727_ethusdt_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +65.5% | +10.6% | 52.6% | 0.45 | 0.65 | -0.06 | -20.3% | 258 | 32.6% | 1.21 | -60.4% |
| `alpha_728_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_ls` | ETHUSDT | 4h | long_short | -83.9% | -30.7% | 93.2% | -0.40 | -0.41 | -0.39 | -41.8% | 478 | 56.7% | 0.89 | -60.4% |
| `alpha_729_ethusdt_4h_comp_kalman_eff_ibs_revers_dip_in_ls` | ETHUSDT | 4h | long_short | -43.6% | -10.8% | 79.1% | -0.09 | 0.05 | -0.42 | -30.3% | 727 | 53.8% | 0.97 | -60.4% |
| `alpha_730_ethusdt_4h_hurst_variance_regime_3_48_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -58.5% | -16.1% | 66.1% | -0.57 | -0.29 | -1.37 | -38.5% | 492 | 38.4% | 0.84 | -60.4% |
| `alpha_731_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 4h | long_only | -29.8% | -6.8% | 36.6% | -0.67 | -0.82 | -0.12 | -1.1% | 32 | 56.2% | 0.49 | -60.4% |
| `alpha_732_ethusdt_4h_kalman_efficiency_trend_12_5_0_4_3_30_lo` | ETHUSDT | 4h | long_only | -14.8% | -3.1% | 58.5% | 0.09 | 0.32 | -0.54 | -28.6% | 131 | 25.2% | 1.10 | -60.4% |
| `alpha_733_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_lo` | ETHUSDT | 4h | long_only | -42.2% | -10.4% | 68.4% | -0.06 | 0.02 | -0.23 | -24.1% | 229 | 59.8% | 0.97 | -60.4% |
| `alpha_734_ethusdt_4h_comp_kalman_eff_ibs_revers_dip_in_lo` | ETHUSDT | 4h | long_only | -30.8% | -7.1% | 49.6% | -0.25 | 0.05 | -0.96 | -27.7% | 338 | 57.7% | 0.92 | -60.4% |
| `alpha_735_ethusdt_4h_hurst_variance_regime_3_48_0_2_2_0_ls` | ETHUSDT | 4h | long_short | -77.0% | -25.5% | 80.9% | -0.90 | -0.47 | -1.93 | -58.4% | 688 | 38.2% | 0.78 | -60.4% |
| `alpha_736_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 4h | long_short | -48.5% | -12.4% | 55.4% | -0.86 | -0.80 | -1.10 | -17.9% | 55 | 56.4% | 0.54 | -60.4% |
| `alpha_737_ethusdt_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +36.0% | +6.4% | 57.3% | 0.37 | 0.61 | -0.24 | -27.9% | 225 | 33.8% | 1.18 | -60.4% |
| `alpha_738_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_ls` | ETHUSDT | 4h | long_short | -77.1% | -25.5% | 93.0% | -0.17 | -0.30 | 0.14 | -13.6% | 418 | 61.2% | 0.95 | -60.4% |
| `alpha_739_ethusdt_4h_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 4h | long_short | +202.3% | +24.8% | 43.8% | 0.76 | 0.91 | 0.37 | +11.0% | 308 | 43.8% | 1.32 | -60.4% |
| `alpha_740_ethusdt_4h_hurst_variance_regime_3_48_0_2_2_0_lo` | ETHUSDT | 4h | long_only | -25.4% | -5.7% | 42.3% | -0.17 | 0.04 | -0.77 | -21.4% | 344 | 37.5% | 0.94 | -60.4% |
| `alpha_741_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 4h | long_only | -39.0% | -9.4% | 45.5% | -0.81 | -0.68 | -1.13 | -17.7% | 31 | 58.1% | 0.47 | -60.4% |
| `alpha_742_ethusdt_4h_kalman_efficiency_trend_12_5_0_55_3_30_lo` | ETHUSDT | 4h | long_only | +5.5% | +1.1% | 58.4% | 0.20 | 0.50 | -0.62 | -29.6% | 113 | 26.6% | 1.16 | -60.4% |
| `alpha_743_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_lo` | ETHUSDT | 4h | long_only | -25.1% | -5.6% | 60.6% | 0.11 | 0.16 | -0.03 | -15.0% | 209 | 58.9% | 1.05 | -60.4% |
| `alpha_744_ethusdt_4h_comp_kalman_eff_impulse_ef_agree_lo` | ETHUSDT | 4h | long_only | +43.7% | +7.5% | 44.5% | 0.41 | 0.58 | -0.05 | -5.8% | 147 | 42.9% | 1.23 | -60.4% |
| `alpha_745_ethusdt_4h_hurst_variance_regime_3_72_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -93.0% | -41.2% | 94.7% | -1.21 | -1.01 | -1.69 | -65.1% | 1,159 | 40.4% | 0.78 | -60.4% |
| `alpha_746_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 4h | long_short | -94.0% | -43.1% | 95.0% | -1.50 | -1.69 | -1.02 | -43.4% | 343 | 46.4% | 0.61 | -60.4% |
| `alpha_747_ethusdt_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +6.3% | +1.2% | 51.0% | 0.31 | 0.44 | -0.03 | -21.5% | 293 | 33.5% | 1.13 | -60.4% |
| `alpha_748_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_ls` | ETHUSDT | 4h | long_short | -52.8% | -14.0% | 68.4% | -0.12 | 0.24 | -0.96 | -53.8% | 484 | 56.2% | 0.97 | -60.4% |
| `alpha_749_ethusdt_4h_comp_hurst_vari_liquidity_dip_in_ls` | ETHUSDT | 4h | long_short | -89.0% | -35.7% | 92.0% | -0.73 | -0.52 | -1.20 | -62.8% | 338 | 50.9% | 0.77 | -60.4% |
| `alpha_750_ethusdt_4h_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 4h | long_only | +103.1% | +15.2% | 16.3% | 0.99 | 1.30 | 0.12 | +1.1% | 113 | 46.0% | 1.93 | -60.4% |
| `alpha_751_ethusdt_4h_hurst_variance_regime_3_72_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -72.0% | -22.5% | 76.2% | -0.78 | -0.78 | -0.78 | -28.4% | 570 | 39.8% | 0.79 | -60.4% |
| `alpha_752_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 4h | long_only | -78.4% | -26.4% | 83.7% | -1.06 | -1.41 | -0.09 | -6.6% | 180 | 45.6% | 0.61 | -60.4% |
| `alpha_753_ethusdt_4h_kalman_efficiency_trend_12_8_0_25_3_30_lo` | ETHUSDT | 4h | long_only | -33.4% | -7.8% | 58.3% | -0.00 | 0.18 | -0.46 | -31.0% | 150 | 28.7% | 1.04 | -60.4% |
| `alpha_754_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_lo` | ETHUSDT | 4h | long_only | -49.5% | -12.8% | 60.8% | -0.23 | -0.18 | -0.36 | -22.6% | 239 | 54.4% | 0.90 | -60.4% |
| `alpha_755_ethusdt_4h_comp_hurst_vari_liquidity_dip_in_lo` | ETHUSDT | 4h | long_only | -74.5% | -24.0% | 77.5% | -0.59 | -0.63 | -0.50 | -31.2% | 161 | 49.7% | 0.72 | -60.4% |
| `alpha_756_ethusdt_4h_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 4h | long_only | +83.9% | +13.0% | 38.9% | 0.61 | 0.74 | 0.30 | +6.8% | 167 | 28.7% | 1.40 | -60.4% |
| `alpha_757_ethusdt_4h_hurst_variance_regime_3_72_0_16_1_8_ls` | ETHUSDT | 4h | long_short | -84.0% | -30.7% | 87.3% | -1.04 | -0.73 | -1.80 | -58.3% | 746 | 38.3% | 0.76 | -60.4% |
| `alpha_758_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 4h | long_short | -94.2% | -43.5% | 95.9% | -1.27 | -1.49 | -0.75 | -42.1% | 294 | 51.7% | 0.66 | -60.4% |
| `alpha_759_ethusdt_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +154.2% | +20.5% | 46.5% | 0.61 | 0.85 | 0.03 | -16.7% | 255 | 34.9% | 1.29 | -60.4% |
| `alpha_760_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_ls` | ETHUSDT | 4h | long_short | -76.2% | -25.0% | 87.5% | -0.26 | -0.13 | -0.58 | -49.1% | 401 | 60.4% | 0.92 | -60.4% |
| `alpha_761_ethusdt_4h_comp_hurst_vari_vwap_volum_dip_in_ls` | ETHUSDT | 4h | long_short | -91.9% | -39.5% | 94.9% | -1.05 | -1.02 | -1.10 | -56.0% | 214 | 47.7% | 0.63 | -60.4% |
| `alpha_762_ethusdt_4h_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 4h | long_only | +110.0% | +16.0% | 40.4% | 0.76 | 0.97 | 0.30 | +6.6% | 140 | 35.0% | 1.56 | -60.4% |
| `alpha_763_ethusdt_4h_hurst_variance_regime_3_72_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -35.8% | -8.5% | 46.2% | -0.28 | -0.03 | -0.96 | -27.8% | 368 | 39.7% | 0.90 | -60.4% |
| `alpha_764_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 4h | long_only | -78.7% | -26.6% | 85.7% | -0.87 | -1.05 | -0.40 | -20.5% | 155 | 47.7% | 0.67 | -60.4% |
| `alpha_765_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_ls` | NASDAQ | 1d | long_short | +4.1% | +6.2% | 3.6% | 0.68 | -1.50 | 2.35 | +7.4% | 3 | 66.7% | 2.36 | +12.8% |
| `alpha_766_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 4h | long_short | -13.2% | -19.3% | 19.3% | -1.14 | -2.48 | 1.58 | +5.8% | 248 | 30.6% | 0.84 | +12.6% |
| `alpha_767_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_lo` | NASDAQ | 1d | long_only | -0.7% | -1.1% | 10.3% | -0.01 | 0.80 | -0.94 | -4.0% | 10 | 60.0% | 0.97 | +12.8% |
| `alpha_768_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | -0.4% | -0.5% | 7.5% | 0.02 | 0.97 | -1.12 | -4.2% | 3 | 66.7% | 1.00 | +12.8% |
| `alpha_769_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo` | NASDAQ | 1d | long_only | -0.9% | -1.4% | 10.9% | -0.07 | 0.49 | -1.78 | -3.2% | 3 | 33.3% | 0.88 | +12.8% |
| `alpha_770_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_lo` | NASDAQ | 1d | long_only | +7.1% | +10.9% | 6.6% | 0.94 | 1.63 | 0.60 | +1.9% | 3 | 66.7% | 6.24 | +12.8% |
| `alpha_771_nasdaq_1d_comp_asymmetric_liquidity_dip_in_lo` | NASDAQ | 1d | long_only | -0.8% | -1.2% | 4.2% | -0.13 | -0.16 | -0.12 | -0.4% | 3 | 33.3% | 0.89 | +12.8% |
| `alpha_772_nasdaq_4h_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 4h | long_short | -18.9% | -27.2% | 23.8% | -1.81 | -2.21 | -0.92 | -3.3% | 175 | 28.6% | 0.70 | +12.6% |
| `alpha_773_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_ls` | NASDAQ | 1d | long_short | -7.3% | -10.9% | 18.0% | -0.63 | 0.78 | -2.66 | -11.2% | 19 | 42.1% | 0.69 | +12.8% |
| `alpha_774_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | -2.5% | -3.8% | 9.5% | -0.23 | 0.97 | -1.68 | -6.3% | 5 | 40.0% | 0.77 | +12.8% |
| `alpha_775_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_ls` | NASDAQ | 1d | long_short | -0.2% | -0.3% | 17.4% | 0.08 | -0.43 | 0.69 | +3.1% | 5 | 40.0% | 1.03 | +12.8% |
| `alpha_776_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_ls` | NASDAQ | 1d | long_short | +11.4% | +17.8% | 6.7% | 1.24 | 1.99 | 0.42 | +1.2% | 6 | 66.7% | 6.49 | +12.8% |
| `alpha_777_nasdaq_1d_comp_asymmetric_liquidity_dip_in_ls` | NASDAQ | 1d | long_short | -0.8% | -1.2% | 4.2% | -0.13 | -0.16 | -0.12 | -0.4% | 3 | 33.3% | 0.89 | +12.8% |
| `alpha_778_nasdaq_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 4h | long_short | -9.8% | -14.4% | 13.2% | -0.91 | -0.88 | -0.99 | -3.8% | 69 | 59.4% | 0.73 | +12.6% |
| `alpha_779_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_lo` | NASDAQ | 1d | long_only | +10.1% | +15.7% | 4.2% | 1.32 | 2.04 | 0.85 | +2.8% | 10 | 70.0% | 3.00 | +12.8% |
| `alpha_780_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +10.7% | +16.6% | 7.4% | 1.15 | 0.97 | 1.55 | +6.4% | 3 | 66.7% | 7.80 | +12.8% |
| `alpha_781_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo` | NASDAQ | 1d | long_only | -0.3% | -0.4% | 10.1% | 0.01 | 0.43 | -1.27 | -2.2% | 3 | 33.3% | 0.98 | +12.8% |
| `alpha_782_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_lo` | NASDAQ | 1d | long_only | +8.3% | +12.9% | 6.6% | 0.99 | 2.15 | 0.13 | +0.1% | 3 | 66.7% | 4.29 | +12.8% |
| `alpha_783_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_lo` | NASDAQ | 1d | long_only | +1.8% | +2.7% | 4.0% | 0.48 | 2.71 | -0.32 | -0.8% | 2 | 50.0% | 1.63 | +12.8% |
| `alpha_784_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 4h | long_short | -7.6% | -11.2% | 13.7% | -0.67 | -0.85 | -0.40 | -1.9% | 54 | 61.1% | 0.73 | +12.6% |
| `alpha_785_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_ls` | NASDAQ | 1d | long_short | +7.7% | +11.9% | 6.3% | 0.95 | 1.86 | 0.04 | -0.2% | 17 | 58.8% | 1.84 | +12.8% |
| `alpha_786_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | +8.3% | +12.9% | 9.4% | 0.91 | 0.97 | 1.03 | +4.1% | 4 | 50.0% | 3.27 | +12.8% |
| `alpha_787_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_ls` | NASDAQ | 1d | long_short | -1.2% | -1.8% | 17.8% | -0.00 | -0.89 | 1.06 | +5.0% | 5 | 40.0% | 0.97 | +12.8% |
| `alpha_788_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_ls` | NASDAQ | 1d | long_short | +10.8% | +16.9% | 6.8% | 1.03 | 1.70 | 0.07 | -0.1% | 6 | 66.7% | 4.84 | +12.8% |
| `alpha_789_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_ls` | NASDAQ | 1d | long_short | +1.8% | +2.7% | 4.0% | 0.48 | 2.71 | -0.32 | -0.8% | 2 | 50.0% | 1.63 | +12.8% |
| `alpha_790_nasdaq_4h_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 4h | long_short | -10.5% | -15.5% | 13.3% | -1.92 | -2.21 | -1.35 | -2.6% | 67 | 43.3% | 0.54 | +12.6% |
| `alpha_791_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_lo` | NASDAQ | 1d | long_only | +12.0% | +18.8% | 4.2% | 1.62 | 2.89 | 0.99 | +3.3% | 9 | 66.7% | 4.70 | +12.8% |
| `alpha_792_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +1.6% | +2.4% | 2.2% | 0.51 | 0.61 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +12.8% |
| `alpha_793_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo` | NASDAQ | 1d | long_only | -1.1% | -1.7% | 10.8% | -0.10 | 0.39 | -1.68 | -2.8% | 3 | 33.3% | 0.84 | +12.8% |
| `alpha_794_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_lo` | NASDAQ | 1d | long_only | +2.1% | +3.2% | 10.8% | 0.28 | 2.43 | -1.32 | -6.9% | 3 | 66.7% | 1.30 | +12.8% |
| `alpha_795_nasdaq_1d_comp_asymmetric_vwap_volum_filter_lo` | NASDAQ | 1d | long_only | -3.2% | -4.8% | 7.7% | -0.51 | -1.11 | 1.29 | +1.8% | 3 | 66.7% | 0.41 | +12.8% |
| `alpha_796_nasdaq_4h_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 4h | long_short | -2.9% | -4.4% | 6.8% | -0.57 | 0.62 | -2.48 | -4.6% | 14 | 35.7% | 0.62 | +12.6% |
| `alpha_797_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_ls` | NASDAQ | 1d | long_short | +10.8% | +16.9% | 4.2% | 1.39 | 2.01 | 1.04 | +3.5% | 13 | 61.5% | 2.89 | +12.8% |
| `alpha_798_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +1.6% | +2.4% | 2.2% | 0.47 | 0.61 | -0.06 | -0.0% | 2 | 50.0% | 38.33 | +12.8% |
| `alpha_799_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls` | NASDAQ | 1d | long_short | +4.9% | +7.5% | 12.9% | 0.50 | 0.39 | 0.70 | +3.1% | 4 | 50.0% | 1.90 | +12.8% |
| `alpha_800_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_ls` | NASDAQ | 1d | long_short | +7.4% | +11.4% | 11.0% | 0.66 | 1.75 | -0.68 | -4.2% | 6 | 66.7% | 1.77 | +12.8% |
| `alpha_801_nasdaq_1d_comp_asymmetric_vwap_volum_filter_ls` | NASDAQ | 1d | long_short | -9.5% | -14.1% | 13.3% | -0.79 | -1.74 | 0.39 | +1.3% | 9 | 33.3% | 0.29 | +12.8% |
| `alpha_802_nasdaq_4h_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 4h | long_short | -11.2% | -16.5% | 17.2% | -1.35 | -0.91 | -2.14 | -6.6% | 69 | 21.7% | 0.59 | +12.6% |
| `alpha_803_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_lo` | NASDAQ | 1d | long_only | +7.0% | +10.7% | 7.7% | 0.77 | 1.47 | -0.19 | -1.1% | 10 | 70.0% | 1.84 | +12.8% |
| `alpha_804_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +5.9% | +9.2% | 2.2% | 1.40 | 1.68 | 0.00 | +0.0% | 1 | 100.0% | 999.00 | +12.8% |
| `alpha_805_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo` | NASDAQ | 1d | long_only | -2.3% | -3.4% | 11.8% | -0.21 | 0.57 | -2.66 | -5.3% | 3 | 33.3% | 0.78 | +12.8% |
| `alpha_806_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_lo` | NASDAQ | 1d | long_only | +6.3% | +9.8% | 6.7% | 0.85 | 1.63 | 0.42 | +1.2% | 3 | 66.7% | 4.17 | +12.8% |
| `alpha_807_nasdaq_1d_comp_asymmetric_donchian_b_filter_lo` | NASDAQ | 1d | long_only | -0.7% | -1.0% | 6.9% | -0.08 | -0.11 | 0.00 | -0.0% | 2 | 0.0% | 0.00 | +12.8% |
| `alpha_808_nasdaq_4h_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 4h | long_short | -10.5% | -15.5% | 16.9% | -1.47 | -0.91 | -2.40 | -6.7% | 59 | 22.0% | 0.57 | +12.6% |
| `alpha_809_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_ls` | NASDAQ | 1d | long_short | +15.0% | +23.5% | 11.1% | 1.24 | 1.43 | 1.09 | +5.0% | 16 | 62.5% | 2.23 | +12.8% |
| `alpha_810_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +3.7% | +5.6% | 2.6% | 0.84 | 1.68 | -2.89 | -2.2% | 2 | 50.0% | 2.76 | +12.8% |
| `alpha_811_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | NASDAQ | 1d | long_short | +1.1% | +1.7% | 17.4% | 0.18 | 0.12 | 0.28 | +0.8% | 5 | 40.0% | 1.15 | +12.8% |
| `alpha_812_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_ls` | NASDAQ | 1d | long_short | +10.6% | +16.5% | 7.3% | 1.17 | 2.00 | 0.24 | +0.6% | 6 | 66.7% | 4.87 | +12.8% |
| `alpha_813_nasdaq_1d_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 1d | long_short | +3.2% | +4.9% | 9.6% | 0.36 | -0.23 | 1.05 | +4.9% | 4 | 25.0% | 2.99 | +12.8% |
| `alpha_814_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_lo` | NASDAQ | 1h | long_only | -48.7% | -63.6% | 49.9% | -7.59 | -8.06 | -6.57 | -16.4% | 576 | 22.1% | 0.40 | +12.4% |
| `alpha_815_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | NASDAQ | 1d | long_only | +10.0% | +15.5% | 5.9% | 1.20 | 0.73 | 1.94 | +6.4% | 8 | 87.5% | 7.43 | +12.8% |
| `alpha_816_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_817_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo` | NASDAQ | 1d | long_only | -1.2% | -1.8% | 10.8% | -0.08 | 0.59 | -2.23 | -4.4% | 3 | 33.3% | 0.89 | +12.8% |
| `alpha_818_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_lo` | NASDAQ | 1d | long_only | +7.6% | +11.7% | 7.3% | 0.91 | 2.15 | -0.04 | -0.6% | 3 | 66.7% | 3.40 | +12.8% |
| `alpha_819_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_lo` | NASDAQ | 1d | long_only | -5.7% | -8.5% | 9.7% | -0.93 | 0.18 | -3.32 | -6.2% | 9 | 66.7% | 0.49 | +12.8% |
| `alpha_820_nasdaq_1h_kinematic_jerk_momentum_12_6_14_0_15_lo` | NASDAQ | 1h | long_only | -29.5% | -41.1% | 32.7% | -4.95 | -5.23 | -4.30 | -8.7% | 357 | 23.5% | 0.49 | +12.4% |
| `alpha_821_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_ls` | NASDAQ | 1d | long_short | +11.8% | +18.4% | 5.9% | 1.33 | 0.84 | 2.14 | +7.4% | 11 | 81.8% | 5.61 | +12.8% |
| `alpha_822_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_823_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls` | NASDAQ | 1d | long_short | -0.2% | -0.3% | 17.0% | 0.08 | -0.38 | 0.73 | +3.2% | 5 | 40.0% | 1.05 | +12.8% |
| `alpha_824_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_ls` | NASDAQ | 1d | long_short | +10.1% | +15.6% | 7.5% | 0.97 | 1.70 | -0.09 | -0.8% | 6 | 66.7% | 3.91 | +12.8% |
| `alpha_825_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_ls` | NASDAQ | 1d | long_short | -5.6% | -8.3% | 13.0% | -0.50 | -0.03 | -1.21 | -5.1% | 18 | 61.1% | 0.77 | +12.8% |
| `alpha_826_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | long_only | -7.9% | -11.7% | 15.4% | -0.83 | 0.56 | -3.39 | -10.5% | 116 | 62.9% | 0.78 | +12.4% |
| `alpha_827_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_lo` | NASDAQ | 1d | long_only | +7.0% | +10.9% | 5.9% | 1.01 | 1.16 | 0.86 | +2.3% | 6 | 83.3% | 34.90 | +12.8% |
| `alpha_828_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_829_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo` | NASDAQ | 1d | long_only | -1.8% | -2.8% | 11.5% | -0.16 | 0.59 | -2.60 | -5.0% | 3 | 33.3% | 0.83 | +12.8% |
| `alpha_830_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_lo` | NASDAQ | 1d | long_only | +1.4% | +2.2% | 10.8% | 0.22 | 2.43 | -1.45 | -7.5% | 3 | 66.7% | 1.23 | +12.8% |
| `alpha_831_nasdaq_1d_comp_asymmetric_impulse_ef_agree_lo` | NASDAQ | 1d | long_only | +3.2% | +5.0% | 2.5% | 0.96 | -0.13 | 2.40 | +3.5% | 2 | 50.0% | 8.17 | +12.8% |
| `alpha_832_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | long_only | -5.9% | -8.8% | 14.2% | -0.62 | 0.97 | -3.51 | -10.6% | 92 | 64.1% | 0.81 | +12.4% |
| `alpha_833_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_ls` | NASDAQ | 1d | long_short | +7.3% | +11.2% | 5.9% | 1.03 | 1.19 | 0.86 | +2.3% | 7 | 85.7% | 35.96 | +12.8% |
| `alpha_834_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_835_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls` | NASDAQ | 1d | long_short | -3.2% | -4.8% | 19.6% | -0.15 | -0.72 | 0.62 | +2.6% | 5 | 40.0% | 0.87 | +12.8% |
| `alpha_836_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_ls` | NASDAQ | 1d | long_short | +6.6% | +10.2% | 11.6% | 0.60 | 1.75 | -0.80 | -4.9% | 6 | 66.7% | 1.67 | +12.8% |
| `alpha_837_nasdaq_1d_comp_asymmetric_impulse_ef_agree_ls` | NASDAQ | 1d | long_short | -6.8% | -10.2% | 11.5% | -0.62 | -0.62 | -0.72 | -3.7% | 7 | 42.9% | 0.51 | +12.8% |
| `alpha_838_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 1h | long_only | -12.9% | -18.9% | 14.4% | -2.80 | -3.27 | -1.92 | -3.2% | 177 | 27.1% | 0.59 | +12.4% |
| `alpha_839_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +9.9% | +15.4% | 5.9% | 1.19 | 0.76 | 1.89 | +6.2% | 6 | 83.3% | 7.40 | +12.8% |
| `alpha_840_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +4.8% | +7.4% | 8.0% | 0.59 | 0.97 | 0.28 | +0.7% | 4 | 75.0% | 1.74 | +12.8% |
| `alpha_841_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo` | NASDAQ | 1d | long_only | -3.7% | -5.6% | 10.3% | -0.51 | 0.41 | -2.66 | -5.3% | 2 | 50.0% | 0.32 | +12.8% |
| `alpha_842_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_lo` | NASDAQ | 1d | long_only | +1.7% | +2.5% | 6.6% | 0.28 | 1.06 | -0.28 | -1.3% | 2 | 50.0% | 2.26 | +12.8% |
| `alpha_843_nasdaq_1d_comp_rsi_regime_liquidity_dip_in_lo` | NASDAQ | 1d | long_only | +2.0% | +3.0% | 1.5% | 0.74 | -1.15 | 1.91 | +2.7% | 2 | 50.0% | 3.24 | +12.8% |
| `alpha_844_nasdaq_1h_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 1h | long_only | -4.7% | -7.1% | 5.5% | -1.52 | -2.32 | 0.12 | +0.1% | 67 | 35.8% | 0.66 | +12.4% |
| `alpha_845_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_ls` | XAUUSD | 1d | long_short | -52.6% | -11.7% | 59.8% | -0.61 | -0.46 | -0.86 | -36.0% | 70 | 45.7% | 0.57 | +100.8% |
| `alpha_846_xauusd_1d_comp_hurst_vari_vwap_volum_filter_ls` | XAUUSD | 1d | long_short | +12.3% | +2.0% | 9.5% | 0.40 | 0.57 | 0.26 | +3.1% | 23 | 47.8% | 1.85 | +100.8% |
| `alpha_847_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_lo` | XAUUSD | 1d | long_only | +0.7% | +0.1% | 17.0% | 0.05 | -0.28 | 0.56 | +8.6% | 63 | 57.1% | 1.05 | +100.8% |
| `alpha_848_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_only | +17.4% | +2.7% | 5.2% | 0.67 | 1.03 | 0.34 | +3.4% | 8 | 87.5% | 27.78 | +100.8% |
| `alpha_849_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo` | XAUUSD | 1d | long_only | +25.9% | +3.9% | 20.6% | 0.37 | 0.30 | 0.51 | +13.6% | 25 | 44.0% | 1.85 | +100.8% |
| `alpha_850_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_lo` | XAUUSD | 1d | long_only | +7.2% | +1.2% | 15.9% | 0.19 | -0.16 | 0.54 | +11.0% | 38 | 50.0% | 1.24 | +100.8% |
| `alpha_851_xauusd_1d_comp_hurst_vari_donchian_b_filter_lo` | XAUUSD | 1d | long_only | +27.4% | +4.1% | 15.0% | 0.65 | -0.10 | 1.75 | +30.9% | 28 | 50.0% | 2.05 | +100.8% |
| `alpha_852_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_ls` | XAUUSD | 1d | long_short | -32.1% | -6.3% | 33.1% | -0.64 | -0.69 | -0.57 | -12.0% | 126 | 46.8% | 0.64 | +100.8% |
| `alpha_853_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_short | +6.7% | +1.1% | 12.4% | 0.23 | 0.56 | -0.23 | -3.3% | 18 | 50.0% | 1.52 | +100.8% |
| `alpha_854_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls` | XAUUSD | 1d | long_short | +10.2% | +1.6% | 28.3% | 0.18 | -0.09 | 0.56 | +18.1% | 42 | 38.1% | 1.25 | +100.8% |
| `alpha_855_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_ls` | XAUUSD | 1d | long_short | -20.1% | -3.7% | 37.8% | -0.23 | -0.43 | -0.03 | -3.9% | 95 | 47.4% | 0.81 | +100.8% |
| `alpha_856_xauusd_1d_comp_hurst_vari_donchian_b_filter_ls` | XAUUSD | 1d | long_short | +18.1% | +2.8% | 20.4% | 0.41 | -0.05 | 1.13 | +20.7% | 52 | 42.3% | 1.42 | +100.8% |
| `alpha_857_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_lo` | XAUUSD | 1d | long_only | +7.8% | +1.3% | 11.3% | 0.27 | -0.09 | 1.07 | +10.4% | 42 | 61.9% | 1.32 | +100.8% |
| `alpha_858_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | -3.4% | -0.6% | 4.8% | -0.26 | -0.01 | -0.59 | -3.3% | 3 | 33.3% | 0.43 | +100.8% |
| `alpha_859_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo` | XAUUSD | 1d | long_only | +28.7% | +4.3% | 15.7% | 0.42 | 0.51 | 0.34 | +7.8% | 19 | 47.4% | 2.25 | +100.8% |
| `alpha_860_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_lo` | XAUUSD | 1d | long_only | +10.4% | +1.7% | 19.4% | 0.23 | 0.19 | 0.31 | +6.2% | 34 | 61.8% | 1.29 | +100.8% |
| `alpha_861_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_lo` | XAUUSD | 1d | long_only | +2.0% | +0.3% | 11.7% | 0.08 | 0.15 | -0.01 | -1.0% | 67 | 61.2% | 1.08 | +100.8% |
| `alpha_862_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_ls` | XAUUSD | 1d | long_short | -18.7% | -3.4% | 19.7% | -0.41 | -0.46 | -0.31 | -5.2% | 82 | 46.3% | 0.71 | +100.8% |
| `alpha_863_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | -0.9% | -0.2% | 4.4% | -0.04 | 0.10 | -0.30 | -1.8% | 8 | 37.5% | 0.89 | +100.8% |
| `alpha_864_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls` | XAUUSD | 1d | long_short | +17.5% | +2.7% | 20.1% | 0.26 | -0.02 | 0.64 | +21.4% | 33 | 33.3% | 1.46 | +100.8% |
| `alpha_865_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_ls` | XAUUSD | 1d | long_short | -34.3% | -6.8% | 45.7% | -0.39 | -0.25 | -0.59 | -24.4% | 78 | 50.0% | 0.70 | +100.8% |
| `alpha_866_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_ls` | XAUUSD | 1d | long_short | -15.0% | -2.7% | 28.8% | -0.16 | -0.31 | 0.01 | -2.4% | 149 | 55.0% | 0.90 | +100.8% |
| `alpha_867_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_lo` | XAUUSD | 1d | long_only | +11.7% | +1.9% | 5.0% | 0.57 | 0.43 | 0.85 | +5.5% | 25 | 56.0% | 2.20 | +100.8% |
| `alpha_868_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | +3.2% | +0.5% | 5.5% | 0.18 | 0.32 | 0.11 | +0.7% | 3 | 66.7% | 6.19 | +100.8% |
| `alpha_869_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo` | XAUUSD | 1d | long_only | +5.9% | +1.0% | 19.1% | 0.14 | 0.15 | 0.15 | +2.0% | 17 | 47.1% | 1.30 | +100.8% |
| `alpha_870_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_lo` | XAUUSD | 1d | long_only | +3.2% | +0.5% | 27.1% | 0.10 | 0.41 | -0.17 | -7.3% | 31 | 51.6% | 1.13 | +100.8% |
| `alpha_871_xauusd_1d_comp_hurst_vari_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | +8.7% | +1.4% | 6.6% | 0.32 | 0.32 | 0.36 | +4.0% | 31 | 45.2% | 1.53 | +100.8% |
| `alpha_872_xauusd_4h_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 4h | long_only | +9.9% | +1.9% | 17.7% | 0.26 | -0.47 | 1.14 | +22.6% | 180 | 32.8% | 1.19 | +108.5% |
| `alpha_873_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_ls` | XAUUSD | 1d | long_short | +1.1% | +0.2% | 10.1% | 0.06 | 0.40 | -0.59 | -5.8% | 49 | 55.1% | 1.07 | +100.8% |
| `alpha_874_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | +1.4% | +0.2% | 9.6% | 0.08 | 0.18 | -0.05 | -0.7% | 8 | 50.0% | 1.28 | +100.8% |
| `alpha_875_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls` | XAUUSD | 1d | long_short | -12.1% | -2.1% | 26.8% | -0.10 | -0.44 | 0.27 | +6.1% | 29 | 31.0% | 0.84 | +100.8% |
| `alpha_876_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_ls` | XAUUSD | 1d | long_short | -46.5% | -9.9% | 55.9% | -0.53 | -0.38 | -0.77 | -32.6% | 67 | 40.3% | 0.59 | +100.8% |
| `alpha_877_xauusd_1d_comp_hurst_vari_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | +3.2% | +0.5% | 11.0% | 0.12 | 0.48 | -0.20 | -4.1% | 50 | 38.0% | 1.13 | +100.8% |
| `alpha_878_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | XAUUSD | 4h | long_short | -33.6% | -7.9% | 55.7% | -0.58 | -1.54 | 0.73 | +18.0% | 1,715 | 33.9% | 0.90 | +108.5% |
| `alpha_879_xauusd_1d_hurst_variance_regime_4_36_0_12_1_6_lo` | XAUUSD | 1d | long_only | +11.2% | +1.8% | 18.6% | 0.24 | -0.27 | 0.91 | +21.8% | 113 | 44.2% | 1.19 | +100.8% |
| `alpha_880_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 30m | long_short | -100.0% | -95.4% | 100.0% | -6.60 | -6.91 | -5.85 | -89.7% | 9,479 | 25.2% | 0.68 | -20.4% |
| `alpha_881_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 30m | long_short | -99.7% | -84.7% | 99.7% | -4.50 | -4.99 | -3.23 | -67.8% | 5,695 | 24.9% | 0.71 | -20.4% |
| `alpha_882_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 30m | long_short | -98.6% | -75.7% | 98.8% | -2.66 | -2.62 | -2.79 | -70.9% | 1,893 | 63.7% | 0.69 | -20.4% |
| `alpha_883_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 30m | long_short | -98.4% | -74.5% | 98.6% | -2.56 | -2.63 | -2.39 | -67.2% | 1,563 | 63.3% | 0.67 | -20.4% |
| `alpha_884_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 30m | long_short | -92.8% | -58.2% | 93.7% | -2.16 | -1.61 | -3.67 | -68.5% | 2,747 | 32.6% | 0.77 | -20.4% |
| `alpha_885_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 30m | long_short | -39.5% | -15.4% | 50.3% | -0.46 | 0.02 | -1.73 | -34.9% | 1,000 | 36.7% | 0.91 | -20.4% |
| `alpha_886_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 30m | long_short | -79.4% | -40.8% | 80.6% | -1.14 | -1.28 | -0.78 | -26.4% | 1,682 | 24.9% | 0.83 | -20.4% |
| `alpha_887_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 30m | long_short | -75.3% | -37.1% | 76.5% | -1.13 | -1.09 | -1.24 | -35.2% | 1,446 | 26.2% | 0.83 | -20.4% |
| `alpha_888_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 30m | long_only | -99.0% | -78.3% | 99.1% | -4.81 | -5.25 | -3.83 | -68.2% | 4,808 | 25.3% | 0.67 | -20.4% |
| `alpha_889_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 30m | long_only | -93.9% | -60.6% | 94.2% | -3.25 | -3.44 | -2.77 | -48.1% | 2,867 | 24.6% | 0.69 | -20.4% |
| `alpha_890_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 30m | long_only | -90.5% | -54.2% | 91.2% | -2.15 | -2.09 | -2.32 | -49.2% | 938 | 61.9% | 0.67 | -20.4% |
| `alpha_891_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 30m | long_only | -88.9% | -51.8% | 89.7% | -1.99 | -1.86 | -2.32 | -52.0% | 773 | 62.2% | 0.66 | -20.4% |
| `alpha_892_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 30m | long_only | -75.7% | -37.5% | 79.3% | -1.71 | -1.42 | -2.46 | -42.4% | 1,396 | 32.5% | 0.74 | -20.4% |
| `alpha_893_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -52.9% | -11.8% | 58.7% | -0.38 | 0.01 | -1.23 | -46.9% | 29 | 48.3% | 0.52 | +170.4% |
| `alpha_894_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +287.7% | +25.4% | 61.2% | 0.68 | 0.56 | 1.07 | +102.3% | 29 | 62.1% | 2.54 | +170.4% |
| `alpha_895_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_ls` | ETHUSDT | 1d | long_short | -90.3% | -32.2% | 98.6% | 0.40 | 0.53 | -0.64 | -73.5% | 46 | 41.3% | 0.52 | +170.4% |
| `alpha_896_ethusdt_1d_comp_asymmetric_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +126.3% | +14.6% | 44.8% | 0.53 | 0.46 | 0.71 | +47.0% | 61 | 54.1% | 1.54 | +170.4% |
| `alpha_897_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 30m | long_only | -17.6% | -6.2% | 25.7% | -0.25 | -0.07 | -0.65 | -12.4% | 480 | 37.1% | 0.92 | -20.4% |
| `alpha_898_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -59.3% | -13.9% | 65.5% | -0.30 | -0.06 | -0.97 | -43.6% | 83 | 39.8% | 0.78 | +170.4% |
| `alpha_899_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -35.9% | -7.1% | 49.5% | -0.33 | 0.19 | -1.15 | -40.5% | 15 | 53.3% | 0.58 | +170.4% |
| `alpha_900_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +377.8% | +29.8% | 41.5% | 0.81 | 0.91 | 0.49 | +20.7% | 16 | 75.0% | 6.78 | +170.4% |
| `alpha_901_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 1d | long_only | -52.1% | -11.5% | 59.5% | -0.15 | 0.17 | -0.75 | -51.7% | 22 | 36.4% | 0.71 | +170.4% |
| `alpha_902_ethusdt_1d_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +10.1% | +1.6% | 47.2% | 0.20 | 0.39 | -0.23 | -17.3% | 32 | 50.0% | 1.23 | +170.4% |
| `alpha_903_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 30m | long_only | -47.4% | -19.2% | 52.2% | -0.62 | -0.89 | 0.09 | -0.7% | 874 | 24.3% | 0.87 | -20.4% |
| `alpha_904_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -94.7% | -38.8% | 95.1% | -0.67 | -0.36 | -1.37 | -78.9% | 198 | 42.4% | 0.69 | +170.4% |
| `alpha_905_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -56.7% | -13.0% | 63.2% | -0.32 | 0.08 | -1.22 | -53.1% | 28 | 39.3% | 0.59 | +170.4% |
| `alpha_906_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +242.9% | +22.8% | 81.0% | 0.64 | 0.40 | 1.42 | +190.4% | 41 | 48.8% | 1.96 | +170.4% |
| `alpha_907_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_ls` | ETHUSDT | 1d | long_short | -86.6% | -28.5% | 87.7% | -0.65 | -0.39 | -1.22 | -65.3% | 67 | 43.3% | 0.49 | +170.4% |
| `alpha_908_ethusdt_1d_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +123.9% | +14.4% | 65.4% | 0.52 | 0.62 | 0.25 | +0.4% | 46 | 47.8% | 1.62 | +170.4% |
| `alpha_909_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 30m | long_only | -50.0% | -20.5% | 54.6% | -0.78 | -0.92 | -0.46 | -12.5% | 751 | 26.5% | 0.83 | -20.4% |
| `alpha_910_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -73.7% | -19.9% | 81.6% | -0.33 | 0.08 | -1.29 | -66.8% | 97 | 45.4% | 0.78 | +170.4% |
| `alpha_911_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -15.1% | -2.7% | 52.8% | -0.02 | 0.65 | -1.05 | -44.4% | 15 | 46.7% | 0.94 | +170.4% |
| `alpha_912_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +463.7% | +33.4% | 56.1% | 0.82 | 0.92 | 0.55 | +27.4% | 20 | 50.0% | 4.54 | +170.4% |
| `alpha_913_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_lo` | ETHUSDT | 1d | long_only | -72.5% | -19.4% | 77.4% | -0.59 | -0.25 | -1.18 | -58.8% | 26 | 30.8% | 0.30 | +170.4% |
| `alpha_914_ethusdt_1d_comp_asymmetric_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | +89.0% | +11.2% | 51.6% | 0.46 | 0.71 | -0.32 | -25.3% | 25 | 56.0% | 1.91 | +170.4% |
| `alpha_915_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -95.7% | -40.8% | 96.0% | -0.87 | -0.44 | -1.83 | -83.5% | 163 | 40.5% | 0.57 | +170.4% |
| `alpha_916_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -21.1% | -3.9% | 34.4% | -0.15 | 0.12 | -0.47 | -23.5% | 16 | 43.8% | 0.67 | +170.4% |
| `alpha_917_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +370.8% | +29.5% | 72.7% | 0.73 | 0.49 | 1.49 | +201.2% | 35 | 48.6% | 2.38 | +170.4% |
| `alpha_918_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_ls` | ETHUSDT | 1d | long_short | -80.2% | -23.6% | 84.2% | -0.08 | 0.11 | -0.81 | -57.7% | 57 | 42.1% | 0.62 | +170.4% |
| `alpha_919_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | +92.9% | +11.6% | 61.1% | 0.48 | 0.23 | 1.20 | +99.9% | 146 | 66.4% | 1.37 | +170.4% |
| `alpha_920_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -82.6% | -25.3% | 87.5% | -0.56 | -0.08 | -1.76 | -72.8% | 83 | 42.2% | 0.61 | +170.4% |
| `alpha_921_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -7.4% | -1.3% | 27.6% | -0.02 | 0.32 | -0.32 | -16.2% | 10 | 50.0% | 0.90 | +170.4% |
| `alpha_922_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +386.7% | +30.2% | 59.9% | 0.78 | 0.85 | 0.60 | +31.0% | 18 | 50.0% | 4.29 | +170.4% |
| `alpha_923_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_lo` | ETHUSDT | 1d | long_only | -64.1% | -15.7% | 70.3% | -0.37 | -0.08 | -0.89 | -52.7% | 23 | 39.1% | 0.47 | +170.4% |
| `alpha_924_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | +32.8% | +4.8% | 56.9% | 0.31 | 0.11 | 0.94 | +42.3% | 76 | 60.5% | 1.32 | +170.4% |
| `alpha_925_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -93.3% | -36.3% | 95.1% | -1.01 | -0.62 | -1.86 | -76.7% | 117 | 32.5% | 0.50 | +170.4% |
| `alpha_926_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -16.6% | -3.0% | 49.0% | -0.05 | 0.41 | -0.70 | -33.1% | 16 | 37.5% | 0.84 | +170.4% |
| `alpha_927_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +177.0% | +18.5% | 78.5% | 0.58 | 0.29 | 1.49 | +202.2% | 31 | 51.6% | 2.06 | +170.4% |
| `alpha_928_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_ls` | ETHUSDT | 1d | long_short | -79.4% | -23.1% | 97.9% | 0.42 | 0.56 | -0.82 | -64.1% | 46 | 41.3% | 0.63 | +170.4% |
| `alpha_929_ethusdt_1d_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +463.7% | +33.4% | 34.9% | 0.90 | 0.65 | 1.48 | +160.9% | 54 | 55.6% | 2.35 | +170.4% |
| `alpha_930_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -80.2% | -23.7% | 85.7% | -0.72 | -0.26 | -1.95 | -65.0% | 61 | 31.1% | 0.53 | +170.4% |
| `alpha_931_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | +1.8% | +0.3% | 42.1% | 0.10 | 0.75 | -0.58 | -26.5% | 10 | 40.0% | 1.21 | +170.4% |
| `alpha_932_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +337.4% | +27.9% | 64.5% | 0.75 | 0.75 | 0.81 | +48.7% | 16 | 50.0% | 4.44 | +170.4% |
| `alpha_933_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_lo` | ETHUSDT | 1d | long_only | -55.4% | -12.6% | 62.3% | -0.18 | 0.12 | -0.77 | -52.3% | 21 | 33.3% | 0.66 | +170.4% |
| `alpha_934_ethusdt_1d_comp_asymmetric_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +197.1% | +19.9% | 24.4% | 0.79 | 0.72 | 0.98 | +49.5% | 27 | 55.6% | 2.82 | +170.4% |
| `alpha_935_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -95.0% | -39.3% | 96.6% | -0.84 | -0.68 | -1.21 | -70.1% | 190 | 39.0% | 0.66 | +170.4% |
| `alpha_936_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -87.1% | -28.9% | 88.6% | -0.93 | -0.44 | -1.82 | -74.0% | 46 | 41.3% | 0.33 | +170.4% |
| `alpha_937_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +186.3% | +19.2% | 66.7% | 0.60 | 0.28 | 1.45 | +190.7% | 29 | 51.7% | 2.13 | +170.4% |
| `alpha_938_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_ls` | ETHUSDT | 1d | long_short | -78.3% | -22.5% | 82.2% | -0.36 | -0.02 | -1.26 | -65.6% | 57 | 43.9% | 0.58 | +170.4% |
| `alpha_939_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -24.3% | -4.5% | 32.1% | -0.10 | 0.11 | -1.45 | -23.0% | 19 | 31.6% | 0.67 | +170.4% |
| `alpha_940_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -73.9% | -20.1% | 80.3% | -0.45 | -0.25 | -0.92 | -50.3% | 98 | 39.8% | 0.73 | +170.4% |
| `alpha_941_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -62.7% | -15.2% | 68.4% | -0.61 | 0.15 | -1.57 | -64.3% | 23 | 47.8% | 0.37 | +170.4% |
| `alpha_942_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +337.0% | +27.9% | 48.9% | 0.79 | 0.73 | 1.02 | +65.8% | 15 | 66.7% | 6.03 | +170.4% |
| `alpha_943_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_lo` | ETHUSDT | 1d | long_only | -63.5% | -15.5% | 69.9% | -0.49 | 0.06 | -1.36 | -61.9% | 18 | 27.8% | 0.20 | +170.4% |
| `alpha_944_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | -3.1% | -0.5% | 30.4% | 0.00 | 0.16 | -0.75 | -7.8% | 8 | 37.5% | 1.02 | +170.4% |
| `alpha_945_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -92.0% | -34.4% | 94.2% | -0.94 | -0.94 | -0.92 | -52.3% | 137 | 37.2% | 0.59 | +170.4% |
| `alpha_946_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -84.3% | -26.6% | 85.9% | -0.64 | -0.19 | -1.47 | -73.5% | 40 | 40.0% | 0.42 | +170.4% |
| `alpha_947_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +128.3% | +14.8% | 44.1% | 0.53 | 0.56 | 0.45 | +19.9% | 24 | 54.2% | 2.23 | +170.4% |
| `alpha_948_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_ls` | ETHUSDT | 1d | long_short | -63.9% | -15.6% | 78.3% | 0.06 | 0.36 | -1.08 | -66.3% | 49 | 44.9% | 0.70 | +170.4% |
| `alpha_949_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +170.4% |
| `alpha_950_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -78.1% | -22.4% | 83.5% | -0.75 | -0.65 | -0.97 | -43.3% | 76 | 36.8% | 0.53 | +170.4% |
| `alpha_951_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -50.1% | -10.9% | 63.7% | -0.32 | 0.40 | -1.21 | -60.8% | 21 | 47.6% | 0.55 | +170.4% |
| `alpha_952_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +128.8% | +14.8% | 59.0% | 0.54 | 0.56 | 0.52 | +21.6% | 14 | 57.1% | 3.29 | +170.4% |
| `alpha_953_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_lo` | ETHUSDT | 1d | long_only | -51.1% | -11.2% | 62.2% | -0.26 | 0.23 | -1.08 | -56.4% | 17 | 35.3% | 0.41 | +170.4% |
| `alpha_954_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +170.4% |
| `alpha_955_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -88.1% | -29.9% | 90.8% | -1.07 | -1.06 | -1.09 | -52.5% | 94 | 34.0% | 0.45 | +170.4% |
| `alpha_956_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -64.4% | -15.8% | 66.9% | -0.57 | -0.25 | -1.25 | -48.5% | 26 | 42.3% | 0.34 | +170.4% |
| `alpha_957_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +51.3% | +7.2% | 59.6% | 0.39 | 0.48 | 0.16 | -6.4% | 21 | 42.9% | 1.83 | +170.4% |
| `alpha_958_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_ls` | ETHUSDT | 1d | long_short | -80.0% | -23.5% | 98.1% | 0.42 | 0.58 | -0.84 | -78.6% | 36 | 36.1% | 0.53 | +170.4% |
| `alpha_959_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +151.8% | +16.7% | 63.9% | 0.56 | 0.41 | 0.95 | +77.7% | 77 | 49.4% | 1.51 | +170.4% |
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
| **#1** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#2** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#3** | `alpha_438_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1d | 1.73 | +5.6% | 14.2% | 45 | 0.00 | `2026-12-02` |
| **#4** | `alpha_766_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 4h | 1.58 | +5.8% | 19.3% | 248 | 0.00 | `2026-12-04` |
| **#5** | `alpha_929_ethusdt_1d_comp_asymmetric_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.48 | +160.9% | 34.9% | 54 | 0.00 | `2026-12-04` |
| **#6** | `alpha_678_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls` | XAUUSD | 4h | 1.47 | +45.8% | 20.2% | 166 | 0.00 | `2026-12-04` |
| **#7** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |
| **#8** | `alpha_406_ethusdt_1d_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 1d | 1.33 | +124.0% | 44.5% | 55 | 0.00 | `2026-12-02` |
| **#9** | `alpha_672_xauusd_4h_kalman_efficiency_trend_12_3_0_55_3_30_lo` | XAUUSD | 4h | 1.31 | +29.0% | 15.6% | 96 | 0.00 | `2026-12-04` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_831_nasdaq_1d_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_765_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30`
- `alpha_821_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_815_nasdaq_1d_hurst_variance_regime_4_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_843_nasdaq_1d_comp_rsi_regime_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_839_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_851_xauusd_1d_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_780_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_927_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_917_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_937_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_906_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_967_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_795_nasdaq_1d_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_972_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_919_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1000_nasdaq_1d_comp_rsi_regime_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_809_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_966_nasdaq_1d_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_894_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_787_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_813_nasdaq_1d_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_960_nasdaq_1d_hurst_variance_regime_4_72_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_797_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_786_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_942_ethusdt_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_791_nasdaq_1d_hurst_variance_regime_4_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_934_ethusdt_1d_comp_asymmetric_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1018_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1033_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_ls`: เหตุผล `TRADES_LT_30`
- `alpha_959_ethusdt_1d_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_924_ethusdt_1d_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_827_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_833_nasdaq_1d_hurst_variance_regime_4_48_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_779_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_867_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_932_ethusdt_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_973_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_878_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_823_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_799_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_775_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_835_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_770_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_922_ethusdt_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_912_ethusdt_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_952_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_662_xauusd_4h_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_849_xauusd_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_900_ethusdt_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_947_ethusdt_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_806_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_776_nasdaq_1d_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_719_ethusdt_4h_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_801_nasdaq_1d_comp_asymmetric_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_988_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_859_xauusd_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_848_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_709_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_961_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_840_nasdaq_1d_vwap_volume_dislocation_72_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_811_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_875_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_846_xauusd_1d_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1032_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_908_ethusdt_1d_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_812_nasdaq_1d_liquidity_sweep_reversal_40_0_38_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1035_nasdaq_1d_hurst_variance_regime_6_36_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_704_ethusdt_4h_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_957_ethusdt_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_668_xauusd_4h_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_869_xauusd_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_738_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_782_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `TRADES_LT_30`
- `alpha_868_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_903_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_697_ethusdt_4h_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_964_nasdaq_1d_comp_rsi_regime_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_724_ethusdt_4h_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_1031_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_788_nasdaq_1d_liquidity_sweep_reversal_40_0_28_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_673_xauusd_4h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_707_ethusdt_4h_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_785_nasdaq_1d_hurst_variance_regime_4_36_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_759_ethusdt_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_866_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_807_nasdaq_1d_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_994_nasdaq_1d_comp_rsi_regime_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_1003_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1009_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1015_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1021_nasdaq_1d_vwap_volume_dislocation_72_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_816_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_822_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_828_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_834_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_949_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_954_ethusdt_1d_comp_rsi_regime_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_970_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_976_nasdaq_1d_comp_rsi_regime_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_792_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_804_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_979_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_985_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_991_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_997_nasdaq_1d_vwap_volume_dislocation_72_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_980_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_861_xauusd_1d_comp_hurst_vari_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_699_ethusdt_4h_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_855_xauusd_1d_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_747_ethusdt_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_743_ethusdt_4h_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_663_xauusd_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_708_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_962_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_818_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_744_ethusdt_4h_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1036_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_874_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_798_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_727_ethusdt_4h_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_998_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_721_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_824_nasdaq_1d_liquidity_sweep_reversal_40_0_38_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_752_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_726_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_731_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_713_ethusdt_4h_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_771_nasdaq_1d_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_777_nasdaq_1d_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_717_ethusdt_4h_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_691_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_870_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_803_nasdaq_1d_hurst_variance_regime_4_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_687_ethusdt_4h_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1010_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_877_xauusd_1d_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_657_xauusd_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_702_ethusdt_4h_kalman_efficiency_trend_12_3_0_4_3_30_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_902_ethusdt_1d_comp_asymmetric_vwap_volum_filter_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_853_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_733_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_737_ethusdt_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_703_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1025_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_842_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_661_xauusd_4h_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_863_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_714_ethusdt_4h_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_862_xauusd_1d_hurst_variance_regime_3_96_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_914_ethusdt_1d_comp_asymmetric_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_921_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_783_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_789_nasdaq_1d_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_723_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_658_xauusd_4h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_754_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_669_xauusd_4h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_693_ethusdt_4h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_698_ethusdt_4h_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_728_ethusdt_4h_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_720_ethusdt_4h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_784_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_764_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_729_ethusdt_4h_comp_kalman_eff_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_683_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_963_nasdaq_1d_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_701_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_753_ethusdt_4h_kalman_efficiency_trend_12_8_0_25_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_909_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_716_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_916_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_993_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_755_ethusdt_4h_comp_hurst_vari_liquidity_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_671_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_706_ethusdt_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_974_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_732_ethusdt_4h_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_969_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_852_xauusd_1d_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_760_ethusdt_4h_liquidity_sweep_reversal_24_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_931_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_858_xauusd_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1012_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_873_xauusd_1d_hurst_variance_regime_3_96_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_865_xauusd_1d_liquidity_sweep_reversal_24_0_38_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_692_ethusdt_4h_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_975_nasdaq_1d_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_742_ethusdt_4h_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_665_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_999_nasdaq_1d_liquidity_sweep_reversal_60_0_38_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_895_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_897_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_800_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1024_nasdaq_1d_comp_rsi_regime_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_722_ethusdt_4h_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_718_ethusdt_4h_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_926_ethusdt_1d_vwap_volume_dislocation_48_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_837_nasdaq_1d_comp_asymmetric_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_686_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1005_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_696_ethusdt_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_944_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_758_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_901_ethusdt_1d_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1030_nasdaq_1d_hurst_variance_regime_6_36_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_740_ethusdt_4h_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1011_nasdaq_1d_liquidity_sweep_reversal_60_0_38_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_876_xauusd_1d_liquidity_sweep_reversal_24_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_933_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_886_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_751_ethusdt_4h_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_688_ethusdt_4h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_836_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_990_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_918_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_928_ethusdt_1d_liquidity_sweep_reversal_40_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_986_nasdaq_1d_kalman_efficiency_trend_28_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_958_ethusdt_1d_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_845_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_923_ethusdt_1d_liquidity_sweep_reversal_40_0_38_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1022_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_984_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_772_nasdaq_4h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_940_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_945_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_767_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1026_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_748_ethusdt_4h_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_734_ethusdt_4h_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_763_ethusdt_4h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_950_ethusdt_1d_hurst_variance_regime_4_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_898_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_778_nasdaq_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_677_xauusd_4h_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_978_nasdaq_1d_hurst_variance_regime_4_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_746_ethusdt_4h_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_911_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_667_xauusd_4h_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_948_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_953_ethusdt_1d_liquidity_sweep_reversal_60_0_28_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_955_ethusdt_1d_hurst_variance_regime_4_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_675_xauusd_4h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_736_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_679_xauusd_4h_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_761_ethusdt_4h_comp_hurst_vari_vwap_volum_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_982_nasdaq_1d_comp_rsi_regime_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_768_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_741_ethusdt_4h_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_899_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_913_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1007_nasdaq_1h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1038_nasdaq_1d_asymmetric_semivariance_24_0_22_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_749_ethusdt_4h_comp_hurst_vari_liquidity_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1002_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_935_ethusdt_1d_hurst_variance_regime_4_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_825_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_951_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_907_ethusdt_1d_liquidity_sweep_reversal_40_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_905_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_710_ethusdt_4h_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_893_ethusdt_1d_vwap_volume_dislocation_48_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_987_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_887_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_956_ethusdt_1d_vwap_volume_dislocation_72_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_676_xauusd_4h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_938_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_781_nasdaq_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_664_xauusd_4h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_910_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_682_xauusd_4h_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_794_nasdaq_1d_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_790_nasdaq_4h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_943_ethusdt_1d_liquidity_sweep_reversal_60_0_28_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_904_ethusdt_1d_hurst_variance_regime_4_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1023_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1008_nasdaq_1d_hurst_variance_regime_4_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_730_ethusdt_4h_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_996_nasdaq_1d_hurst_variance_regime_4_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_939_ethusdt_1d_comp_rsi_regime_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_830_nasdaq_1d_liquidity_sweep_reversal_40_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_946_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1028_nasdaq_1d_asymmetric_semivariance_24_0_22_momentum_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_941_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_715_ethusdt_4h_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1020_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1014_nasdaq_1d_hurst_variance_regime_4_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_989_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_793_nasdaq_1d_kalman_efficiency_trend_18_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_774_nasdaq_1d_vwap_volume_dislocation_48_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_745_ethusdt_4h_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_885_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1029_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1034_nasdaq_1d_comp_heiken_ma_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1019_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1037_nasdaq_1d_kalman_efficiency_trend_28_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_920_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_769_nasdaq_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_757_ethusdt_4h_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_936_ethusdt_1d_vwap_volume_dislocation_72_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_915_ethusdt_1d_hurst_variance_regime_4_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1027_nasdaq_1d_kalman_efficiency_trend_28_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_925_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_838_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_735_ethusdt_4h_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_930_ethusdt_1d_hurst_variance_regime_4_48_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_995_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_705_ethusdt_4h_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_700_ethusdt_4h_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_981_nasdaq_1d_liquidity_sweep_reversal_60_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_802_nasdaq_4h_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_690_ethusdt_4h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_817_nasdaq_1d_kalman_efficiency_trend_18_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1017_nasdaq_1d_liquidity_sweep_reversal_60_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1039_nasdaq_1d_comp_heiken_ma_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_890_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_891_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_883_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_808_nasdaq_4h_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_725_ethusdt_4h_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_892_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1006_nasdaq_1d_comp_rsi_regime_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_796_nasdaq_4h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_829_nasdaq_1d_kalman_efficiency_trend_18_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_695_ethusdt_4h_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_773_nasdaq_1d_hurst_variance_regime_4_36_0_12_1_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_841_nasdaq_1d_kalman_efficiency_trend_28_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_805_nasdaq_1d_kalman_efficiency_trend_18_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1004_nasdaq_1d_kalman_efficiency_trend_28_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_992_nasdaq_1d_kalman_efficiency_trend_28_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_889_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1013_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_882_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_685_ethusdt_4h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_810_nasdaq_1d_vwap_volume_dislocation_48_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_881_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_819_nasdaq_1d_comp_asymmetric_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_826_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_832_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1001_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_884_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_888_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_968_nasdaq_1d_kalman_efficiency_trend_28_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1016_nasdaq_1d_kalman_efficiency_trend_28_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_820_nasdaq_1h_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_971_nasdaq_1h_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_983_nasdaq_1h_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_880_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_814_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_965_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_977_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
