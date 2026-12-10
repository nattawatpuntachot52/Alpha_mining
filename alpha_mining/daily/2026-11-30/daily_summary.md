# Alpha_mining — Alpha Mining Daily Summary (2026-11-30)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `60` (`ETHUSDT`: 20, `NASDAQ`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4, 5]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-30 — 60 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_141_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_lo` | XAUUSD | 4h | long_only | -29.3% | -6.7% | 32.7% | -0.71 | -0.65 | -0.86 | -16.1% | 726 | 42.0% | 0.82 | +107.0% |
| `alpha_142_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 4h | long_only | -1.7% | -0.3% | 13.7% | -0.03 | -0.58 | 0.64 | +7.9% | 165 | 51.5% | 0.98 | +107.0% |
| `alpha_143_xauusd_4h_kalman_efficiency_trend_12_3_0_25_3_30_lo` | XAUUSD | 4h | long_only | +37.6% | +6.6% | 16.0% | 0.58 | 0.47 | 0.78 | +17.9% | 145 | 40.0% | 1.42 | +107.0% |
| `alpha_144_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 4h | long_only | -16.9% | -3.6% | 24.1% | -0.41 | -0.26 | -0.65 | -10.6% | 271 | 48.3% | 0.84 | +107.0% |
| `alpha_145_xauusd_4h_comp_kalman_eff_liquidity_dip_in_lo` | XAUUSD | 4h | long_only | +2.9% | +0.6% | 6.9% | 0.15 | 0.47 | -0.30 | -3.0% | 45 | 53.3% | 1.13 | +107.0% |
| `alpha_146_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -88.9% | -30.7% | 89.1% | -0.47 | -0.36 | -0.76 | -57.1% | 248 | 44.0% | 0.77 | +181.0% |
| `alpha_147_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -51.5% | -11.4% | 53.9% | -0.15 | 0.02 | -0.57 | -37.6% | 61 | 50.8% | 0.83 | +181.0% |
| `alpha_148_ethusdt_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +152.7% | +16.7% | 75.6% | 0.56 | 0.46 | 0.82 | +68.8% | 52 | 44.2% | 1.58 | +181.0% |
| `alpha_149_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_ls` | ETHUSDT | 1d | long_short | -86.6% | -28.5% | 89.1% | -0.32 | -0.25 | -0.53 | -48.6% | 120 | 53.3% | 0.75 | +181.0% |
| `alpha_150_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -56.5% | -13.0% | 67.9% | -0.34 | -0.22 | -0.70 | -31.1% | 17 | 35.3% | 0.54 | +181.0% |
| `alpha_151_xauusd_1d_hurst_variance_regime_3_36_0_12_1_6_lo` | XAUUSD | 1d | long_only | +22.0% | +3.4% | 16.1% | 0.41 | 0.11 | 0.79 | +19.6% | 138 | 52.2% | 1.30 | +100.4% |
| `alpha_152_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 1d | long_only | +8.4% | +1.4% | 4.9% | 0.36 | 0.73 | -0.04 | -0.7% | 23 | 60.9% | 1.80 | +100.4% |
| `alpha_153_xauusd_1d_kalman_efficiency_trend_12_3_0_25_3_30_lo` | XAUUSD | 1d | long_only | +12.9% | +2.0% | 20.9% | 0.22 | 0.18 | 0.30 | +6.8% | 34 | 35.3% | 1.34 | +100.4% |
| `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | long_only | +47.5% | +6.7% | 9.3% | 0.87 | 0.55 | 1.35 | +31.3% | 53 | 58.5% | 2.44 | +100.4% |
| `alpha_155_xauusd_1d_comp_kalman_eff_liquidity_dip_in_lo` | XAUUSD | 1d | long_only | +4.7% | +0.8% | 10.8% | 0.17 | 0.01 | 0.36 | +4.8% | 7 | 71.4% | 1.52 | +100.4% |
| `alpha_156_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -67.7% | -17.2% | 72.6% | -0.30 | -0.33 | -0.20 | -17.9% | 126 | 46.0% | 0.78 | +181.0% |
| `alpha_157_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | +33.8% | +5.0% | 46.3% | 0.31 | 0.72 | -0.52 | -31.5% | 35 | 60.0% | 1.43 | +181.0% |
| `alpha_158_ethusdt_1d_kalman_efficiency_trend_12_3_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +474.3% | +33.9% | 41.8% | 0.89 | 1.01 | 0.54 | +26.9% | 26 | 53.9% | 3.07 | +181.0% |
| `alpha_159_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_lo` | ETHUSDT | 1d | long_only | -71.4% | -18.8% | 77.1% | -0.40 | -0.11 | -1.00 | -56.9% | 52 | 48.1% | 0.60 | +181.0% |
| `alpha_160_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | -5.5% | -0.9% | 36.5% | 0.07 | 0.10 | -0.36 | -2.8% | 8 | 37.5% | 1.09 | +181.0% |
| `alpha_161_xauusd_1d_hurst_variance_regime_3_36_0_12_1_6_ls` | XAUUSD | 1d | long_short | -46.9% | -10.0% | 48.5% | -0.78 | -0.97 | -0.61 | -19.3% | 287 | 41.8% | 0.72 | +100.4% |
| `alpha_162_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 1d | long_short | +13.5% | +2.1% | 8.0% | 0.32 | 0.32 | 0.32 | +5.0% | 63 | 49.2% | 1.35 | +100.4% |
| `alpha_163_xauusd_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls` | XAUUSD | 1d | long_short | +23.4% | +3.6% | 20.3% | 0.31 | 0.24 | 0.42 | +12.5% | 56 | 41.1% | 1.40 | +100.4% |
| `alpha_164_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_ls` | XAUUSD | 1d | long_short | -0.1% | -0.0% | 26.3% | 0.07 | -0.15 | 0.35 | +9.1% | 127 | 54.3% | 1.03 | +100.4% |
| `alpha_165_xauusd_1d_comp_kalman_eff_liquidity_dip_in_ls` | XAUUSD | 1d | long_short | -3.5% | -0.6% | 17.7% | -0.08 | -0.46 | 0.36 | +4.8% | 11 | 54.5% | 0.86 | +100.4% |
| `alpha_166_ethusdt_1d_hurst_variance_regime_3_36_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -90.1% | -32.0% | 90.3% | -0.69 | -0.53 | -1.06 | -62.5% | 192 | 41.1% | 0.69 | +182.5% |
| `alpha_167_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -85.4% | -27.4% | 85.9% | -0.40 | -0.34 | -0.60 | -42.5% | 55 | 54.5% | 0.76 | +182.5% |
| `alpha_168_ethusdt_1d_kalman_efficiency_trend_12_3_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +230.0% | +22.0% | 70.1% | 0.63 | 0.61 | 0.72 | +51.5% | 44 | 50.0% | 1.81 | +182.5% |
| `alpha_169_ethusdt_1d_liquidity_sweep_reversal_16_0_28_10_ls` | ETHUSDT | 1d | long_short | -92.5% | -35.1% | 94.1% | -0.15 | 0.14 | -1.07 | -80.0% | 100 | 48.0% | 0.72 | +182.5% |
| `alpha_170_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | -48.1% | -10.4% | 49.3% | -0.56 | -0.54 | -0.68 | -31.6% | 6 | 0.0% | 0.00 | +182.5% |
| `alpha_171_xauusd_1d_hurst_variance_regime_3_36_0_16_1_8_lo` | XAUUSD | 1d | long_only | +4.9% | +0.8% | 14.0% | 0.14 | -0.30 | 0.62 | +13.0% | 104 | 47.1% | 1.11 | +100.4% |
| `alpha_172_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | XAUUSD | 1d | long_only | +22.1% | +3.4% | 5.2% | 0.65 | 0.79 | 0.60 | +8.2% | 22 | 68.2% | 2.81 | +100.4% |
| `alpha_173_xauusd_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo` | XAUUSD | 1d | long_only | +13.5% | +2.1% | 19.9% | 0.23 | 0.33 | 0.12 | +1.0% | 29 | 41.4% | 1.36 | +100.4% |
| `alpha_174_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_lo` | XAUUSD | 1d | long_only | +28.3% | +4.2% | 14.8% | 0.48 | 0.34 | 0.71 | +17.2% | 46 | 56.5% | 1.67 | +100.4% |
| `alpha_175_xauusd_1d_comp_kalman_eff_vwap_volum_dip_in_lo` | XAUUSD | 1d | long_only | +12.4% | +2.0% | 2.5% | 0.72 | 0.00 | 1.31 | +12.4% | 2 | 100.0% | 999.00 | +100.4% |
| `alpha_176_ethusdt_1d_hurst_variance_regime_3_36_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -63.6% | -15.5% | 64.3% | -0.36 | -0.28 | -0.60 | -31.8% | 100 | 44.0% | 0.75 | +182.5% |
| `alpha_177_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | +134.6% | +15.3% | 39.7% | 0.60 | 1.05 | -0.35 | -27.1% | 34 | 64.7% | 2.05 | +182.5% |
| `alpha_178_ethusdt_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +534.0% | +36.1% | 35.4% | 0.97 | 1.13 | 0.48 | +19.6% | 21 | 66.7% | 4.77 | +182.5% |
| `alpha_179_ethusdt_1d_liquidity_sweep_reversal_16_0_28_10_lo` | ETHUSDT | 1d | long_only | -55.8% | -12.7% | 73.8% | -0.12 | 0.20 | -0.84 | -55.8% | 47 | 42.5% | 0.79 | +182.5% |
| `alpha_180_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | -21.8% | -4.0% | 29.9% | -0.33 | 0.00 | -0.60 | -21.8% | 1 | 0.0% | 0.00 | +182.5% |
| `alpha_344_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | +2.3% | +4.1% | 5.9% | 0.38 | 0.32 | 0.61 | +0.9% | 7 | 28.6% | 1.64 | +18.4% |
| `alpha_345_nasdaq_1d_kalman_efficiency_trend_12_3_0_4_3_30_ls` | NASDAQ | 1d | long_short | +1.7% | +3.0% | 13.2% | 0.30 | 0.72 | -0.59 | -1.5% | 4 | 50.0% | 1.32 | +18.4% |
| `alpha_346_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_ls` | NASDAQ | 1d | long_short | +1.0% | +1.8% | 9.9% | 0.19 | 0.24 | 0.05 | -0.1% | 9 | 44.4% | 1.12 | +18.4% |
| `alpha_347_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +18.4% |
| `alpha_348_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 1d | long_only | +1.6% | +2.9% | 1.3% | 0.71 | 0.85 | 0.00 | +0.0% | 2 | 100.0% | 999.00 | +18.4% |
| `alpha_349_nasdaq_1d_hurst_variance_regime_3_36_0_2_2_0_lo` | NASDAQ | 1d | long_only | +0.9% | +1.5% | 2.5% | 0.42 | 0.91 | -2.61 | -0.7% | 3 | 66.7% | 2.23 | +18.4% |
| `alpha_350_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | -0.1% | -0.2% | 2.1% | -0.05 | -0.06 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +18.4% |
| `alpha_351_nasdaq_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo` | NASDAQ | 1d | long_only | +3.7% | +6.5% | 7.8% | 0.63 | 1.36 | -1.55 | -2.5% | 2 | 50.0% | 2.54 | +18.4% |
| `alpha_352_nasdaq_1d_liquidity_sweep_reversal_16_0_28_16_lo` | NASDAQ | 1d | long_only | +8.7% | +15.7% | 7.8% | 1.06 | 1.31 | 0.47 | +1.0% | 5 | 60.0% | 2.09 | +18.4% |
| `alpha_353_nasdaq_1d_comp_kalman_eff_vwap_volum_filter_lo` | NASDAQ | 1d | long_only | -0.1% | -0.1% | 7.5% | 0.05 | 0.36 | -2.40 | -1.6% | 3 | 33.3% | 1.00 | +18.4% |
| `alpha_354_nasdaq_1d_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 1d | long_only | -2.1% | -3.6% | 2.5% | -1.10 | -1.32 | 0.00 | +0.0% | 2 | 50.0% | 0.17 | +18.4% |
| `alpha_355_nasdaq_1d_hurst_variance_regime_3_36_0_2_2_0_ls` | NASDAQ | 1d | long_short | -4.1% | -7.0% | 4.5% | -1.21 | 0.18 | -3.81 | -4.4% | 5 | 40.0% | 0.28 | +18.4% |
| `alpha_356_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | -0.1% | -0.2% | 2.1% | -0.05 | -0.06 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +18.4% |
| `alpha_357_nasdaq_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls` | NASDAQ | 1d | long_short | +5.6% | +10.0% | 9.9% | 0.83 | 1.36 | -0.24 | -0.7% | 3 | 66.7% | 3.28 | +18.4% |
| `alpha_358_nasdaq_1d_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 1d | long_short | +2.0% | +3.5% | 13.0% | 0.27 | -0.09 | 1.31 | +3.7% | 8 | 62.5% | 1.19 | +18.4% |
| `alpha_359_nasdaq_1d_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 1d | long_short | -1.7% | -2.9% | 9.0% | -0.17 | 0.02 | -1.04 | -1.4% | 6 | 33.3% | 0.65 | +18.4% |
| `alpha_360_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_lo` | NASDAQ | 1d | long_only | -0.4% | -0.8% | 6.5% | -0.06 | 0.69 | -1.83 | -2.5% | 8 | 75.0% | 0.94 | +18.4% |
| `alpha_361_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | -4.0% | -6.9% | 6.0% | -1.26 | -1.51 | 0.00 | +0.0% | 1 | 0.0% | 0.00 | +18.4% |
| `alpha_362_nasdaq_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo` | NASDAQ | 1d | long_only | +3.1% | +5.5% | 9.6% | 0.51 | 1.31 | -1.92 | -3.2% | 3 | 33.3% | 1.78 | +18.4% |
| `alpha_363_nasdaq_1d_liquidity_sweep_reversal_16_0_38_6_lo` | NASDAQ | 1d | long_only | +9.8% | +17.7% | 4.0% | 1.44 | 1.50 | 1.33 | +2.7% | 6 | 66.7% | 4.86 | +18.4% |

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

- `alpha_363_nasdaq_1d_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_175_xauusd_1d_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_358_nasdaq_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `TRADES_LT_30`
- `alpha_148_ethusdt_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_168_ethusdt_1d_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_344_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_172_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_158_ethusdt_1d_kalman_efficiency_trend_12_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_178_ethusdt_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_352_nasdaq_1d_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `TRADES_LT_30`
- `alpha_155_xauusd_1d_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_165_xauusd_1d_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_173_xauusd_1d_kalman_efficiency_trend_12_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_346_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_347_nasdaq_1d_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_348_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_350_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_356_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_354_nasdaq_1d_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_361_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_152_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_156_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_357_nasdaq_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_145_xauusd_4h_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_177_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_160_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_157_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_149_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_147_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_345_nasdaq_1d_kalman_efficiency_trend_12_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_180_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_167_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_176_ethusdt_1d_hurst_variance_regime_3_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_161_xauusd_1d_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_144_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_170_ethusdt_1d_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_150_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_146_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_179_ethusdt_1d_liquidity_sweep_reversal_16_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_141_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_159_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_359_nasdaq_1d_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_166_ethusdt_1d_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_169_ethusdt_1d_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_351_nasdaq_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_360_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_362_nasdaq_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_353_nasdaq_1d_comp_kalman_eff_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_349_nasdaq_1d_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_355_nasdaq_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
