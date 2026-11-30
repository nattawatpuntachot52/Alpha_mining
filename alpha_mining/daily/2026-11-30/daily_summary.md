# Alpha_mining — Alpha Mining Daily Summary (2026-11-30)

- **Generated (UTC):** `2026-11-30T02:15:48Z`
- **Models Tested Today:** `10` (`ETHUSDT`: 5, `XAUUSD`: 5) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `150`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=150` trials = `0.228147`; `DSR≈` is the probability a model beats that haircut.
- **XAUUSD data:** public feed is `PAXGUSDT` (gold-backed, 24/7) as a PROXY for broker XAUUSD; costs 2 bps/side. ETHUSDT = Binance USD-M perp, 5 bps/side.

## 1. โมเดลที่ Mine วันนี้ (2026-11-30 — 10 โมเดล)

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

- `alpha_148_ethusdt_1d_kalman_efficiency_trend_12_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_145_xauusd_4h_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_149_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_147_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_144_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_150_ethusdt_1d_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_146_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_141_xauusd_4h_hurst_variance_regime_3_36_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
