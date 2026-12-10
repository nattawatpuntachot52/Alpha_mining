# Alpha_mining — Alpha Mining Daily Summary (2026-12-02)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `80` (`ETHUSDT`: 30, `NASDAQ`: 20, `XAUUSD`: 30) | **Rounds:** `[1, 2, 3, 4]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-02 — 80 โมเดล)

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
| `alpha_401_xauusd_1d_hurst_variance_regime_3_48_0_16_1_8_ls` | XAUUSD | 1d | long_short | -38.3% | -7.7% | 39.6% | -0.77 | -0.65 | -0.97 | -22.0% | 170 | 41.2% | 0.63 | +93.4% |
| `alpha_402_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | -2.2% | -0.4% | 7.1% | -0.16 | 0.15 | -0.58 | -3.3% | 3 | 33.3% | 0.54 | +93.4% |
| `alpha_403_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_ls` | XAUUSD | 1d | long_short | +33.7% | +5.0% | 20.2% | 0.40 | 0.08 | 0.85 | +32.7% | 50 | 38.0% | 1.54 | +93.4% |
| `alpha_404_xauusd_1d_liquidity_sweep_reversal_16_0_38_10_ls` | XAUUSD | 1d | long_short | -28.7% | -5.5% | 38.3% | -0.28 | 0.06 | -0.71 | -29.0% | 94 | 51.1% | 0.78 | +93.4% |
| `alpha_405_xauusd_1d_comp_kalman_eff_ibs_revers_dip_in_ls` | XAUUSD | 1d | long_short | +10.8% | +1.7% | 18.2% | 0.22 | 0.24 | 0.21 | +3.5% | 139 | 62.6% | 1.14 | +93.4% |
| `alpha_406_ethusdt_1d_comp_kalman_eff_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +217.1% | +21.6% | 44.5% | 0.66 | 0.41 | 1.33 | +124.0% | 55 | 49.1% | 1.84 | +265.9% |
| `alpha_407_ethusdt_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | ETHUSDT | 1d | long_only | -28.7% | -5.6% | 64.8% | 0.04 | 0.37 | -0.58 | -46.6% | 31 | 67.7% | 1.01 | +265.9% |
| `alpha_408_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -16.7% | -3.0% | 34.1% | 0.00 | 0.24 | -0.73 | -25.5% | 56 | 50.0% | 0.96 | +265.9% |
| `alpha_409_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -24.5% | -4.7% | 32.4% | -0.31 | 0.35 | -0.80 | -29.6% | 6 | 33.3% | 0.22 | +265.9% |
| `alpha_410_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +333.3% | +28.2% | 48.8% | 0.78 | 0.91 | 0.35 | +11.4% | 18 | 66.7% | 4.05 | +265.9% |
| `alpha_411_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1d | long_short | -52.0% | -11.5% | 54.6% | -0.65 | -0.60 | -0.82 | -34.8% | 68 | 54.4% | 0.46 | +93.4% |
| `alpha_412_xauusd_1d_hurst_variance_regime_3_48_0_2_2_0_lo` | XAUUSD | 1d | long_only | +4.7% | +0.8% | 9.7% | 0.18 | -0.29 | 0.89 | +10.4% | 61 | 45.9% | 1.19 | +93.4% |
| `alpha_413_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | XAUUSD | 1d | long_only | +4.2% | +0.7% | 5.2% | 0.26 | 0.81 | 0.11 | +0.7% | 2 | 100.0% | 999.00 | +93.4% |
| `alpha_414_xauusd_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo` | XAUUSD | 1d | long_only | +14.5% | +2.3% | 18.3% | 0.24 | 0.21 | 0.32 | +7.3% | 27 | 44.4% | 1.42 | +93.4% |
| `alpha_415_xauusd_1d_liquidity_sweep_reversal_16_0_38_16_lo` | XAUUSD | 1d | long_only | +14.0% | +2.2% | 21.7% | 0.26 | 0.44 | 0.09 | +0.3% | 36 | 55.6% | 1.36 | +93.4% |
| `alpha_416_xauusd_1d_comp_kalman_eff_impulse_ef_agree_lo` | XAUUSD | 1d | long_only | -0.4% | -0.1% | 22.4% | 0.05 | 0.07 | 0.03 | -1.2% | 37 | 51.4% | 1.04 | +93.4% |
| `alpha_417_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 1d | long_short | -50.7% | -11.1% | 54.3% | -0.63 | -0.57 | -0.80 | -34.5% | 56 | 53.6% | 0.43 | +93.4% |
| `alpha_418_xauusd_1d_hurst_variance_regime_3_48_0_2_2_0_ls` | XAUUSD | 1d | long_short | -27.5% | -5.2% | 27.9% | -0.71 | -0.77 | -0.66 | -11.1% | 124 | 39.5% | 0.63 | +93.4% |
| `alpha_419_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | XAUUSD | 1d | long_short | -2.7% | -0.5% | 12.7% | -0.11 | -0.27 | 0.11 | +0.7% | 3 | 66.7% | 0.62 | +93.4% |
| `alpha_420_xauusd_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls` | XAUUSD | 1d | long_short | +11.8% | +1.9% | 22.7% | 0.20 | -0.00 | 0.49 | +15.2% | 45 | 44.4% | 1.26 | +93.4% |
| `alpha_421_ethusdt_1d_liquidity_sweep_reversal_16_0_38_16_lo` | ETHUSDT | 1d | long_only | +1.1% | +0.2% | 58.2% | 0.23 | 0.48 | -0.35 | -37.3% | 39 | 48.7% | 1.24 | +170.2% |
| `alpha_422_ethusdt_1d_comp_kalman_eff_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +223.4% | +21.6% | 28.0% | 0.79 | 0.85 | 0.65 | +27.2% | 29 | 55.2% | 2.72 | +170.2% |
| `alpha_423_ethusdt_1d_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 1d | long_only | +53.6% | +7.4% | 40.2% | 0.39 | 0.69 | -0.71 | -24.4% | 47 | 48.9% | 1.56 | +170.2% |
| `alpha_424_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -75.4% | -20.9% | 83.5% | -0.33 | -0.27 | -0.48 | -38.2% | 176 | 47.7% | 0.83 | +170.2% |
| `alpha_425_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -79.4% | -23.2% | 80.1% | -0.52 | -0.16 | -1.28 | -66.0% | 55 | 49.1% | 0.52 | +170.2% |
| `alpha_426_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +229.0% | +22.0% | 81.5% | 0.63 | 0.45 | 1.20 | +148.3% | 54 | 38.9% | 1.77 | +170.2% |
| `alpha_427_ethusdt_1d_liquidity_sweep_reversal_24_0_28_6_ls` | ETHUSDT | 1d | long_short | -85.6% | -27.7% | 90.1% | -0.32 | -0.17 | -0.80 | -55.6% | 98 | 48.0% | 0.72 | +170.2% |
| `alpha_428_ethusdt_1d_comp_hurst_vari_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -96.3% | -42.3% | 97.2% | -0.37 | -0.19 | -1.04 | -74.1% | 56 | 42.9% | 0.42 | +170.2% |
| `alpha_429_ethusdt_1d_thermo_entropy_regime_45_1_2_0_25_lo` | ETHUSDT | 1d | long_only | -39.1% | -8.0% | 56.3% | -0.24 | -0.37 | 0.70 | +9.7% | 15 | 60.0% | 0.47 | +170.2% |
| `alpha_430_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -42.2% | -8.7% | 61.6% | -0.11 | -0.10 | -0.13 | -13.1% | 91 | 50.5% | 0.89 | +170.2% |
| `alpha_431_nasdaq_1d_comp_kalman_eff_donchian_b_filter_lo` | NASDAQ | 1d | long_only | +0.9% | +1.4% | 10.4% | 0.19 | 0.38 | -0.54 | -0.7% | 3 | 33.3% | 1.29 | +12.7% |
| `alpha_432_nasdaq_1d_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 1d | long_only | -2.4% | -3.7% | 8.5% | -0.42 | -0.64 | 0.71 | +0.5% | 4 | 50.0% | 0.18 | +12.7% |
| `alpha_433_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_ls` | NASDAQ | 1d | long_short | +13.9% | +22.0% | 8.3% | 1.37 | 0.49 | 2.51 | +11.6% | 17 | 76.5% | 2.49 | +12.7% |
| `alpha_434_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +1.9% | +2.9% | 6.0% | 0.40 | -1.41 | 2.93 | +6.1% | 2 | 50.0% | 1.52 | +12.7% |
| `alpha_435_nasdaq_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls` | NASDAQ | 1d | long_short | -1.8% | -2.7% | 20.8% | -0.03 | -0.57 | 0.74 | +3.3% | 6 | 33.3% | 0.94 | +12.7% |
| `alpha_436_nasdaq_1d_liquidity_sweep_reversal_16_0_38_6_ls` | NASDAQ | 1d | long_short | +2.5% | +3.9% | 11.1% | 0.31 | 0.66 | -0.27 | -1.6% | 13 | 46.1% | 1.22 | +12.7% |
| `alpha_437_nasdaq_1d_comp_kalman_eff_donchian_b_filter_ls` | NASDAQ | 1d | long_short | +6.4% | +9.9% | 12.6% | 0.61 | 0.16 | 1.21 | +5.8% | 5 | 40.0% | 2.33 | +12.7% |
| `alpha_438_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_ls` | NASDAQ | 1d | long_short | -3.5% | -5.3% | 14.2% | -0.29 | -1.36 | 1.73 | +5.6% | 45 | 33.3% | 0.89 | +12.7% |
| `alpha_439_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_lo` | NASDAQ | 1d | long_only | +8.3% | +12.9% | 4.4% | 1.18 | 0.63 | 1.97 | +6.0% | 10 | 80.0% | 3.79 | +12.7% |
| `alpha_440_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +3.0% | +4.7% | 2.3% | 0.94 | 0.00 | 1.73 | +3.0% | 1 | 100.0% | 999.00 | +12.7% |
| `alpha_441_xauusd_1d_liquidity_sweep_reversal_16_0_38_16_ls` | XAUUSD | 1d | long_short | -39.1% | -7.9% | 48.8% | -0.39 | -0.24 | -0.61 | -27.8% | 81 | 49.4% | 0.69 | +93.4% |
| `alpha_442_xauusd_1d_comp_kalman_eff_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | -0.9% | -0.2% | 24.0% | 0.05 | -0.12 | 0.27 | +5.7% | 60 | 50.0% | 1.03 | +93.4% |
| `alpha_443_xauusd_1d_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 1d | long_short | -13.9% | -2.5% | 22.8% | -0.14 | -0.29 | 0.08 | -0.1% | 124 | 38.7% | 0.86 | +93.4% |
| `alpha_444_xauusd_1d_hurst_variance_regime_3_72_0_12_1_6_lo` | XAUUSD | 1d | long_only | -10.5% | -1.8% | 19.0% | -0.20 | -0.42 | 0.07 | +0.3% | 82 | 50.0% | 0.82 | +93.4% |
| `alpha_445_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | XAUUSD | 1d | long_only | +1.0% | +0.2% | 5.1% | 0.07 | 0.03 | 0.12 | +0.8% | 23 | 52.2% | 1.10 | +93.4% |
| `alpha_446_xauusd_1d_kalman_efficiency_trend_12_8_0_25_3_30_lo` | XAUUSD | 1d | long_only | +46.1% | +6.5% | 18.5% | 0.52 | 0.42 | 0.70 | +23.7% | 33 | 39.4% | 2.12 | +93.4% |
| `alpha_447_xauusd_1d_liquidity_sweep_reversal_24_0_28_6_lo` | XAUUSD | 1d | long_only | +7.6% | +1.2% | 16.7% | 0.20 | -0.09 | 0.51 | +10.3% | 44 | 47.7% | 1.24 | +93.4% |
| `alpha_448_xauusd_1d_comp_hurst_vari_liquidity_dip_in_lo` | XAUUSD | 1d | long_only | -16.9% | -3.0% | 24.5% | -0.38 | 0.19 | -1.09 | -19.7% | 31 | 45.2% | 0.59 | +93.4% |
| `alpha_449_xauusd_1d_thermo_entropy_regime_45_1_2_0_25_ls` | XAUUSD | 1d | long_short | -10.1% | -1.8% | 24.6% | -0.13 | -0.49 | 0.27 | +5.2% | 80 | 41.2% | 0.78 | +93.4% |
| `alpha_450_xauusd_1d_hurst_variance_regime_3_72_0_12_1_6_ls` | XAUUSD | 1d | long_short | -38.9% | -7.9% | 41.9% | -0.73 | -0.63 | -0.93 | -21.2% | 172 | 45.4% | 0.64 | +93.4% |
| `alpha_451_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -50.9% | -11.2% | 64.4% | -0.34 | 0.33 | -1.17 | -59.2% | 28 | 53.6% | 0.58 | +169.8% |
| `alpha_452_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +344.4% | +28.2% | 62.8% | 0.74 | 0.79 | 0.61 | +34.4% | 27 | 44.4% | 2.70 | +169.8% |
| `alpha_453_ethusdt_1d_liquidity_sweep_reversal_24_0_28_6_lo` | ETHUSDT | 1d | long_only | -54.7% | -12.4% | 69.3% | -0.20 | 0.25 | -1.21 | -59.8% | 41 | 41.5% | 0.73 | +169.8% |
| `alpha_454_ethusdt_1d_comp_hurst_vari_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | -75.2% | -20.7% | 78.5% | -0.46 | -0.30 | -0.83 | -47.1% | 22 | 45.5% | 0.39 | +169.8% |
| `alpha_455_ethusdt_1d_fluid_reynolds_breakout_8_28_20_0_35_lo` | ETHUSDT | 1d | long_only | +274.5% | +24.6% | 34.5% | 0.82 | 1.01 | 0.19 | +3.3% | 40 | 47.5% | 2.98 | +169.8% |
| `alpha_456_ethusdt_1d_hurst_variance_regime_3_72_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -90.0% | -31.8% | 90.8% | -1.01 | -1.09 | -0.85 | -48.0% | 115 | 35.6% | 0.49 | +169.8% |
| `alpha_457_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -80.1% | -23.6% | 80.9% | -0.41 | -0.15 | -0.99 | -62.4% | 50 | 44.0% | 0.60 | +169.8% |
| `alpha_458_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +131.0% | +15.0% | 85.0% | 0.54 | 0.40 | 1.02 | +107.1% | 49 | 40.8% | 1.59 | +169.8% |
| `alpha_459_ethusdt_1d_liquidity_sweep_reversal_24_0_28_10_ls` | ETHUSDT | 1d | long_short | -94.5% | -38.3% | 95.4% | -0.25 | 0.06 | -1.34 | -81.0% | 83 | 41.0% | 0.60 | +169.8% |
| `alpha_460_ethusdt_1d_comp_hurst_vari_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | -30.6% | -5.9% | 75.4% | 0.08 | 0.16 | -0.11 | -24.2% | 40 | 55.0% | 1.06 | +169.8% |
| `alpha_461_nasdaq_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo` | NASDAQ | 1d | long_only | +1.6% | +2.4% | 9.9% | 0.28 | 0.95 | -1.79 | -3.2% | 3 | 33.3% | 1.39 | +13.9% |
| `alpha_462_nasdaq_1d_liquidity_sweep_reversal_16_0_38_10_lo` | NASDAQ | 1d | long_only | +2.5% | +3.8% | 12.3% | 0.30 | 1.49 | -1.21 | -5.9% | 6 | 50.0% | 1.27 | +13.9% |
| `alpha_463_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_lo` | NASDAQ | 1d | long_only | -6.6% | -9.8% | 11.5% | -1.11 | -0.34 | -3.29 | -5.0% | 8 | 62.5% | 0.45 | +13.9% |
| `alpha_464_nasdaq_1d_kinematic_jerk_momentum_12_6_14_0_15_ls` | NASDAQ | 1d | long_short | -11.6% | -17.1% | 16.8% | -1.42 | -2.77 | 1.14 | +3.1% | 37 | 27.0% | 0.50 | +13.9% |
| `alpha_465_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_ls` | NASDAQ | 1d | long_short | +10.3% | +16.1% | 4.2% | 1.39 | 0.81 | 2.25 | +7.2% | 13 | 76.9% | 4.11 | +13.9% |
| `alpha_466_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +3.0% | +4.6% | 2.3% | 0.94 | 0.00 | 1.73 | +3.0% | 1 | 100.0% | 999.00 | +13.9% |
| `alpha_467_nasdaq_1d_kalman_efficiency_trend_12_5_0_4_3_30_ls` | NASDAQ | 1d | long_short | +3.8% | +5.8% | 14.5% | 0.39 | 0.30 | 0.55 | +2.3% | 5 | 40.0% | 1.53 | +13.9% |
| `alpha_468_nasdaq_1d_liquidity_sweep_reversal_16_0_38_10_ls` | NASDAQ | 1d | long_short | -3.4% | -5.1% | 12.5% | -0.17 | 0.44 | -1.22 | -6.2% | 11 | 45.5% | 0.87 | +13.9% |
| `alpha_469_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_ls` | NASDAQ | 1d | long_short | -10.2% | -15.1% | 15.9% | -1.04 | -0.82 | -1.44 | -5.6% | 17 | 52.9% | 0.58 | +13.9% |
| `alpha_470_nasdaq_1d_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1d | long_short | +0.7% | +1.1% | 11.9% | 0.15 | 0.61 | -0.55 | -3.2% | 10 | 60.0% | 1.11 | +13.9% |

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

