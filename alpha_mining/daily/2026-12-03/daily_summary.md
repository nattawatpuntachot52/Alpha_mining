# Alpha_mining — Alpha Mining Daily Summary (2026-12-03)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `186` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 26) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-03 — 186 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_471_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | XAUUSD | 1d | long_short | -13.4% | -2.4% | 22.2% | -0.23 | -0.25 | -0.20 | -5.0% | 64 | 42.2% | 0.81 | +97.2% |
| `alpha_472_xauusd_1d_kalman_efficiency_trend_12_8_0_25_3_30_ls` | XAUUSD | 1d | long_short | +52.2% | +7.3% | 23.8% | 0.50 | 0.22 | 0.91 | +39.7% | 58 | 37.9% | 1.64 | +97.2% |
| `alpha_473_xauusd_1d_liquidity_sweep_reversal_24_0_28_6_ls` | XAUUSD | 1d | long_short | -26.2% | -4.9% | 37.4% | -0.31 | -0.48 | -0.15 | -8.2% | 106 | 49.1% | 0.77 | +97.2% |
| `alpha_474_xauusd_1d_comp_hurst_vari_liquidity_dip_in_ls` | XAUUSD | 1d | long_short | -33.2% | -6.5% | 35.4% | -0.46 | -0.42 | -0.55 | -17.0% | 70 | 42.9% | 0.64 | +97.2% |
| `alpha_475_xauusd_1d_fluid_reynolds_breakout_8_28_20_0_35_ls` | XAUUSD | 1d | long_short | +25.2% | +3.8% | 16.9% | 0.37 | 0.09 | 0.73 | +23.1% | 73 | 38.4% | 1.56 | +97.2% |
| `alpha_476_xauusd_1d_hurst_variance_regime_3_72_0_16_1_8_lo` | XAUUSD | 1d | long_only | -3.5% | -0.6% | 12.0% | -0.07 | -0.34 | 0.36 | +4.5% | 53 | 52.8% | 0.91 | +97.2% |
| `alpha_477_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | XAUUSD | 1d | long_only | +12.6% | +2.0% | 7.9% | 0.38 | 0.57 | 0.19 | +2.1% | 21 | 66.7% | 2.16 | +97.2% |
| `alpha_478_xauusd_1d_kalman_efficiency_trend_12_8_0_4_3_30_lo` | XAUUSD | 1d | long_only | +25.1% | +3.8% | 21.7% | 0.34 | 0.16 | 0.61 | +19.2% | 32 | 37.5% | 1.57 | +97.2% |
| `alpha_479_xauusd_1d_liquidity_sweep_reversal_24_0_28_10_lo` | XAUUSD | 1d | long_only | +4.5% | +0.7% | 19.4% | 0.12 | 0.11 | 0.16 | +2.2% | 38 | 52.6% | 1.14 | +97.2% |
| `alpha_480_xauusd_1d_comp_hurst_vari_vwap_volum_dip_in_lo` | XAUUSD | 1d | long_only | -7.3% | -1.3% | 22.8% | -0.14 | 0.43 | -0.87 | -15.4% | 14 | 50.0% | 0.82 | +97.2% |
| `alpha_481_xauusd_1d_fluid_reynolds_breakout_10_36_20_0_45_ls` | XAUUSD | 1d | long_short | +10.4% | +1.7% | 20.8% | 0.20 | -0.19 | 0.60 | +17.9% | 68 | 30.9% | 1.25 | +97.2% |
| `alpha_482_xauusd_1d_hurst_variance_regime_3_72_0_16_1_8_ls` | XAUUSD | 1d | long_short | -26.7% | -5.0% | 29.8% | -0.59 | -0.36 | -1.03 | -16.5% | 117 | 44.4% | 0.65 | +97.2% |
| `alpha_483_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | XAUUSD | 1d | long_short | +6.6% | +1.1% | 21.3% | 0.15 | 0.33 | -0.03 | -3.7% | 55 | 52.7% | 1.15 | +97.2% |
| `alpha_484_xauusd_1d_kalman_efficiency_trend_12_8_0_4_3_30_ls` | XAUUSD | 1d | long_short | +26.7% | +4.0% | 23.7% | 0.32 | -0.01 | 0.79 | +31.6% | 54 | 38.9% | 1.36 | +97.2% |
| `alpha_485_xauusd_1d_liquidity_sweep_reversal_24_0_28_10_ls` | XAUUSD | 1d | long_short | -39.8% | -8.1% | 45.8% | -0.46 | -0.39 | -0.59 | -24.7% | 85 | 48.2% | 0.67 | +97.2% |
| `alpha_486_xauusd_1d_comp_hurst_vari_vwap_volum_dip_in_ls` | XAUUSD | 1d | long_short | -20.8% | -3.8% | 27.6% | -0.22 | -0.22 | -0.24 | -11.1% | 34 | 47.1% | 0.75 | +97.2% |
| `alpha_487_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_lo` | XAUUSD | 4h | long_only | -16.0% | -3.4% | 38.6% | -0.31 | -0.91 | 0.58 | +10.3% | 927 | 35.0% | 0.93 | +104.2% |
| `alpha_488_xauusd_1d_hurst_variance_regime_3_72_0_2_2_0_lo` | XAUUSD | 1d | long_only | -8.4% | -1.5% | 11.6% | -0.31 | -0.28 | -0.38 | -3.4% | 35 | 40.0% | 0.73 | +97.2% |
| `alpha_489_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_only | -0.3% | -0.0% | 5.5% | -0.00 | 0.29 | -0.39 | -2.7% | 8 | 62.5% | 0.99 | +97.2% |
| `alpha_490_xauusd_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo` | XAUUSD | 1d | long_only | +24.7% | +3.7% | 25.7% | 0.34 | 0.12 | 0.65 | +20.9% | 28 | 42.9% | 1.58 | +97.2% |
| `alpha_491_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_lo` | XAUUSD | 1d | long_only | -1.1% | -0.2% | 31.6% | 0.04 | 0.52 | -0.45 | -14.9% | 33 | 51.5% | 1.03 | +97.2% |
| `alpha_492_xauusd_1d_comp_hurst_vari_vwap_volum_filter_lo` | XAUUSD | 1d | long_only | +15.2% | +2.4% | 6.5% | 0.53 | 0.38 | 0.76 | +9.6% | 15 | 60.0% | 2.98 | +97.2% |
| `alpha_493_xauusd_4h_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 4h | long_only | -4.9% | -1.0% | 33.0% | -0.08 | -0.69 | 0.80 | +13.5% | 591 | 34.7% | 0.98 | +104.2% |
| `alpha_494_xauusd_1d_hurst_variance_regime_3_72_0_2_2_0_ls` | XAUUSD | 1d | long_short | -17.8% | -3.2% | 21.5% | -0.52 | -0.07 | -1.42 | -15.7% | 70 | 41.4% | 0.69 | +97.2% |
| `alpha_495_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | XAUUSD | 1d | long_short | +0.4% | +0.1% | 12.1% | 0.04 | 0.41 | -0.82 | -6.8% | 21 | 47.6% | 1.05 | +97.2% |
| `alpha_496_xauusd_1d_kalman_efficiency_trend_12_8_0_55_3_30_ls` | XAUUSD | 1d | long_short | +24.4% | +3.7% | 26.6% | 0.31 | -0.10 | 0.86 | +35.1% | 47 | 44.7% | 1.38 | +97.2% |
| `alpha_497_ethusdt_1d_fluid_reynolds_breakout_10_36_20_0_45_lo` | ETHUSDT | 1d | long_only | +108.3% | +13.0% | 38.4% | 0.55 | 0.47 | 0.81 | +36.5% | 39 | 43.6% | 2.01 | +190.0% |
| `alpha_498_ethusdt_1d_hurst_variance_regime_3_72_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -74.1% | -20.2% | 79.4% | -0.81 | -1.13 | -0.15 | -12.1% | 63 | 36.5% | 0.44 | +190.0% |
| `alpha_499_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -13.6% | -2.4% | 57.6% | 0.06 | 0.65 | -0.76 | -48.8% | 27 | 51.9% | 1.04 | +190.0% |
| `alpha_500_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +240.3% | +22.7% | 63.4% | 0.66 | 0.74 | 0.42 | +17.7% | 26 | 46.1% | 2.38 | +190.0% |
| `alpha_501_ethusdt_1d_liquidity_sweep_reversal_24_0_28_10_lo` | ETHUSDT | 1d | long_only | -57.6% | -13.3% | 72.2% | -0.16 | 0.27 | -1.19 | -62.5% | 37 | 37.8% | 0.72 | +190.0% |
| `alpha_502_ethusdt_1d_comp_hurst_vari_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | -64.9% | -16.0% | 75.4% | -0.27 | -0.23 | -0.36 | -30.9% | 20 | 50.0% | 0.58 | +190.0% |
| `alpha_503_ethusdt_4h_kinematic_jerk_momentum_8_5_14_0_12_ls` | ETHUSDT | 4h | long_short | -56.5% | -15.3% | 57.1% | -0.14 | -0.01 | -0.49 | -35.0% | 1,821 | 31.8% | 0.98 | -59.4% |
| `alpha_504_ethusdt_1d_hurst_variance_regime_3_72_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -59.9% | -14.1% | 69.0% | -0.55 | -0.75 | -0.22 | -15.8% | 51 | 37.2% | 0.53 | +190.0% |
| `alpha_505_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -52.6% | -11.7% | 52.6% | -0.37 | -0.07 | -1.02 | -41.9% | 28 | 46.4% | 0.55 | +190.0% |
| `alpha_506_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +277.3% | +24.8% | 76.2% | 0.67 | 0.43 | 1.46 | +195.7% | 40 | 50.0% | 1.92 | +190.0% |
| `alpha_507_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_ls` | ETHUSDT | 1d | long_short | -95.2% | -39.7% | 97.7% | 0.41 | 0.59 | -0.98 | -87.2% | 64 | 45.3% | 0.66 | +190.0% |
| `alpha_508_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_ls` | ETHUSDT | 1d | long_short | +8.3% | +1.3% | 43.5% | 0.16 | 0.47 | -0.46 | -18.1% | 30 | 36.7% | 1.22 | +190.0% |
| `alpha_509_ethusdt_4h_kinematic_jerk_momentum_12_6_14_0_15_ls` | ETHUSDT | 4h | long_short | +23.5% | +4.3% | 46.2% | 0.30 | 0.17 | 0.61 | +27.3% | 1,131 | 33.1% | 1.07 | -59.4% |
| `alpha_510_ethusdt_1d_hurst_variance_regime_3_72_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -52.1% | -11.5% | 60.1% | -0.61 | -0.84 | -0.17 | -9.1% | 26 | 34.6% | 0.29 | +190.0% |
| `alpha_511_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | -12.3% | -2.2% | 44.9% | -0.04 | 0.55 | -0.84 | -33.2% | 16 | 62.5% | 0.96 | +190.0% |
| `alpha_512_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +270.8% | +24.4% | 56.1% | 0.69 | 0.71 | 0.66 | +36.2% | 22 | 54.5% | 2.73 | +190.0% |
| `alpha_513_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_lo` | ETHUSDT | 1d | long_only | -39.6% | -8.1% | 69.9% | 0.04 | 0.49 | -1.09 | -63.3% | 33 | 45.5% | 0.98 | +190.0% |
| `alpha_514_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_lo` | ETHUSDT | 1d | long_only | +18.9% | +2.9% | 25.1% | 0.28 | 0.61 | -0.84 | -14.6% | 21 | 42.9% | 1.55 | +190.0% |
| `alpha_515_ethusdt_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | ETHUSDT | 4h | long_short | -90.8% | -38.0% | 94.7% | -0.67 | -0.68 | -0.66 | -48.2% | 374 | 65.0% | 0.76 | -59.4% |
| `alpha_516_ethusdt_1d_hurst_variance_regime_3_96_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -85.4% | -27.4% | 90.7% | -0.59 | -0.84 | 0.16 | -0.8% | 150 | 44.7% | 0.69 | +190.0% |
| `alpha_517_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt` | ETHUSDT | 1d | long_short | -29.4% | -5.6% | 52.8% | -0.02 | 0.31 | -0.83 | -42.5% | 28 | 42.9% | 0.90 | +190.0% |
| `alpha_518_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +563.8% | +37.1% | 74.6% | 0.85 | 0.62 | 1.51 | +202.3% | 36 | 58.3% | 2.56 | +190.0% |
| `alpha_519_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_ls` | ETHUSDT | 1d | long_short | -91.1% | -33.2% | 93.1% | -0.63 | -0.50 | -0.97 | -60.1% | 88 | 43.2% | 0.56 | +190.0% |
| `alpha_520_ethusdt_1d_comp_hurst_vari_donchian_b_filter_ls` | ETHUSDT | 1d | long_short | +41.1% | +5.9% | 39.5% | 0.34 | 0.47 | 0.05 | -4.3% | 55 | 32.7% | 1.40 | +190.0% |
| `alpha_521_ethusdt_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | ETHUSDT | 4h | long_short | -95.6% | -46.5% | 96.9% | -0.91 | -0.98 | -0.75 | -51.4% | 290 | 63.5% | 0.66 | -59.4% |
| `alpha_522_ethusdt_1d_hurst_variance_regime_3_96_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -47.1% | -10.1% | 61.9% | -0.27 | -0.41 | 0.07 | -2.7% | 81 | 44.4% | 0.75 | +190.0% |
| `alpha_523_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt` | ETHUSDT | 1d | long_only | +44.5% | +6.3% | 49.7% | 0.39 | 1.10 | -0.60 | -31.8% | 16 | 56.2% | 1.89 | +190.0% |
| `alpha_524_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +615.0% | +38.8% | 43.8% | 0.95 | 1.00 | 0.83 | +49.5% | 19 | 68.4% | 5.65 | +190.0% |
| `alpha_525_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_lo` | ETHUSDT | 1d | long_only | -62.2% | -15.0% | 74.4% | -0.33 | 0.08 | -1.18 | -58.2% | 38 | 36.8% | 0.59 | +190.0% |
| `alpha_526_ethusdt_1d_comp_hurst_vari_donchian_b_filter_lo` | ETHUSDT | 1d | long_only | -1.0% | -0.2% | 53.7% | 0.11 | 0.45 | -1.15 | -30.3% | 39 | 30.8% | 1.07 | +190.0% |
| `alpha_527_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_ls` | ETHUSDT | 4h | long_short | -67.8% | -20.3% | 70.6% | -0.40 | -0.30 | -0.64 | -36.7% | 724 | 40.3% | 0.89 | -59.4% |
| `alpha_528_ethusdt_1d_hurst_variance_regime_3_96_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -65.6% | -16.3% | 71.3% | -0.61 | -0.75 | -0.34 | -20.2% | 72 | 40.3% | 0.53 | +190.0% |
| `alpha_529_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -41.6% | -8.6% | 43.2% | -0.42 | -0.48 | -0.35 | -17.3% | 16 | 43.8% | 0.42 | +190.0% |
| `alpha_530_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +554.7% | +36.8% | 59.5% | 0.86 | 0.81 | 1.00 | +87.5% | 28 | 67.9% | 3.38 | +190.0% |
| `alpha_531_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_ls` | ETHUSDT | 1d | long_short | -94.8% | -38.9% | 95.6% | -0.30 | -0.08 | -1.13 | -74.0% | 76 | 38.2% | 0.54 | +190.0% |
| `alpha_532_ethusdt_1d_comp_hurst_vari_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | -95.0% | -39.3% | 95.6% | -0.62 | -0.41 | -1.25 | -72.2% | 133 | 50.4% | 0.60 | +190.0% |
| `alpha_533_ethusdt_4h_thermo_entropy_regime_45_1_2_0_25_ls` | ETHUSDT | 4h | long_short | +89.3% | +13.6% | 29.7% | 0.67 | 0.96 | -0.30 | -9.1% | 238 | 42.0% | 1.40 | -59.4% |
| `alpha_534_ethusdt_1d_hurst_variance_regime_3_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -42.0% | -8.7% | 59.2% | -0.36 | -0.60 | 0.11 | -0.2% | 44 | 38.6% | 0.59 | +190.0% |
| `alpha_535_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -4.6% | -0.8% | 25.9% | 0.01 | 0.17 | -0.17 | -9.4% | 10 | 60.0% | 0.96 | +190.0% |
| `alpha_536_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +537.9% | +36.2% | 41.5% | 0.94 | 1.06 | 0.55 | +23.1% | 16 | 75.0% | 8.29 | +190.0% |
| `alpha_537_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_lo` | ETHUSDT | 1d | long_only | -57.1% | -13.1% | 71.9% | -0.19 | 0.16 | -1.01 | -55.6% | 34 | 38.2% | 0.67 | +190.0% |
| `alpha_538_ethusdt_1d_comp_hurst_vari_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | -54.1% | -12.2% | 60.7% | -0.24 | -0.07 | -0.64 | -36.2% | 64 | 43.8% | 0.66 | +190.0% |
| `alpha_539_ethusdt_4h_fluid_reynolds_breakout_8_28_20_0_35_ls` | ETHUSDT | 4h | long_short | +212.7% | +25.6% | 40.6% | 0.78 | 0.84 | 0.62 | +28.5% | 343 | 33.2% | 1.37 | -59.4% |
| `alpha_540_ethusdt_1d_hurst_variance_regime_3_96_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -60.3% | -14.3% | 65.8% | -0.78 | -1.24 | -0.27 | -16.3% | 38 | 31.6% | 0.36 | +190.0% |
| `alpha_541_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti` | ETHUSDT | 1d | long_short | -43.8% | -9.2% | 47.8% | -0.28 | -0.11 | -0.63 | -30.0% | 16 | 37.5% | 0.51 | +190.0% |
| `alpha_542_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls` | ETHUSDT | 1d | long_short | +181.6% | +18.8% | 59.7% | 0.60 | 0.62 | 0.53 | +28.3% | 26 | 65.4% | 2.23 | +190.0% |
| `alpha_543_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_ls` | ETHUSDT | 1d | long_short | -93.5% | -36.7% | 97.8% | 0.41 | 0.55 | -0.94 | -75.9% | 63 | 46.0% | 0.67 | +190.0% |
| `alpha_544_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_ls` | ETHUSDT | 1d | long_short | +8.2% | +1.3% | 41.0% | 0.16 | 0.44 | -0.41 | -18.1% | 44 | 36.4% | 1.19 | +190.0% |
| `alpha_545_ethusdt_4h_fluid_reynolds_breakout_10_36_20_0_45_ls` | ETHUSDT | 4h | long_short | +158.4% | +20.9% | 43.4% | 0.70 | 0.89 | 0.27 | +4.5% | 308 | 33.8% | 1.34 | -59.4% |
| `alpha_546_ethusdt_1d_hurst_variance_regime_3_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -28.1% | -5.4% | 42.8% | -0.36 | -1.04 | 0.14 | +1.2% | 20 | 30.0% | 0.48 | +190.0% |
| `alpha_547_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti` | ETHUSDT | 1d | long_only | -5.3% | -0.9% | 42.4% | 0.03 | 0.44 | -0.51 | -23.2% | 10 | 50.0% | 1.03 | +190.0% |
| `alpha_548_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo` | ETHUSDT | 1d | long_only | +230.5% | +22.1% | 48.6% | 0.70 | 0.78 | 0.48 | +18.7% | 15 | 73.3% | 3.98 | +190.0% |
| `alpha_549_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_lo` | ETHUSDT | 1d | long_only | -34.9% | -6.9% | 62.3% | 0.05 | 0.41 | -0.85 | -54.0% | 31 | 45.2% | 0.97 | +190.0% |
| `alpha_550_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_lo` | ETHUSDT | 1d | long_only | +67.0% | +8.9% | 20.8% | 0.64 | 0.72 | 0.41 | +8.4% | 25 | 44.0% | 2.47 | +190.0% |
| `alpha_551_ethusdt_4h_kinematic_jerk_momentum_8_5_14_0_12_lo` | ETHUSDT | 4h | long_only | -50.7% | -13.2% | 55.2% | -0.29 | -0.03 | -0.96 | -38.6% | 899 | 31.4% | 0.93 | -59.4% |
| `alpha_552_ethusdt_1d_hurst_variance_regime_4_36_0_12_1_6_ls` | ETHUSDT | 1d | long_short | -93.3% | -36.3% | 94.2% | -0.51 | -0.06 | -1.79 | -83.4% | 244 | 43.0% | 0.75 | +190.0% |
| `alpha_553_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -83.2% | -25.7% | 85.2% | -0.73 | -0.31 | -1.53 | -69.4% | 53 | 45.3% | 0.43 | +190.0% |
| `alpha_554_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +396.2% | +30.6% | 72.6% | 0.74 | 0.53 | 1.45 | +194.8% | 39 | 56.4% | 2.20 | +190.0% |
| `alpha_555_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_ls` | ETHUSDT | 1d | long_short | -86.1% | -28.0% | 88.6% | -0.46 | -0.21 | -1.16 | -64.6% | 72 | 44.4% | 0.55 | +190.0% |
| `alpha_556_ethusdt_1d_comp_asymmetric_liquidity_dip_in_ls` | ETHUSDT | 1d | long_short | -17.8% | -3.2% | 56.6% | 0.05 | 0.08 | -0.24 | -3.3% | 19 | 57.9% | 0.98 | +190.0% |
| `alpha_557_ethusdt_4h_kinematic_jerk_momentum_12_6_14_0_15_lo` | ETHUSDT | 4h | long_only | +13.0% | +2.5% | 37.3% | 0.22 | 0.06 | 0.56 | +19.9% | 558 | 33.5% | 1.07 | -59.4% |
| `alpha_558_ethusdt_1d_hurst_variance_regime_4_36_0_12_1_6_lo` | ETHUSDT | 1d | long_only | -65.2% | -16.1% | 71.3% | -0.21 | 0.19 | -1.33 | -63.3% | 126 | 44.4% | 0.85 | +190.0% |
| `alpha_559_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -50.5% | -11.1% | 66.2% | -0.37 | 0.34 | -1.30 | -59.2% | 27 | 55.6% | 0.55 | +190.0% |
| `alpha_560_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo` | ETHUSDT | 1d | long_only | +616.1% | +38.9% | 43.8% | 0.91 | 1.01 | 0.65 | +36.1% | 20 | 70.0% | 5.66 | +190.0% |
| `alpha_561_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_lo` | ETHUSDT | 1d | long_only | -74.4% | -20.3% | 79.0% | -0.63 | -0.26 | -1.25 | -60.9% | 27 | 29.6% | 0.29 | +190.0% |
| `alpha_562_ethusdt_1d_comp_asymmetric_liquidity_dip_in_lo` | ETHUSDT | 1d | long_only | +22.6% | +3.5% | 26.9% | 0.27 | 0.37 | -0.51 | -4.8% | 12 | 50.0% | 1.70 | +190.0% |
| `alpha_563_ethusdt_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | ETHUSDT | 4h | long_only | -67.6% | -20.2% | 77.9% | -0.39 | -0.36 | -0.46 | -31.1% | 187 | 63.1% | 0.78 | -59.4% |
| `alpha_564_ethusdt_1d_hurst_variance_regime_4_36_0_16_1_8_ls` | ETHUSDT | 1d | long_short | -86.6% | -28.5% | 88.4% | -0.47 | 0.01 | -1.70 | -78.1% | 207 | 44.0% | 0.78 | +190.0% |
| `alpha_565_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | ETHUSDT | 1d | long_short | -79.5% | -23.2% | 82.3% | -0.47 | 0.03 | -1.45 | -74.0% | 45 | 44.4% | 0.59 | +190.0% |
| `alpha_566_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_ls` | ETHUSDT | 1d | long_short | +219.3% | +21.4% | 70.7% | 0.62 | 0.40 | 1.32 | +157.1% | 34 | 58.8% | 2.06 | +190.0% |
| `alpha_567_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_ls` | ETHUSDT | 1d | long_short | -80.7% | -24.0% | 82.3% | -0.07 | 0.14 | -0.84 | -60.7% | 61 | 45.9% | 0.63 | +190.0% |
| `alpha_568_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_ls` | ETHUSDT | 1d | long_short | -6.3% | -1.1% | 19.5% | -0.03 | 0.01 | -0.18 | -2.9% | 7 | 42.9% | 0.80 | +190.0% |
| `alpha_569_ethusdt_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | ETHUSDT | 4h | long_only | -71.4% | -22.2% | 80.7% | -0.45 | -0.50 | -0.35 | -25.9% | 147 | 60.5% | 0.72 | -59.4% |
| `alpha_570_ethusdt_1d_hurst_variance_regime_4_36_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -55.0% | -12.5% | 62.4% | -0.21 | 0.19 | -1.27 | -55.4% | 103 | 45.6% | 0.86 | +190.0% |
| `alpha_571_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt` | ETHUSDT | 1d | long_only | -17.6% | -3.2% | 66.4% | 0.03 | 0.89 | -1.16 | -60.7% | 25 | 52.0% | 0.99 | +190.0% |
| `alpha_572_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo` | ETHUSDT | 1d | long_only | +429.8% | +32.1% | 47.2% | 0.82 | 0.85 | 0.79 | +46.1% | 18 | 66.7% | 5.10 | +190.0% |
| `alpha_573_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_lo` | ETHUSDT | 1d | long_only | -62.2% | -15.0% | 68.8% | -0.34 | -0.06 | -0.84 | -51.3% | 24 | 41.7% | 0.50 | +190.0% |
| `alpha_574_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_lo` | ETHUSDT | 1d | long_only | +6.1% | +1.0% | 9.0% | 0.22 | 0.57 | -0.39 | -4.4% | 3 | 33.3% | 2.19 | +190.0% |
| `alpha_575_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_lo` | ETHUSDT | 4h | long_only | -7.5% | -1.5% | 37.7% | 0.07 | 0.12 | -0.05 | -7.0% | 362 | 40.6% | 1.03 | -59.4% |
| `alpha_576_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_ls` | ETHUSDT | 1d | long_short | -87.7% | -29.5% | 89.3% | -0.59 | -0.33 | -1.31 | -65.4% | 158 | 38.6% | 0.68 | +190.0% |
| `alpha_577_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_lo` | NASDAQ | 1d | long_only | +5.7% | +8.7% | 4.7% | 1.07 | 1.56 | 0.84 | +2.0% | 5 | 100.0% | 999.00 | +12.8% |
| `alpha_578_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +6.1% | +9.4% | 2.3% | 1.59 | 0.00 | 2.91 | +6.1% | 1 | 100.0% | 999.00 | +12.8% |
| `alpha_579_nasdaq_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo` | NASDAQ | 1d | long_only | +0.2% | +0.3% | 11.1% | 0.08 | 0.71 | -1.78 | -3.2% | 3 | 33.3% | 1.08 | +12.8% |
| `alpha_580_nasdaq_1d_liquidity_sweep_reversal_16_0_38_16_lo` | NASDAQ | 1d | long_only | -3.2% | -4.8% | 14.9% | -0.16 | 1.50 | -2.18 | -11.8% | 5 | 60.0% | 0.92 | +12.8% |
| `alpha_581_nasdaq_1d_comp_kalman_eff_impulse_ef_agree_lo` | NASDAQ | 1d | long_only | +0.8% | +1.3% | 4.2% | 0.26 | 0.29 | 0.15 | +0.1% | 3 | 66.7% | 3.26 | +12.8% |
| `alpha_582_nasdaq_1d_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1d | long_short | +6.6% | +10.2% | 9.8% | 0.63 | 1.15 | 0.10 | -0.2% | 9 | 77.8% | 3.32 | +12.8% |
| `alpha_583_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_ls` | NASDAQ | 1d | long_short | +7.9% | +12.3% | 4.7% | 1.39 | 1.83 | 1.32 | +3.4% | 7 | 100.0% | 999.00 | +12.8% |
| `alpha_584_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +6.1% | +9.4% | 2.3% | 1.59 | 0.00 | 2.91 | +6.1% | 1 | 100.0% | 999.00 | +12.8% |
| `alpha_585_nasdaq_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls` | NASDAQ | 1d | long_short | +6.7% | +10.3% | 12.9% | 0.64 | 0.71 | 0.69 | +3.1% | 4 | 50.0% | 2.15 | +12.8% |
| `alpha_586_nasdaq_1d_liquidity_sweep_reversal_16_0_38_16_ls` | NASDAQ | 1d | long_short | -9.9% | -14.6% | 15.1% | -0.59 | 0.16 | -1.79 | -10.4% | 9 | 66.7% | 0.71 | +12.8% |
| `alpha_587_nasdaq_1d_comp_kalman_eff_impulse_ef_agree_ls` | NASDAQ | 1d | long_short | -9.5% | -14.1% | 14.0% | -0.94 | -0.71 | -1.34 | -6.3% | 7 | 42.9% | 0.24 | +12.8% |
| `alpha_588_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_ls` | NASDAQ | 1d | long_short | -0.5% | -0.7% | 4.7% | -0.10 | 1.51 | -3.81 | -4.3% | 5 | 60.0% | 0.91 | +12.8% |
| `alpha_589_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +11.4% | +17.7% | 4.2% | 1.46 | 1.15 | 2.00 | +6.1% | 8 | 87.5% | 17.43 | +12.8% |
| `alpha_590_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | -3.4% | -5.1% | 9.3% | -0.36 | 0.31 | -1.10 | -4.4% | 4 | 50.0% | 0.56 | +12.8% |
| `alpha_591_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_lo` | NASDAQ | 1d | long_only | -4.7% | -7.1% | 15.5% | -0.53 | -0.19 | -1.78 | -3.2% | 4 | 25.0% | 0.46 | +12.8% |
| `alpha_592_nasdaq_1d_liquidity_sweep_reversal_24_0_28_6_lo` | NASDAQ | 1d | long_only | +8.3% | +12.9% | 9.8% | 0.89 | 1.75 | -0.03 | -0.6% | 7 | 57.1% | 3.15 | +12.8% |
| `alpha_593_nasdaq_1d_comp_hurst_vari_liquidity_dip_in_lo` | NASDAQ | 1d | long_only | +11.1% | +17.3% | 10.8% | 1.06 | 2.11 | 0.23 | +0.5% | 5 | 80.0% | 3.52 | +12.8% |
| `alpha_594_nasdaq_1d_thermo_entropy_regime_45_1_2_0_25_ls` | NASDAQ | 1d | long_short | -5.2% | -7.8% | 5.2% | -1.90 | -1.23 | -3.11 | -3.2% | 4 | 25.0% | 0.07 | +12.8% |
| `alpha_595_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_ls` | NASDAQ | 1d | long_short | +11.0% | +17.2% | 5.4% | 1.28 | 0.55 | 2.52 | +8.2% | 14 | 71.4% | 4.37 | +12.8% |
| `alpha_596_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | -3.4% | -5.2% | 9.3% | -0.36 | 0.31 | -1.09 | -4.4% | 5 | 40.0% | 0.56 | +12.8% |
| `alpha_597_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_ls` | NASDAQ | 1d | long_short | -8.7% | -12.9% | 25.4% | -0.54 | -1.36 | 0.72 | +3.2% | 7 | 28.6% | 0.56 | +12.8% |
| `alpha_598_nasdaq_1d_liquidity_sweep_reversal_24_0_28_6_ls` | NASDAQ | 1d | long_short | +6.8% | +10.4% | 9.8% | 0.65 | 1.16 | -0.18 | -1.3% | 12 | 50.0% | 1.70 | +12.8% |
| `alpha_599_nasdaq_1d_comp_hurst_vari_liquidity_dip_in_ls` | NASDAQ | 1d | long_short | +12.7% | +19.9% | 10.8% | 1.16 | 2.10 | 0.37 | +1.2% | 7 | 85.7% | 3.86 | +12.8% |
| `alpha_600_nasdaq_1d_fluid_reynolds_breakout_8_28_20_0_35_ls` | NASDAQ | 1d | long_short | -8.0% | -11.9% | 17.1% | -0.76 | -0.19 | -1.58 | -6.7% | 9 | 33.3% | 0.49 | +12.8% |
| `alpha_601_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +12.0% | +18.7% | 4.2% | 1.56 | 1.34 | 2.00 | +6.1% | 8 | 100.0% | 999.00 | +12.8% |
| `alpha_602_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | NASDAQ | 1d | long_only | +4.9% | +7.5% | 5.9% | 0.77 | 0.31 | 1.47 | +3.8% | 3 | 66.7% | 3.31 | +12.8% |
| `alpha_603_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_lo` | NASDAQ | 1d | long_only | -1.3% | -2.0% | 12.4% | -0.11 | 0.39 | -1.78 | -3.2% | 3 | 33.3% | 0.77 | +12.8% |
| `alpha_604_nasdaq_1d_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 1d | long_only | +3.3% | +5.0% | 11.6% | 0.37 | 1.49 | -1.03 | -5.2% | 5 | 60.0% | 1.38 | +12.8% |
| `alpha_605_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_lo` | NASDAQ | 1d | long_only | +3.7% | +5.7% | 10.8% | 0.44 | 0.94 | 0.15 | +0.1% | 4 | 75.0% | 1.90 | +12.8% |
| `alpha_606_nasdaq_1d_fluid_reynolds_breakout_10_36_20_0_45_ls` | NASDAQ | 1d | long_short | -13.8% | -20.2% | 18.6% | -1.93 | -1.26 | -3.26 | -8.1% | 9 | 33.3% | 0.06 | +12.8% |
| `alpha_607_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_ls` | NASDAQ | 1d | long_short | +9.4% | +14.6% | 4.2% | 1.23 | 0.93 | 1.73 | +5.3% | 10 | 80.0% | 4.99 | +12.8% |
| `alpha_608_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti` | NASDAQ | 1d | long_short | +2.7% | +4.0% | 6.2% | 0.43 | 0.31 | 0.64 | +1.6% | 4 | 50.0% | 1.66 | +12.8% |
| `alpha_609_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 1d | long_short | +1.4% | +2.1% | 17.2% | 0.20 | -0.16 | 0.69 | +3.1% | 5 | 40.0% | 1.20 | +12.8% |
| `alpha_610_nasdaq_1d_liquidity_sweep_reversal_24_0_28_10_ls` | NASDAQ | 1d | long_short | -0.8% | -1.2% | 11.8% | 0.04 | 0.68 | -1.05 | -5.4% | 9 | 44.4% | 1.00 | +12.8% |
| `alpha_611_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_ls` | NASDAQ | 1d | long_short | +3.7% | +5.7% | 10.8% | 0.44 | 0.94 | 0.15 | +0.1% | 4 | 75.0% | 1.90 | +12.8% |
| `alpha_612_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 1d | long_only | +3.6% | +5.5% | 4.2% | 0.70 | 1.03 | 0.72 | +1.8% | 4 | 50.0% | 2.05 | +12.8% |
| `alpha_613_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +4.5% | +7.0% | 4.3% | 0.91 | 0.48 | 1.71 | +3.0% | 3 | 66.7% | 35.61 | +12.8% |
| `alpha_614_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo` | NASDAQ | 1d | long_only | -2.2% | -3.3% | 13.2% | -0.23 | 0.07 | -1.27 | -2.2% | 3 | 33.3% | 0.66 | +12.8% |
| `alpha_615_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 1d | long_only | -3.2% | -4.8% | 14.9% | -0.16 | 1.50 | -2.18 | -11.8% | 5 | 60.0% | 0.92 | +12.8% |
| `alpha_616_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_lo` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_617_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_ls` | NASDAQ | 1d | long_short | +4.4% | +6.8% | 4.2% | 0.84 | 1.42 | 0.72 | +1.8% | 6 | 66.7% | 2.27 | +12.8% |
| `alpha_618_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | +4.5% | +6.9% | 4.3% | 0.89 | 0.48 | 1.61 | +3.0% | 4 | 50.0% | 26.92 | +12.8% |
| `alpha_619_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 1d | long_short | -1.5% | -2.2% | 19.5% | -0.02 | -0.74 | 0.87 | +4.1% | 5 | 40.0% | 0.92 | +12.8% |
| `alpha_620_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_ls` | NASDAQ | 1d | long_short | -7.6% | -11.2% | 15.1% | -0.41 | 0.45 | -1.79 | -10.4% | 8 | 62.5% | 0.74 | +12.8% |
| `alpha_621_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_ls` | NASDAQ | 1d | long_short | +6.9% | +10.6% | 1.1% | 1.23 | 0.00 | 2.25 | +6.9% | 1 | 100.0% | 999.00 | +12.8% |
| `alpha_622_nasdaq_4h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 4h | long_only | -1.7% | -2.6% | 8.0% | -0.16 | 0.28 | -0.88 | -2.8% | 32 | 59.4% | 0.89 | +12.6% |
| `alpha_623_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_lo` | NASDAQ | 1d | long_only | +2.7% | +4.1% | 4.2% | 0.41 | -0.22 | 1.18 | +3.7% | 8 | 50.0% | 1.69 | +12.8% |
| `alpha_624_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | NASDAQ | 1d | long_only | +1.9% | +2.8% | 6.0% | 0.40 | -1.41 | 2.91 | +6.1% | 2 | 50.0% | 1.52 | +12.8% |
| `alpha_625_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo` | NASDAQ | 1d | long_only | -0.9% | -1.4% | 10.7% | -0.08 | 0.55 | -1.94 | -3.4% | 3 | 33.3% | 0.87 | +12.8% |
| `alpha_626_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_lo` | NASDAQ | 1d | long_only | +7.6% | +11.7% | 10.4% | 0.82 | 1.75 | -0.19 | -1.3% | 7 | 57.1% | 2.68 | +12.8% |
| `alpha_627_nasdaq_1d_comp_hurst_vari_donchian_b_filter_lo` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_628_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 4h | long_only | -0.1% | -0.1% | 11.1% | 0.05 | 0.50 | -0.52 | -2.0% | 22 | 63.6% | 1.00 | +12.6% |
| `alpha_629_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_ls` | NASDAQ | 1d | long_short | -2.6% | -3.9% | 9.1% | -0.24 | -0.69 | 0.32 | +0.8% | 13 | 38.5% | 0.77 | +12.8% |
| `alpha_630_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti` | NASDAQ | 1d | long_short | -0.3% | -0.5% | 8.0% | -0.02 | -1.41 | 1.75 | +3.8% | 3 | 33.3% | 0.99 | +12.8% |
| `alpha_631_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 1d | long_short | -1.2% | -1.8% | 18.2% | -0.01 | -0.56 | 0.64 | +2.8% | 5 | 40.0% | 0.95 | +12.8% |
| `alpha_632_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_ls` | NASDAQ | 1d | long_short | +4.2% | +6.5% | 10.4% | 0.45 | 0.93 | -0.34 | -1.9% | 12 | 50.0% | 1.38 | +12.8% |
| `alpha_633_nasdaq_1d_comp_hurst_vari_donchian_b_filter_ls` | NASDAQ | 1d | long_short | +5.6% | +8.6% | 1.3% | 1.00 | 0.00 | 1.82 | +5.6% | 2 | 50.0% | 5.70 | +12.8% |
| `alpha_634_nasdaq_4h_thermo_entropy_regime_30_1_25_0_15_lo` | NASDAQ | 4h | long_only | -5.9% | -8.7% | 8.3% | -1.72 | -1.63 | -1.92 | -2.3% | 31 | 38.7% | 0.47 | +12.6% |
| `alpha_635_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_lo` | NASDAQ | 1d | long_only | +2.3% | +3.5% | 4.3% | 0.41 | 0.02 | 1.00 | +2.4% | 6 | 66.7% | 2.34 | +12.8% |
| `alpha_636_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_637_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo` | NASDAQ | 1d | long_only | -1.7% | -2.5% | 11.2% | -0.20 | 0.44 | -2.35 | -3.6% | 3 | 33.3% | 0.77 | +12.8% |
| `alpha_638_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_lo` | NASDAQ | 1d | long_only | +2.5% | +3.8% | 12.3% | 0.30 | 1.49 | -1.20 | -5.9% | 6 | 50.0% | 1.27 | +12.8% |
| `alpha_639_nasdaq_1d_comp_hurst_vari_ibs_revers_dip_in_lo` | NASDAQ | 1d | long_only | +6.4% | +9.8% | 6.1% | 0.87 | 2.62 | -0.87 | -3.2% | 13 | 61.5% | 1.72 | +12.8% |
| `alpha_640_nasdaq_4h_thermo_entropy_regime_45_1_2_0_25_lo` | NASDAQ | 4h | long_only | -2.1% | -3.2% | 2.4% | -1.71 | -1.43 | -2.25 | -1.2% | 3 | 33.3% | 0.11 | +12.6% |
| `alpha_641_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_ls` | NASDAQ | 1d | long_short | +1.9% | +3.0% | 5.0% | 0.34 | 0.14 | 0.67 | +1.6% | 9 | 55.6% | 1.69 | +12.8% |
| `alpha_642_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_643_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 1d | long_short | -4.5% | -6.7% | 20.7% | -0.29 | -1.04 | 0.57 | +2.3% | 5 | 40.0% | 0.74 | +12.8% |
| `alpha_644_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_ls` | NASDAQ | 1d | long_short | -1.7% | -2.5% | 12.5% | -0.03 | 0.67 | -1.21 | -6.2% | 11 | 45.5% | 0.95 | +12.8% |
| `alpha_645_nasdaq_1d_comp_hurst_vari_ibs_revers_dip_in_ls` | NASDAQ | 1d | long_short | +9.3% | +14.5% | 6.1% | 1.10 | 2.29 | -0.18 | -1.0% | 21 | 66.7% | 1.81 | +12.8% |
| `alpha_646_nasdaq_4h_fluid_reynolds_breakout_8_28_20_0_35_lo` | NASDAQ | 4h | long_only | +0.5% | +0.8% | 5.5% | 0.13 | 0.61 | -1.06 | -1.9% | 40 | 25.0% | 1.06 | +12.6% |
| `alpha_647_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_lo` | NASDAQ | 1d | long_only | -0.9% | -1.4% | 4.2% | -0.20 | -0.29 | -0.23 | -0.6% | 3 | 33.3% | 0.67 | +12.8% |
| `alpha_648_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_649_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo` | NASDAQ | 1d | long_only | -2.1% | -3.1% | 8.9% | -0.29 | 0.43 | -2.48 | -3.8% | 2 | 50.0% | 0.47 | +12.8% |
| `alpha_650_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_lo` | NASDAQ | 1d | long_only | -3.2% | -4.8% | 14.9% | -0.16 | 1.50 | -2.18 | -11.8% | 5 | 60.0% | 0.92 | +12.8% |
| `alpha_651_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_lo` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_652_nasdaq_4h_fluid_reynolds_breakout_10_36_20_0_45_lo` | NASDAQ | 4h | long_only | +1.2% | +1.8% | 5.9% | 0.27 | 1.13 | -1.77 | -2.9% | 35 | 28.6% | 1.14 | +12.6% |
| `alpha_653_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_ls` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 4.2% | 0.03 | 0.50 | -0.23 | -0.6% | 5 | 60.0% | 1.02 | +12.8% |
| `alpha_654_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio` | NASDAQ | 1d | long_short | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +12.8% |
| `alpha_655_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls` | NASDAQ | 1d | long_short | +3.9% | +5.9% | 11.2% | 0.43 | 0.43 | 0.51 | +2.0% | 3 | 66.7% | 2.06 | +12.8% |
| `alpha_656_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_ls` | NASDAQ | 1d | long_short | -8.1% | -12.1% | 15.1% | -0.47 | 0.38 | -1.79 | -10.4% | 9 | 66.7% | 0.76 | +12.8% |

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

- `alpha_578_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_584_nasdaq_1d_vwap_volume_dislocation_20_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30`
- `alpha_624_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_595_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_621_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_589_nasdaq_1d_hurst_variance_regime_3_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_601_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_633_nasdaq_1d_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `TRADES_LT_30`
- `alpha_630_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_607_nasdaq_1d_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_613_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_618_nasdaq_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_518_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_602_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_506_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_554_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_583_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_566_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_623_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_635_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_530_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_619_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_577_nasdaq_1d_hurst_variance_regime_3_48_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_524_ethusdt_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_572_ethusdt_1d_kalman_efficiency_trend_18_5_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_492_xauusd_1d_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30`
- `alpha_612_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_617_nasdaq_1d_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `TRADES_LT_30`
- `alpha_597_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_585_nasdaq_1d_kalman_efficiency_trend_12_5_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_609_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_641_nasdaq_1d_hurst_variance_regime_3_96_0_16_1_8_ls`: เหตุผล `TRADES_LT_30`
- `alpha_512_ethusdt_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_560_ethusdt_1d_kalman_efficiency_trend_18_5_0_25_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_490_xauusd_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_631_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_608_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_643_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_536_ethusdt_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_542_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_655_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_ls`: เหตุผล `TRADES_LT_30`
- `alpha_548_ethusdt_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30`
- `alpha_500_ethusdt_1d_kalman_efficiency_trend_12_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_550_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_599_nasdaq_1d_comp_hurst_vari_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_629_nasdaq_1d_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_593_nasdaq_1d_comp_hurst_vari_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_477_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30`
- `alpha_516_ethusdt_1d_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_581_nasdaq_1d_comp_kalman_eff_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30`
- `alpha_605_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_611_nasdaq_1d_comp_hurst_vari_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30`
- `alpha_546_ethusdt_1d_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30`
- `alpha_534_ethusdt_1d_hurst_variance_regime_3_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_582_nasdaq_1d_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE`
- `alpha_522_ethusdt_1d_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_520_ethusdt_1d_comp_hurst_vari_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE`
- `alpha_616_nasdaq_1d_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_627_nasdaq_1d_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_636_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_642_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_648_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_651_nasdaq_1d_comp_hurst_vari_impulse_ef_agree_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_654_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_absorptio`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_483_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_592_nasdaq_1d_liquidity_sweep_reversal_24_0_28_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_575_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_498_ethusdt_1d_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_473_xauusd_1d_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_535_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_510_ethusdt_1d_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_568_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_645_nasdaq_1d_comp_hurst_vari_ibs_revers_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_598_nasdaq_1d_liquidity_sweep_reversal_24_0_28_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_626_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_471_xauusd_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_504_ethusdt_1d_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_647_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_653_nasdaq_1d_hurst_variance_regime_3_96_0_2_2_0_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_486_xauusd_1d_comp_hurst_vari_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_556_ethusdt_1d_comp_asymmetric_liquidity_dip_in_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_540_ethusdt_1d_hurst_variance_regime_3_96_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_533_ethusdt_4h_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_528_ethusdt_1d_hurst_variance_regime_3_96_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_632_nasdaq_1d_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_529_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_569_ethusdt_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_502_ethusdt_1d_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_488_xauusd_1d_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_489_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_574_ethusdt_1d_comp_asymmetric_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_544_ethusdt_1d_comp_hurst_vari_impulse_ef_agree_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_491_xauusd_1d_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_563_ethusdt_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_508_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_503_ethusdt_4h_kinematic_jerk_momentum_8_5_14_0_12_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_562_ethusdt_1d_comp_asymmetric_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_547_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_628_nasdaq_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_474_xauusd_1d_comp_hurst_vari_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_485_xauusd_1d_liquidity_sweep_reversal_24_0_28_10_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_523_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_541_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_527_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_538_ethusdt_1d_comp_hurst_vari_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_515_ethusdt_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_521_ethusdt_4h_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_499_ethusdt_1d_vwap_volume_dislocation_32_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_495_xauusd_1d_vwap_volume_dislocation_32_2_0_1_45_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_517_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_511_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_567_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_573_ethusdt_1d_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_514_ethusdt_1d_comp_hurst_vari_vwap_volum_filter_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_549_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_480_xauusd_1d_comp_hurst_vari_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_639_nasdaq_1d_comp_hurst_vari_ibs_revers_dip_in_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_622_nasdaq_4h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_543_ethusdt_1d_liquidity_sweep_reversal_24_0_38_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_551_ethusdt_4h_kinematic_jerk_momentum_8_5_14_0_12_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_519_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_507_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_537_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_505_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_604_nasdaq_1d_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_482_xauusd_1d_hurst_variance_regime_3_72_0_16_1_8_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_610_nasdaq_1d_liquidity_sweep_reversal_24_0_28_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_646_nasdaq_4h_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_596_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_513_ethusdt_1d_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_590_nasdaq_1d_vwap_volume_dislocation_32_1_6_1_25_absorpti`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_531_ethusdt_1d_liquidity_sweep_reversal_24_0_38_10_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_526_ethusdt_1d_comp_hurst_vari_donchian_b_filter_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_571_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_555_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_525_ethusdt_1d_liquidity_sweep_reversal_24_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_501_ethusdt_1d_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_638_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_644_nasdaq_1d_liquidity_sweep_reversal_24_0_38_10_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_532_ethusdt_1d_comp_hurst_vari_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_561_ethusdt_1d_liquidity_sweep_reversal_40_0_28_6_lo`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_614_nasdaq_1d_kalman_efficiency_trend_12_8_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_570_ethusdt_1d_hurst_variance_regime_4_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_559_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_576_ethusdt_1d_hurst_variance_regime_4_36_0_2_2_0_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_558_ethusdt_1d_hurst_variance_regime_4_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_587_nasdaq_1d_comp_kalman_eff_impulse_ef_agree_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_494_xauusd_1d_hurst_variance_regime_3_72_0_2_2_0_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_565_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_553_ethusdt_1d_vwap_volume_dislocation_48_1_6_1_25_absorpt`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_600_nasdaq_1d_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_564_ethusdt_1d_hurst_variance_regime_4_36_0_16_1_8_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_652_nasdaq_4h_fluid_reynolds_breakout_10_36_20_0_45_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_579_nasdaq_1d_kalman_efficiency_trend_12_5_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_603_nasdaq_1d_kalman_efficiency_trend_12_8_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_591_nasdaq_1d_kalman_efficiency_trend_12_8_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_552_ethusdt_1d_hurst_variance_regime_4_36_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_586_nasdaq_1d_liquidity_sweep_reversal_16_0_38_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_620_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_656_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_634_nasdaq_4h_thermo_entropy_regime_30_1_25_0_15_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_625_nasdaq_1d_kalman_efficiency_trend_18_3_0_25_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_580_nasdaq_1d_liquidity_sweep_reversal_16_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_615_nasdaq_1d_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_650_nasdaq_1d_liquidity_sweep_reversal_24_0_38_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_640_nasdaq_4h_thermo_entropy_regime_45_1_2_0_25_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_637_nasdaq_1d_kalman_efficiency_trend_18_3_0_4_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_649_nasdaq_1d_kalman_efficiency_trend_18_3_0_55_3_30_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_594_nasdaq_1d_thermo_entropy_regime_45_1_2_0_25_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_606_nasdaq_1d_fluid_reynolds_breakout_10_36_20_0_45_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_588_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
