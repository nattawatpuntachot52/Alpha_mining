# Alpha_mining — Alpha Mining Daily Summary (2026-12-02)

- **Generated (UTC):** `2026-12-02T00:15:19Z`
- **Models Tested Today:** `10` (`ETHUSDT`: 5, `XAUUSD`: 5) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `400`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=400` trials = `1.221526`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-02 — 10 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_391_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | -0.8% | -0.1% | 4.8% | -0.07 | 0.65 | -0.59 | -3.3% | 2 | 50.0% | 0.77 | +110.0% |
| `alpha_392_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo` | XAUUSD | 1d | long_only | +18.8% | +3.0% | 18.6% | 0.29 | 0.19 | 0.46 | +12.2% | 29 | 41.4% | 1.49 | +110.0% |
| `alpha_393_xauusd_1d_liquidity_sweep_reversal_16_0_38_10_lo` | XAUUSD | 1d | long_only | +29.3% | +4.4% | 11.0% | 0.53 | 0.52 | 0.61 | +13.5% | 41 | 63.4% | 1.80 | +110.0% |
| `alpha_394_xauusd_1d_comp_kalman_eff_ibs_revers_dip_in_lo` | XAUUSD | 1d | long_only | +27.9% | +4.3% | 12.9% | 0.58 | 0.55 | 0.65 | +10.7% | 84 | 69.0% | 1.56 | +110.0% |
| `alpha_395_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_ls` | XAUUSD | 1d | long_short | -27.5% | -5.3% | 33.5% | -0.41 | -0.40 | -0.47 | -15.5% | 243 | 32.9% | 0.77 | +110.0% |
| `alpha_396_ethusdt_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | ETHUSDT | 1d | long_only | +0.7% | +0.1% | 63.5% | 0.20 | 0.45 | -0.33 | -33.6% | 40 | 67.5% | 1.18 | +265.9% |
| `alpha_397_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -21.0% | -3.9% | 50.0% | 0.02 | 0.23 | -0.47 | -28.6% | 94 | 51.1% | 0.99 | +265.9% |
| `alpha_398_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -47.4% | -10.3% | 48.4% | -0.55 | -0.31 | -0.90 | -35.9% | 11 | 36.4% | 0.21 | +265.9% |
| `alpha_399_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +222.6% | +21.9% | 67.8% | 0.63 | 0.56 | 0.94 | +74.4% | 34 | 52.9% | 2.02 | +265.9% |
| `alpha_400_ethusdt_1d_liquidity_sweep_reversal_16_0_38_16_ls` | ETHUSDT | 1d | long_short | -86.9% | -29.1% | 90.3% | 0.06 | 0.28 | -0.67 | -71.1% | 77 | 53.2% | 0.83 | +265.9% |

## 2. Cumulative Top-9 Ranking Board (OOS Sharpe สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Sym | TF | OOS Sharpe | OOS Ret | Max DD | Trades | DSR≈ | Batch |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| **#1** | `alpha_052_xauusd_15m_asia_range_breakout_0_7_17_0_8_ls_sl0_5tp1` | XAUUSD | 15m | 2.07 | +7.9% | 24.3% | 433 | 0.00 | `2026-11-29` |
| **#2** | `alpha_065_xauusd_4h_impulse_efficiency_3_20_1_8_0_75_10_continua` | XAUUSD | 4h | 1.97 | +51.1% | 35.5% | 481 | 0.00 | `2026-11-29` |
| **#3** | `alpha_154_xauusd_1d_liquidity_sweep_reversal_16_0_28_6_lo` | XAUUSD | 1d | 1.35 | +31.3% | 9.3% | 53 | 0.00 | `2026-11-30` |
| **#4** | `alpha_241_xauusd_1d_liquidity_sweep_reversal_16_0_38_6_lo` | XAUUSD | 1d | 1.27 | +27.5% | 8.7% | 45 | 0.00 | `2026-12-01` |
| **#5** | `alpha_075_xauusd_4h_rsi_regime_14_55_50_45_ls` | XAUUSD | 4h | 1.25 | +47.9% | 25.4% | 610 | 0.00 | `2026-11-29` |
| **#6** | `alpha_051_xauusd_15m_asia_range_breakout_0_7_20_ls` | XAUUSD | 15m | 1.23 | +14.6% | 15.8% | 772 | 0.00 | `2026-11-29` |
| **#7** | `alpha_243_xauusd_1d_fluid_reynolds_breakout_10_36_20_0_45_lo` | XAUUSD | 1d | 1.20 | +36.9% | 13.9% | 37 | 0.00 | `2026-12-01` |
| **#8** | `alpha_227_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 1d | 1.20 | +37.0% | 14.2% | 41 | 0.00 | `2026-12-01` |
| **#9** | `alpha_024_xauusd_1d_momentum_roc_20_lo` | XAUUSD | 1d | 1.18 | +49.7% | 16.0% | 100 | 0.00 | `2026-11-29` |

### โมเดลวันนี้ที่ไม่ผ่าน Hard Gate

- `alpha_399_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_392_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_396_ethusdt_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_397_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_395_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_391_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_400_ethusdt_1d_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_398_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