- `alpha_434_nasdaq_1d_vwap_volume_dislocation_20_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_433_nasdaq_1d_hurst_variance_regime_3_48_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_465_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_439_nasdaq_1d_hurst_variance_regime_3_48_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_440_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_466_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_437_nasdaq_1d_comp_kalman_eff_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_426_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_458_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_399_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_435_nasdaq_1d_kalman_efficiency_trend_12_5_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_432_nasdaq_1d_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `TRADES_LT_30`
- `alpha_429_ethusdt_1d_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_422_ethusdt_1d_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_452_ethusdt_1d_kalman_efficiency_trend_12_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_467_nasdaq_1d_kalman_efficiency_trend_12_5_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_392_xauusd_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_410_ethusdt_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_414_xauusd_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_445_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_413_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_419_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_443_xauusd_1d_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_416_xauusd_1d_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_460_ethusdt_1d_comp_hurst_vari_vwap_volum_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_430_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_436_nasdaq_1d_liquidity_sweep_reversal_16_0_38_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_396_ethusdt_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_421_ethusdt_1d_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_397_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_395_xauusd_1d_kinematic_jerk_momentum_12_6_14_0_15_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_424_ethusdt_1d_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_431_nasdaq_1d_comp_kalman_eff_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_470_nasdaq_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_402_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_407_ethusdt_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_391_xauusd_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_441_xauusd_1d_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_418_xauusd_1d_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_400_ethusdt_1d_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_404_xauusd_1d_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_423_ethusdt_1d_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_408_ethusdt_1d_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_427_ethusdt_1d_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_409_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_417_xauusd_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_411_xauusd_1d_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_454_ethusdt_1d_comp_hurst_vari_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_456_ethusdt_1d_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_398_ethusdt_1d_vwap_volume_dislocation_20_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_450_xauusd_1d_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_401_xauusd_1d_hurst_variance_regime_3_48_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_457_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_428_ethusdt_1d_comp_hurst_vari_liquidity_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_448_xauusd_1d_comp_hurst_vari_liquidity_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_451_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_462_nasdaq_1d_liquidity_sweep_reversal_16_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_453_ethusdt_1d_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_468_nasdaq_1d_liquidity_sweep_reversal_16_0_38_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_425_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_459_ethusdt_1d_liquidity_sweep_reversal_24_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_469_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_461_nasdaq_1d_kalman_efficiency_trend_12_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_463_nasdaq_1d_comp_kalman_eff_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
