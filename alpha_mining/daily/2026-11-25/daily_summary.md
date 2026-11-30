# Alpha_mining — Alpha Mining Daily Summary (2026-11-25)

- **Generated (UTC):** `2026-11-30T02:15:48Z`
- **Models Tested Today:** `40` (`ETHUSDT`: 20, `XAUUSD`: 20) | **Rounds:** `[1, 2, 3, 4]` | **Cumulative Trials (`N_trials`):** `150`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=150` trials = `0.228147`; `DSR≈` is the probability a model beats that haircut.
- **XAUUSD data:** public feed is `PAXGUSDT` (gold-backed, 24/7) as a PROXY for broker XAUUSD; costs 2 bps/side. ETHUSDT = Binance USD-M perp, 5 bps/side.

## 1. โมเดลที่ Mine วันนี้ (2026-11-25 — 40 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_021_xauusd_1h_momentum_roc_14_ls` | XAUUSD | 1h | long_short | -94.8% | -52.2% | 95.2% | -3.35 | -5.79 | -0.12 | -8.3% | 5,318 | 23.6% | 0.67 | +106.7% |
| `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | long_only | +82.5% | +12.8% | 22.5% | 0.90 | 0.80 | 1.11 | +33.3% | 468 | 34.8% | 1.45 | +101.3% |
| `alpha_023_xauusd_4h_momentum_roc_48_ls` | XAUUSD | 4h | long_short | +21.9% | +4.0% | 32.0% | 0.30 | 0.48 | 0.09 | -1.7% | 575 | 29.7% | 1.13 | +101.3% |
| `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | long_only | +97.0% | +12.0% | 16.0% | 0.83 | 0.59 | 1.22 | +52.2% | 100 | 37.0% | 2.40 | +98.6% |
| `alpha_025_xauusd_30m_momentum_roc_28_0_25_lo` | XAUUSD | 30m | long_only | -60.6% | -26.6% | 61.2% | -1.99 | -3.13 | 0.05 | -0.6% | 2,223 | 24.1% | 0.73 | +84.6% |
| `alpha_026_ethusdt_1h_momentum_roc_24_ls` | ETHUSDT | 1h | long_short | -99.7% | -76.0% | 99.7% | -1.99 | -2.45 | -0.90 | -58.7% | 3,490 | 23.2% | 0.76 | +41.8% |
| `alpha_027_ethusdt_4h_momentum_roc_18_lo` | ETHUSDT | 4h | long_only | -35.3% | -8.4% | 70.7% | 0.04 | 0.33 | -0.74 | -45.4% | 598 | 30.4% | 1.02 | -61.4% |
| `alpha_028_ethusdt_4h_momentum_roc_42_ls` | ETHUSDT | 4h | long_short | -15.4% | -3.3% | 68.3% | 0.26 | 0.41 | -0.13 | -30.9% | 790 | 30.9% | 1.09 | -61.4% |
| `alpha_029_ethusdt_1d_momentum_roc_14_lo` | ETHUSDT | 1d | long_only | +717.5% | +42.0% | 46.2% | 0.92 | 0.99 | 0.72 | +50.9% | 126 | 36.5% | 1.98 | +228.7% |
| `alpha_030_ethusdt_1d_momentum_roc_30_ls` | ETHUSDT | 1d | long_short | +1926.5% | +65.2% | 68.6% | 1.07 | 0.83 | 1.84 | +394.7% | 160 | 32.5% | 2.05 | +228.7% |
| `alpha_031_xauusd_30m_donchian_breakout_40_10_ls` | XAUUSD | 30m | long_short | -25.8% | -9.5% | 41.9% | -0.40 | -1.08 | 0.87 | +16.5% | 847 | 34.7% | 0.91 | +80.6% |
| `alpha_032_xauusd_1h_donchian_breakout_20_10_lo` | XAUUSD | 1h | long_only | +17.8% | +4.2% | 21.6% | 0.35 | 0.19 | 0.66 | +12.6% | 391 | 37.3% | 1.13 | +102.2% |
| `alpha_033_xauusd_1h_donchian_breakout_40_15_14_0_9_lo` | XAUUSD | 1h | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +102.2% |
| `alpha_034_xauusd_4h_donchian_breakout_55_20_lo` | XAUUSD | 4h | long_only | +27.3% | +5.0% | 21.6% | 0.43 | 0.10 | 0.95 | +24.9% | 70 | 40.0% | 1.49 | +97.0% |
| `alpha_035_xauusd_15m_donchian_breakout_60_20_14_0_85_lo` | XAUUSD | 15m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +53.6% |
| `alpha_036_ethusdt_30m_donchian_breakout_40_10_ls` | ETHUSDT | 30m | long_short | -65.3% | -29.7% | 69.7% | -0.48 | -0.63 | -0.09 | -12.0% | 974 | 35.5% | 0.92 | -15.8% |
| `alpha_037_ethusdt_1h_donchian_breakout_24_12_ls` | ETHUSDT | 1h | long_short | -83.6% | -36.4% | 90.0% | -0.61 | -0.95 | 0.10 | -10.9% | 808 | 33.8% | 0.88 | +41.8% |
| `alpha_038_ethusdt_4h_donchian_breakout_20_10_lo` | ETHUSDT | 4h | long_only | -15.5% | -3.3% | 54.6% | 0.11 | 0.07 | 0.22 | +2.1% | 151 | 28.5% | 1.08 | -61.4% |
| `alpha_039_ethusdt_1d_donchian_breakout_20_10_ls` | ETHUSDT | 1d | long_short | +88.5% | +11.2% | 80.0% | 0.48 | 0.63 | 0.06 | -16.8% | 62 | 40.3% | 1.53 | +228.7% |
| `alpha_040_ethusdt_15m_donchian_breakout_80_20_14_0_85_ls` | ETHUSDT | 15m | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -53.6% |
| `alpha_041_xauusd_1d_ibs_reversion_0_2_0_85_0_7_5_lo` | XAUUSD | 1d | long_only | +17.6% | +2.7% | 18.8% | 0.31 | 0.56 | -0.00 | -1.9% | 223 | 63.2% | 1.17 | +94.3% |
| `alpha_042_xauusd_1d_ibs_reversion_0_25_0_8_0_75_100_5_lo` | XAUUSD | 1d | long_only | +24.2% | +3.7% | 11.0% | 0.46 | 0.40 | 0.57 | +11.2% | 160 | 62.5% | 1.30 | +94.3% |
| `alpha_043_xauusd_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls` | XAUUSD | 4h | long_short | -66.6% | -19.7% | 67.8% | -1.35 | -1.06 | -1.85 | -46.6% | 2,109 | 55.8% | 0.79 | +97.0% |
| `alpha_044_xauusd_1h_ibs_reversion_0_12_0_88_0_6_200_8_lo` | XAUUSD | 1h | long_only | -9.5% | -2.5% | 13.7% | -0.41 | -0.04 | -1.17 | -8.6% | 1,847 | 54.7% | 0.94 | +102.2% |
| `alpha_045_xauusd_15m_ibs_reversion_0_1_0_9_0_65_100_12_lo_sl0_6t` | XAUUSD | 15m | long_only | -84.2% | -52.7% | 84.2% | -10.11 | -9.36 | -11.91 | -48.0% | 5,704 | 35.8% | 0.48 | +53.6% |
| `alpha_046_ethusdt_1d_ibs_reversion_0_2_0_8_0_7_0_3_100_5_ls` | ETHUSDT | 1d | long_short | -73.9% | -20.1% | 82.3% | -0.29 | -0.49 | 0.29 | +6.5% | 214 | 58.9% | 0.86 | +222.8% |
| `alpha_047_ethusdt_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls` | ETHUSDT | 4h | long_short | -90.2% | -37.1% | 91.4% | -0.77 | -0.83 | -0.59 | -35.9% | 1,900 | 59.2% | 0.88 | -62.1% |
| `alpha_048_ethusdt_1h_ibs_reversion_0_12_0_88_0_65_200_8_lo` | ETHUSDT | 1h | long_only | -43.4% | -13.3% | 45.2% | -0.86 | -0.45 | -1.94 | -28.8% | 1,185 | 54.1% | 0.84 | +39.3% |
| `alpha_049_ethusdt_15m_ibs_reversion_0_1_0_9_0_65_96_12_lo_sl1_5t` | ETHUSDT | 15m | long_only | -94.9% | -70.2% | 95.0% | -7.75 | -6.61 | -10.91 | -67.9% | 3,336 | 43.9% | 0.51 | -54.4% |
| `alpha_050_ethusdt_1d_ibs_reversion_0_15_0_85_0_75_4_lo` | ETHUSDT | 1d | long_only | -76.8% | -21.7% | 81.9% | -0.48 | -0.42 | -0.77 | -31.8% | 148 | 51.4% | 0.73 | +222.8% |
| `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | long_short | +6.9% | +2.7% | 16.1% | 0.27 | -0.36 | 1.31 | +15.7% | 772 | 43.9% | 1.05 | +53.6% |
| `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | long_short | -15.0% | -6.4% | 24.3% | -1.13 | -2.43 | 2.27 | +8.9% | 435 | 39.8% | 0.80 | +53.6% |
| `alpha_053_xauusd_30m_asia_range_breakout_0_7_20_lo` | XAUUSD | 30m | long_only | -14.0% | -4.9% | 17.2% | -0.55 | -0.35 | -0.92 | -8.4% | 532 | 44.5% | 0.89 | +80.6% |
| `alpha_054_xauusd_1h_session_time_7_15_long_inside_lo` | XAUUSD | 1h | long_only | -27.3% | -7.7% | 30.7% | -0.59 | -0.33 | -1.00 | -19.8% | 1,460 | 46.9% | 0.91 | +102.2% |
| `alpha_055_xauusd_1h_session_time_13_20_short_inside_so` | XAUUSD | 1h | short_only | -25.1% | -7.0% | 43.8% | -0.56 | -1.73 | 0.97 | +18.6% | 1,460 | 45.3% | 0.92 | +102.2% |
| `alpha_056_ethusdt_1h_session_time_0_8_long_inside_lo` | ETHUSDT | 1h | long_only | -70.4% | -26.3% | 74.8% | -0.88 | -0.25 | -2.57 | -58.1% | 1,460 | 48.4% | 0.87 | +39.3% |
| `alpha_057_ethusdt_1h_session_time_8_16_long_inside_lo` | ETHUSDT | 1h | long_only | -89.2% | -42.6% | 90.2% | -1.38 | -1.21 | -1.71 | -60.6% | 1,460 | 45.0% | 0.82 | +39.3% |
| `alpha_058_ethusdt_1h_session_time_20_4_long_inside_lo` | ETHUSDT | 1h | long_only | -36.7% | -10.8% | 53.4% | -0.17 | 0.30 | -1.34 | -44.1% | 1,461 | 48.2% | 0.97 | +39.3% |
| `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls` | ETHUSDT | 15m | long_short | +98.5% | +32.1% | 41.7% | 0.83 | 1.04 | 0.21 | +0.6% | 825 | 45.0% | 1.15 | -54.4% |
| `alpha_060_ethusdt_30m_asia_range_breakout_0_7_21_2_5_ls_sl2tp4` | ETHUSDT | 30m | long_short | -55.0% | -23.3% | 60.1% | -0.89 | -0.74 | -1.23 | -27.7% | 681 | 41.0% | 0.86 | -17.3% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#2** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#3** | `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | 1.25 | +47.9% | 25.4% | 610 | 0.00 | `2026-11-29` |
| **#4** | `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | 1.23 | +14.6% | 15.8% | 772 | 0.00 | `2026-11-29` |
| **#5** | `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | 1.18 | +49.7% | 16.0% | 100 | 0.00 | `2026-11-29` |
| **#6** | `alpha_011_xauusd_4h_ma_cross_ema_5_20_ls` | XAUUSD | 4h | 1.08 | +40.5% | 34.8% | 621 | 0.00 | `2026-11-28` |
| **#7** | `alpha_124_xauusd_4h_ma_cross_ema_8_26_ls` | XAUUSD | 4h | 1.05 | +41.2% | 26.4% | 411 | 0.00 | `2026-11-28` |
| **#8** | `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | 1.04 | +30.7% | 22.5% | 472 | 0.00 | `2026-11-29` |
| **#9** | `alpha_083_xauusd_4h_heiken_ma_cross_ema_8_21_lo` | XAUUSD | 4h | 1.01 | +29.6% | 21.8% | 216 | 0.00 | `2026-11-26` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_030_ethusdt_1d_momentum_roc_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_046_ethusdt_1d_ibs_reversion_0_2_0_8_0_7_0_3_100_5_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_038_ethusdt_4h_donchian_breakout_20_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_037_ethusdt_1h_donchian_breakout_24_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_023_xauusd_4h_momentum_roc_48_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_039_ethusdt_1d_donchian_breakout_20_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_025_xauusd_30m_momentum_roc_28_0_25_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_033_xauusd_1h_donchian_breakout_40_15_14_0_9_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_035_xauusd_15m_donchian_breakout_60_20_14_0_85_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_040_ethusdt_15m_donchian_breakout_80_20_14_0_85_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_041_xauusd_1d_ibs_reversion_0_2_0_85_0_7_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_036_ethusdt_30m_donchian_breakout_40_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_021_xauusd_1h_momentum_roc_14_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_028_ethusdt_4h_momentum_roc_42_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_059_ethusdt_15m_asia_range_breakout_0_7_21_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_047_ethusdt_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_027_ethusdt_4h_momentum_roc_18_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_050_ethusdt_1d_ibs_reversion_0_15_0_85_0_75_4_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_026_ethusdt_1h_momentum_roc_24_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_053_xauusd_30m_asia_range_breakout_0_7_20_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_054_xauusd_1h_session_time_7_15_long_inside_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_044_xauusd_1h_ibs_reversion_0_12_0_88_0_6_200_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_060_ethusdt_30m_asia_range_breakout_0_7_21_2_5_ls_sl2tp4`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_058_ethusdt_1h_session_time_20_4_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_057_ethusdt_1h_session_time_8_16_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_043_xauusd_4h_ibs_reversion_0_15_0_85_0_65_0_35_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_048_ethusdt_1h_ibs_reversion_0_12_0_88_0_65_200_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_056_ethusdt_1h_session_time_0_8_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_049_ethusdt_15m_ibs_reversion_0_1_0_9_0_65_96_12_lo_sl1_5t`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_045_xauusd_15m_ibs_reversion_0_1_0_9_0_65_100_12_lo_sl0_6t`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
