# Alpha_mining — Alpha Mining Daily Summary (2026-11-29)

- **Generated (UTC):** `2026-11-29T13:00:25Z`
- **Models Tested Today:** `11` (`ETHUSDT`: 5, `XAUUSD`: 6) | **Rounds:** `[1, 3]` | **Cumulative Trials (`N_trials`):** `140`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=140` trials = `0.232909`; `DSR≈` is the probability a model beats that haircut.
- **XAUUSD data:** public feed is `PAXGUSDT` (gold-backed, 24/7) as a PROXY for broker XAUUSD; costs 2 bps/side. ETHUSDT = Binance USD-M perp, 5 bps/side.

## 1. โมเดลที่ Mine วันนี้ (2026-11-29 — 11 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | long_short | -14.8% | -6.3% | 24.3% | -1.11 | -2.29 | 2.07 | +7.9% | 433 | 39.7% | 0.80 | +57.8% |
| `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | long_short | +25.3% | +4.6% | 35.5% | 0.44 | -0.44 | 1.97 | +51.1% | 481 | 44.9% | 1.12 | +104.0% |
| `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | long_short | +80.1% | +12.5% | 25.4% | 0.76 | 0.46 | 1.25 | +47.9% | 610 | 32.8% | 1.28 | +104.0% |
| `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | long_only | +93.8% | +11.7% | 16.0% | 0.81 | 0.58 | 1.18 | +49.7% | 100 | 36.0% | 2.33 | +103.2% |
| `alpha_022_xauusd_4h_momentum_roc_24_lo` | XAUUSD | 4h | long_only | +76.3% | +12.0% | 22.5% | 0.85 | 0.76 | 1.04 | +30.7% | 472 | 34.8% | 1.42 | +104.1% |
| `alpha_029_ethusdt_1d_momentum_roc_14_lo` | ETHUSDT | 1d | long_only | +681.2% | +40.9% | 46.2% | 0.91 | 0.98 | 0.72 | +50.9% | 125 | 36.0% | 1.97 | +166.7% |
| `alpha_100_ethusdt_4h_vol_expansion_breakout_14_1_6_8_ls` | ETHUSDT | 4h | long_short | +34.5% | +6.1% | 41.1% | 0.34 | 0.34 | 0.35 | +9.9% | 321 | 46.7% | 1.13 | -62.9% |
| `alpha_006_ethusdt_1h_momentum_roc_14_lo` | ETHUSDT | 1h | long_only | -68.0% | -24.8% | 77.1% | -0.40 | 0.32 | -2.20 | -71.7% | 2,281 | 26.3% | 0.93 | +29.2% |
| `alpha_007_ethusdt_1h_momentum_roc_90_lo` | ETHUSDT | 1h | long_only | -41.4% | -12.5% | 69.2% | -0.08 | 0.41 | -1.41 | -54.0% | 864 | 27.2% | 0.98 | +29.2% |
| `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo` | ETHUSDT | 15m | long_only | -76.9% | -44.8% | 76.9% | -1.03 | -0.45 | -2.67 | -58.2% | 1,843 | 32.6% | 0.88 | -53.0% |
| `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | long_short | +6.0% | +2.4% | 15.8% | 0.25 | -0.34 | 1.23 | +14.6% | 772 | 43.9% | 1.04 | +57.8% |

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

- `alpha_007_ethusdt_1h_momentum_roc_90_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_006_ethusdt_1h_momentum_roc_14_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_008_ethusdt_15m_heiken_ma_cross_sma_12_26_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
