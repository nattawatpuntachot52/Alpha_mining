# Alpha_mining — Alpha Mining Daily Summary (2026-12-01)

- **Generated (UTC):** `2026-12-01T12:15:26Z`
- **Models Tested Today:** `40` (`ETHUSDT`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4]` | **Cumulative Trials (`N_trials`):** `220`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=220` trials = `0.206549`; `DSR≈` is the probability a model beats that haircut.
- **XAUUSD data:** public feed is `PAXGUSDT` (gold-backed, 24/7) as a PROXY for broker XAUUSD; costs 2 bps/side. ETHUSDT = Binance USD-M perp, 5 bps/side.

## 1. โมเดลที่ Mine วันนี้ (2026-12-01 — 40 โมเดล)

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

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#2** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#3** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |
| **#4** | `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | 1.25 | +47.9% | 25.4% | 610 | 0.00 | `2026-11-29` |
| **#5** | `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | 1.23 | +14.6% | 15.8% | 772 | 0.00 | `2026-11-29` |
| **#6** | `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | 1.18 | +49.7% | 16.0% | 100 | 0.00 | `2026-11-29` |
| **#7** | `alpha_011_xauusd_4h_ma_cross_ema_5_20_ls` | XAUUSD | 4h | 1.08 | +40.5% | 34.8% | 621 | 0.00 | `2026-11-28` |
| **#8** | `alpha_124_xauusd_4h_ma_cross_ema_8_26_ls` | XAUUSD | 4h | 1.05 | +41.2% | 26.4% | 411 | 0.00 | `2026-11-28` |
| **#9** | `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | 1.04 | +30.7% | 22.5% | 472 | 0.00 | `2026-11-29` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_185_xauusd_1d_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_190_ethusdt_1d_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_193_xauusd_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_188_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_208_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_210_ethusdt_1d_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_218_ethusdt_1d_kalman_efficiency_trend_12_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_198_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_220_ethusdt_1d_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_202_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_189_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_182_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_192_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_216_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_212_xauusd_4h_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_194_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_199_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_187_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_186_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_206_ethusdt_1d_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_197_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_196_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_184_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_181_xauusd_1d_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_209_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_201_xauusd_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_207_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_217_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_219_ethusdt_1d_liquidity_sweep_reversal_16_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_215_xauusd_4h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_204_xauusd_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_214_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_211_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
