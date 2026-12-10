# Alpha_mining — Alpha Mining Daily Summary (2026-11-24)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `30` (`ETHUSDT`: 10, `NASDAQ`: 10, `XAUUSD`: 10) | **Rounds:** `[1, 2, 3]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-11-24 — 30 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_001_xauusd_1h_momentum_roc_14_lo` | XAUUSD | 1h | long_only | -66.1% | -23.7% | 67.3% | -1.76 | -2.98 | 0.00 | -2.1% | 2,663 | 24.6% | 0.76 | +108.0% |
| `alpha_002_xauusd_1h_momentum_roc_90_lo` | XAUUSD | 1h | long_only | +5.6% | +1.4% | 29.5% | 0.17 | 0.28 | 0.05 | -2.1% | 846 | 26.2% | 1.05 | +108.0% |
| `alpha_003_xauusd_15m_heiken_ma_cross_sma_12_26_x_lo` | XAUUSD | 15m | long_only | -35.1% | -16.1% | 37.0% | -1.15 | -0.41 | -2.79 | -27.0% | 1,676 | 28.3% | 0.85 | +53.3% |
| `alpha_004_xauusd_15m_ma_cross_sma_28_101_lo` | XAUUSD | 15m | long_only | +57.2% | +20.1% | 17.2% | 1.22 | 2.04 | -0.60 | -8.0% | 529 | 32.5% | 1.35 | +53.3% |
| `alpha_005_xauusd_30m_donchian_breakout_40_10_lo` | XAUUSD | 30m | long_only | +13.3% | +4.2% | 22.1% | 0.35 | 0.27 | 0.56 | +6.8% | 443 | 38.4% | 1.11 | +85.5% |
| `alpha_006_ethusdt_1h_momentum_roc_14_lo` | ETHUSDT | 1h | long_only | -66.5% | -23.9% | 76.8% | -0.38 | 0.31 | -2.08 | -70.1% | 2,284 | 26.3% | 0.94 | +43.2% |
| `alpha_007_ethusdt_1h_momentum_roc_90_lo` | ETHUSDT | 1h | long_only | -40.0% | -12.0% | 68.7% | -0.07 | 0.42 | -1.36 | -53.4% | 864 | 27.1% | 0.98 | +43.2% |
| `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo` | ETHUSDT | 15m | long_only | -76.2% | -44.2% | 76.2% | -1.01 | -0.46 | -2.53 | -57.0% | 1,845 | 32.6% | 0.88 | -55.1% |
| `alpha_009_ethusdt_30m_donchian_breakout_40_10_lo` | ETHUSDT | 30m | long_only | -14.9% | -5.2% | 55.2% | 0.03 | -0.09 | 0.31 | +4.7% | 504 | 35.5% | 1.00 | -14.5% |
| `alpha_010_ethusdt_4h_ma_cross_ema_5_20_ls` | ETHUSDT | 4h | long_short | -69.7% | -21.3% | 87.1% | -0.08 | 0.12 | -0.54 | -53.8% | 683 | 26.2% | 0.99 | -60.4% |
| `alpha_011_xauusd_4h_ma_cross_ema_5_20_ls` | XAUUSD | 4h | long_short | +46.8% | +8.0% | 34.8% | 0.51 | 0.13 | 1.11 | +42.4% | 621 | 28.5% | 1.17 | +102.5% |
| `alpha_012_xauusd_1h_session_time_20_4_long_inside_lo` | XAUUSD | 1h | long_only | +10.7% | +2.6% | 20.7% | 0.29 | 0.29 | 0.32 | +4.7% | 1,461 | 48.4% | 1.05 | +108.0% |
| `alpha_013_xauusd_1h_session_time_19_2_long_inside_lo` | XAUUSD | 1h | long_only | +3.5% | +0.9% | 23.2% | 0.13 | -0.30 | 0.71 | +12.2% | 1,461 | 46.9% | 1.02 | +108.0% |
| `alpha_014_xauusd_1h_impulse_efficiency_3_20_2_0_0_75_12_continua` | XAUUSD | 1h | long_short | -37.4% | -11.1% | 41.6% | -1.41 | -1.61 | -1.06 | -12.0% | 1,018 | 49.9% | 0.82 | +108.0% |
| `alpha_015_xauusd_1d_calendar_turn_x_long_lo` | XAUUSD | 1d | long_only | +24.6% | +3.7% | 6.9% | 0.78 | 1.09 | 0.60 | +7.8% | 72 | 58.3% | 2.09 | +98.9% |
| `alpha_016_ethusdt_1h_impulse_efficiency_3_20_2_0_0_75_12_continu` | ETHUSDT | 1h | long_short | -64.8% | -23.0% | 74.3% | -0.68 | -0.26 | -1.64 | -49.5% | 1,165 | 39.7% | 0.91 | +43.2% |
| `alpha_017_ethusdt_1d_ibs_reversion_0_2_0_85_0_7_5_lo` | ETHUSDT | 1d | long_only | -3.5% | -0.6% | 56.2% | 0.20 | 0.03 | 0.73 | +41.2% | 231 | 59.3% | 1.08 | +200.1% |
| `alpha_018_ethusdt_1h_session_time_13_21_long_inside_lo` | ETHUSDT | 1h | long_only | -94.3% | -51.2% | 95.4% | -1.39 | -1.33 | -1.53 | -62.5% | 1,460 | 44.4% | 0.80 | +43.2% |
| `alpha_019_ethusdt_4h_donchian_breakout_30_10_14_0_9_ls` | ETHUSDT | 4h | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -60.4% |
| `alpha_020_ethusdt_1h_rsi_regime_14_58_50_42_ls` | ETHUSDT | 1h | long_short | -77.6% | -31.2% | 85.3% | -0.43 | -0.69 | 0.17 | -5.9% | 1,551 | 26.8% | 0.93 | +43.2% |
| `alpha_261_nasdaq_1d_ma_cross_ema_10_50_lo` | NASDAQ | 1d | long_only | -4.3% | -7.4% | 6.9% | -0.80 | -0.37 | -1.36 | -3.5% | 2 | 0.0% | 0.00 | +18.4% |
| `alpha_262_nasdaq_1d_ma_cross_sma_20_100_lo` | NASDAQ | 1d | long_only | -5.7% | -9.7% | 8.7% | -0.97 | -0.16 | -1.79 | -5.4% | 3 | 33.3% | 0.01 | +18.4% |
| `alpha_263_nasdaq_1d_donchian_breakout_20_10_lo` | NASDAQ | 1d | long_only | +4.3% | +7.7% | 9.0% | 0.71 | 0.40 | 1.64 | +2.6% | 3 | 66.7% | 2.43 | +18.4% |
| `alpha_264_nasdaq_1d_momentum_roc_20_lo` | NASDAQ | 1d | long_only | -2.7% | -4.6% | 14.3% | -0.26 | -0.16 | -0.56 | -1.3% | 16 | 18.8% | 0.81 | +18.4% |
| `alpha_265_nasdaq_1d_ibs_reversion_0_25_0_85_0_7_5_lo` | NASDAQ | 1d | long_only | -6.2% | -10.6% | 10.9% | -0.76 | 0.55 | -4.07 | -8.7% | 29 | 55.2% | 0.71 | +18.4% |
| `alpha_266_nasdaq_1d_rsi_reversion_2_15_85_65_35_lo` | NASDAQ | 1d | long_only | +16.3% | +30.2% | 4.9% | 2.30 | 3.05 | 0.42 | +0.7% | 15 | 80.0% | 5.15 | +18.4% |
| `alpha_267_nasdaq_1d_rsi_regime_14_55_50_45_lo` | NASDAQ | 1d | long_only | +0.7% | +1.3% | 12.7% | 0.16 | 0.19 | 0.08 | +0.1% | 5 | 40.0% | 1.16 | +18.4% |
| `alpha_268_nasdaq_1d_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 1d | long_only | +1.1% | +2.0% | 10.1% | 0.24 | 0.49 | -0.89 | -0.9% | 5 | 40.0% | 1.29 | +18.4% |
| `alpha_269_nasdaq_4h_ma_cross_ema_8_26_lo` | NASDAQ | 4h | long_only | +3.7% | +6.5% | 10.9% | 0.53 | 0.75 | -0.14 | -0.4% | 19 | 36.8% | 1.26 | +18.2% |
| `alpha_270_nasdaq_4h_donchian_breakout_30_12_lo` | NASDAQ | 4h | long_only | +7.6% | +13.6% | 5.6% | 1.15 | 2.14 | -1.63 | -2.8% | 14 | 35.7% | 1.60 | +18.2% |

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

- `alpha_263_nasdaq_1d_donchian_breakout_20_10_lo`: เหตุผล `TRADES_LT_30`
- `alpha_017_ethusdt_1d_ibs_reversion_0_2_0_85_0_7_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_266_nasdaq_1d_rsi_reversion_2_15_85_65_35_lo`: เหตุผล `TRADES_LT_30`
- `alpha_009_ethusdt_30m_donchian_breakout_40_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_020_ethusdt_1h_rsi_regime_14_58_50_42_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_267_nasdaq_1d_rsi_regime_14_55_50_45_lo`: เหตุผล `TRADES_LT_30`
- `alpha_002_xauusd_1h_momentum_roc_90_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_001_xauusd_1h_momentum_roc_14_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_019_ethusdt_4h_donchian_breakout_30_10_14_0_9_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_269_nasdaq_4h_ma_cross_ema_8_26_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_010_ethusdt_4h_ma_cross_ema_5_20_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_264_nasdaq_1d_momentum_roc_20_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_004_xauusd_15m_ma_cross_sma_28_101_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_268_nasdaq_1d_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_014_xauusd_1h_impulse_efficiency_3_20_2_0_0_75_12_continua`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_261_nasdaq_1d_ma_cross_ema_10_50_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_007_ethusdt_1h_momentum_roc_90_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_018_ethusdt_1h_session_time_13_21_long_inside_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_270_nasdaq_4h_donchian_breakout_30_12_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_016_ethusdt_1h_impulse_efficiency_3_20_2_0_0_75_12_continu`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_262_nasdaq_1d_ma_cross_sma_20_100_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_006_ethusdt_1h_momentum_roc_14_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_003_xauusd_15m_heiken_ma_cross_sma_12_26_x_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_265_nasdaq_1d_ibs_reversion_0_25_0_85_0_7_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
