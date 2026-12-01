# Alpha_mining — Alpha Mining Daily Summary (2026-12-01)

- **Generated (UTC):** `2026-12-01T00:15:18Z`
- **Models Tested Today:** `10` (`ETHUSDT`: 5, `XAUUSD`: 5) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `190`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=190` trials = `0.21486`; `DSR≈` is the probability a model beats that haircut.
- **XAUUSD data:** public feed is `PAXGUSDT` (gold-backed, 24/7) as a PROXY for broker XAUUSD; costs 2 bps/side. ETHUSDT = Binance USD-M perp, 5 bps/side.

## 1. โมเดลที่ Mine วันนี้ (2026-12-01 — 10 โมเดล)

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
- `alpha_188_ethusdt_1d_kalman_efficiency_trend_12_3_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_189_ethusdt_1d_liquidity_sweep_reversal_16_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_182_xauusd_1d_vwap_volume_dislocation_20_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_187_ethusdt_1d_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_186_ethusdt_1d_hurst_variance_regime_3_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_184_xauusd_1d_liquidity_sweep_reversal_16_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_181_xauusd_1d_hurst_variance_regime_3_36_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
