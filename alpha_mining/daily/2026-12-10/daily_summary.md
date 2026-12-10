# Alpha_mining — Alpha Mining Daily Summary (2026-12-10)

- **Generated (UTC):** `2026-12-10T01:42:59Z`
- **Models Tested Today:** `194` (`ETHUSDT`: 80, `NASDAQ`: 80, `XAUUSD`: 34) | **Rounds:** `[1]` | **Cumulative Trials (`N_trials`):** `2012`
- **Top-9 Rule:** `OOS Sharpe DESC -> Max DD ASC` | **Hard Gates:** `no liquidation`, `trades >= 30`, `OOS profit > 0`, `Max DD <= 50%`
- **Multiple-testing:** expected max daily Sharpe under H0 for `N=2012` trials = `1.033533`; `DSR≈` is the probability a model beats that haircut.
- **Asset feeds:** XAUUSD uses `PAXGUSDT` spot proxy (2 bps/side); ETHUSDT uses Binance USD-M perp (5 bps/side); NASDAQ uses Binance USD-M `QQQUSDT` perp proxy (5 bps/side).

## 1. โมเดลที่ Mine วันนี้ (2026-12-10 — 194 โมเดล)

| Model ID | Sym | TF | Dir | Return | CAGR | Max DD | Sharpe | IS Sh | OOS Sh | OOS Ret | Trades | Win% | PF | B&H |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alpha_1579_xauusd_1d_gp_mul_add_wick_1_zs24_ret_0_35_so` | XAUUSD | 1d | short_only | -5.7% | -1.0% | 14.8% | -0.19 | 0.28 | -0.82 | -9.4% | 74 | 50.0% | 0.86 | +102.2% |
| `alpha_1580_xauusd_4h_comp_asymmetric_vwap_volum_filter_so` | XAUUSD | 4h | short_only | -13.2% | -2.8% | 24.6% | -0.36 | -0.24 | -0.54 | -9.1% | 160 | 41.9% | 0.83 | +109.3% |
| `alpha_1581_xauusd_1d_kalman_efficiency_trend_12_3_0_25_3_30_so` | XAUUSD | 1d | short_only | +6.7% | +1.1% | 11.5% | 0.17 | 0.17 | 0.19 | +2.9% | 22 | 50.0% | 1.41 | +102.2% |
| `alpha_1582_xauusd_4h_fluid_reynolds_breakout_8_28_20_0_35_so` | XAUUSD | 4h | short_only | -13.1% | -2.8% | 18.9% | -0.41 | -0.61 | -0.24 | -3.9% | 161 | 29.8% | 0.76 | +109.3% |
| `alpha_1583_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +21.2% | +3.3% | 11.7% | 0.43 | 0.53 | 0.40 | +7.7% | 32 | 65.6% | 1.98 | +102.2% |
| `alpha_1584_xauusd_1h_kinematic_jerk_momentum_8_5_14_0_12_so` | XAUUSD | 1h | short_only | -86.3% | -39.2% | 86.4% | -5.34 | -8.36 | -2.08 | -28.2% | 2,968 | 24.2% | 0.52 | +108.4% |
| `alpha_1585_xauusd_1d_asymmetric_semivariance_24_0_42_momentum_ls` | XAUUSD | 1d | long_short | +52.8% | +7.3% | 19.7% | 0.53 | 0.46 | 0.67 | +25.1% | 56 | 48.2% | 1.79 | +102.2% |
| `alpha_1586_xauusd_30m_thermo_entropy_regime_30_1_25_0_15_so` | XAUUSD | 30m | short_only | -64.4% | -29.1% | 64.6% | -4.26 | -5.89 | -1.08 | -8.5% | 1,625 | 28.9% | 0.52 | +85.5% |
| `alpha_1587_xauusd_4h_gp_mul_add_tanh_ret_8_wick_0_5_lo` | XAUUSD | 4h | long_only | -0.5% | -0.1% | 4.7% | -0.05 | -0.28 | 0.35 | +1.1% | 29 | 44.8% | 0.95 | +109.3% |
| `alpha_1588_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | XAUUSD | 1h | short_only | -23.5% | -6.5% | 46.8% | -0.46 | 0.01 | -1.26 | -22.6% | 638 | 66.0% | 0.86 | +108.4% |
| `alpha_1589_xauusd_15m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 15m | long_only | -48.7% | -23.7% | 50.6% | -2.95 | -2.55 | -3.81 | -24.1% | 1,487 | 21.9% | 0.64 | +61.0% |
| `alpha_1590_xauusd_4h_kalman_efficiency_trend_12_5_0_55_3_30_ls` | XAUUSD | 4h | long_short | +24.0% | +4.4% | 20.2% | 0.36 | 0.16 | 0.67 | +19.1% | 205 | 36.6% | 1.21 | +109.3% |
| `alpha_1591_xauusd_1d_hurst_variance_regime_3_36_0_12_1_6_so` | XAUUSD | 1d | short_only | -57.4% | -13.3% | 58.0% | -1.64 | -1.27 | -2.32 | -35.4% | 148 | 32.4% | 0.37 | +102.2% |
| `alpha_1592_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_so` | XAUUSD | 4h | short_only | -35.7% | -8.5% | 43.5% | -0.91 | -0.88 | -0.99 | -15.8% | 309 | 45.3% | 0.68 | +109.3% |
| `alpha_1593_xauusd_30m_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 30m | long_only | -76.6% | -38.3% | 77.1% | -5.31 | -8.12 | -1.68 | -17.0% | 2,945 | 23.7% | 0.56 | +85.5% |
| `alpha_1594_xauusd_1d_comp_asymmetric_impulse_ef_agree_ls` | XAUUSD | 1d | long_short | +22.8% | +3.5% | 15.8% | 0.33 | 0.08 | 0.67 | +21.0% | 67 | 44.8% | 1.39 | +102.2% |
| `alpha_1595_xauusd_5m_gp_mul_gt05_vsurge_36_tanh_0_5_lo` | XAUUSD | 5m | long_only | -28.0% | -20.0% | 28.1% | -8.08 | -9.24 | -6.66 | -9.8% | 790 | 14.1% | 0.24 | +9.3% |
| `alpha_1596_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 15m | long_short | -91.8% | -63.8% | 91.8% | -7.82 | -9.45 | -3.50 | -23.5% | 4,458 | 25.5% | 0.46 | +61.0% |
| `alpha_1597_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo` | XAUUSD | 30m | long_only | -22.4% | -8.1% | 32.1% | -0.73 | -0.95 | -0.22 | -2.7% | 824 | 25.6% | 0.83 | +85.5% |
| `alpha_1598_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | XAUUSD | 5m | long_short | -95.5% | -87.8% | 95.6% | -12.82 | -12.32 | -14.10 | -62.6% | 8,224 | 45.2% | 0.50 | +9.3% |
| `alpha_1599_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_lo` | XAUUSD | 15m | long_only | -93.4% | -66.9% | 93.4% | -10.79 | -13.13 | -7.23 | -48.7% | 5,453 | 20.1% | 0.45 | +61.0% |
| `alpha_1600_xauusd_1h_gp_mul_mul_gt05_vsurge_20_w_0_3_ls` | XAUUSD | 1h | long_short | -1.8% | -0.5% | 3.4% | -0.44 | -1.04 | 0.98 | +1.2% | 35 | 40.0% | 0.61 | +108.4% |
| `alpha_1601_xauusd_1d_liquidity_sweep_reversal_40_0_38_6_lo` | XAUUSD | 1d | long_only | +2.1% | +0.3% | 10.0% | 0.09 | 0.08 | 0.12 | +1.1% | 23 | 43.5% | 1.16 | +102.2% |
| `alpha_1602_xauusd_1h_thermo_entropy_regime_30_1_25_0_15_ls` | XAUUSD | 1h | long_short | -84.2% | -37.0% | 84.2% | -3.10 | -3.57 | -1.82 | -24.5% | 2,662 | 30.4% | 0.58 | +108.4% |
| `alpha_1603_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 30m | long_only | -17.0% | -6.0% | 30.1% | -0.51 | 0.31 | -1.55 | -20.7% | 867 | 66.4% | 0.89 | +85.5% |
| `alpha_1604_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_ls` | XAUUSD | 5m | long_short | -93.9% | -84.9% | 93.9% | -12.35 | -11.79 | -13.82 | -58.6% | 6,435 | 16.7% | 0.50 | +9.3% |
| `alpha_1605_xauusd_4h_kinematic_jerk_momentum_8_5_14_0_12_so` | XAUUSD | 4h | short_only | -22.4% | -4.9% | 37.9% | -0.54 | -1.36 | 0.31 | +4.8% | 786 | 32.8% | 0.86 | +109.3% |
| `alpha_1606_xauusd_1d_vwap_volume_dislocation_20_2_0_1_45_thrust` | XAUUSD | 1d | long_only | +31.5% | +4.7% | 14.8% | 0.53 | 0.83 | 0.25 | +4.6% | 30 | 50.0% | 2.03 | +102.2% |
| `alpha_1607_xauusd_4h_kalman_efficiency_trend_12_8_0_25_3_30_ls` | XAUUSD | 4h | long_short | +25.5% | +4.7% | 23.5% | 0.35 | -0.06 | 0.93 | +33.8% | 271 | 37.6% | 1.16 | +109.3% |
| `alpha_1608_xauusd_15m_damped_oscillator_reversion_24_14_1_0_1_5` | XAUUSD | 15m | long_only | -18.8% | -8.1% | 30.7% | -0.66 | 0.17 | -2.38 | -20.6% | 1,858 | 61.1% | 0.91 | +61.0% |
| `alpha_1609_xauusd_1d_asymmetric_semivariance_36_0_22_momentum_ls` | XAUUSD | 1d | long_short | +99.3% | +12.2% | 21.9% | 0.76 | 0.59 | 1.05 | +49.9% | 53 | 45.3% | 2.41 | +102.2% |
| `alpha_1610_xauusd_5m_thermo_entropy_regime_30_1_25_0_15_so` | XAUUSD | 5m | short_only | -58.8% | -45.1% | 58.8% | -8.06 | -7.18 | -11.09 | -25.3% | 1,946 | 17.9% | 0.38 | +9.3% |
| `alpha_1611_xauusd_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo` | XAUUSD | 30m | long_only | +0.0% | +0.0% | 0.9% | 0.01 | 0.69 | -0.05 | -0.0% | 5 | 80.0% | 1.03 | +85.5% |
| `alpha_1612_xauusd_1h_fluid_reynolds_breakout_8_28_20_0_35_so` | XAUUSD | 1h | short_only | -17.4% | -4.7% | 25.0% | -0.65 | -1.89 | 0.19 | +1.9% | 425 | 23.3% | 0.80 | +108.4% |
| `alpha_1613_ethusdt_1d_gp_sub_ret_8_mul_gt05_volr_0_35_so` | ETHUSDT | 1d | short_only | -14.7% | -2.6% | 54.1% | 0.10 | -0.11 | 0.54 | +27.4% | 55 | 45.5% | 1.00 | +162.3% |
| `alpha_1614_ethusdt_4h_comp_asymmetric_impulse_ef_agree_so` | ETHUSDT | 4h | short_only | +81.8% | +12.7% | 34.7% | 0.54 | 0.50 | 0.64 | +25.4% | 155 | 48.4% | 1.34 | -64.4% |
| `alpha_1615_ethusdt_1d_fluid_reynolds_breakout_8_28_20_0_35_so` | ETHUSDT | 1d | short_only | +59.0% | +8.1% | 43.7% | 0.44 | 0.36 | 0.57 | +25.7% | 35 | 37.1% | 1.91 | +162.3% |
| `alpha_1616_ethusdt_4h_kalman_efficiency_trend_12_3_0_25_3_30_so` | ETHUSDT | 4h | short_only | +127.8% | +17.9% | 43.9% | 0.62 | 0.69 | 0.48 | +18.2% | 137 | 40.9% | 1.44 | -64.4% |
| `alpha_1617_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | ETHUSDT | 1d | short_only | -37.8% | -7.6% | 57.9% | -0.08 | -0.24 | 0.29 | +7.4% | 55 | 36.4% | 0.88 | +162.3% |
| `alpha_1618_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_so` | ETHUSDT | 1h | short_only | -68.5% | -25.1% | 73.5% | -1.04 | -1.06 | -1.02 | -31.9% | 1,055 | 32.1% | 0.80 | +12.7% |
| `alpha_1619_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_so` | ETHUSDT | 30m | short_only | -98.9% | -77.6% | 99.1% | -4.42 | -4.70 | -3.71 | -62.4% | 4,671 | 25.2% | 0.70 | -37.9% |
| `alpha_1620_ethusdt_4h_gp_sub_fundz_21_mul_gt05_vo_0_5_lo` | ETHUSDT | 4h | long_only | -70.1% | -21.5% | 79.4% | -0.60 | -0.73 | -0.34 | -23.5% | 506 | 40.7% | 0.83 | -64.4% |
| `alpha_1621_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 15m | short_only | -88.7% | -58.8% | 89.4% | -2.36 | -2.42 | -2.21 | -42.6% | 1,573 | 63.2% | 0.69 | -59.2% |
| `alpha_1622_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian` | ETHUSDT | 1d | long_short | -96.7% | -43.3% | 97.1% | -0.18 | 0.04 | -0.75 | -83.6% | 56 | 48.2% | 0.54 | +162.3% |
| `alpha_1623_ethusdt_1h_comp_kalman_eff_vwap_volum_filter_ls` | ETHUSDT | 1h | long_short | -60.2% | -20.6% | 66.3% | -0.43 | 0.17 | -1.79 | -59.6% | 1,133 | 37.5% | 0.92 | +12.7% |
| `alpha_1624_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo` | ETHUSDT | 4h | long_only | -68.0% | -20.4% | 73.1% | -0.43 | -0.34 | -0.64 | -37.2% | 133 | 57.9% | 0.77 | -64.4% |
| `alpha_1625_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_so` | ETHUSDT | 1d | short_only | -57.3% | -13.3% | 78.9% | -0.28 | -0.00 | -0.84 | -47.7% | 120 | 42.5% | 0.81 | +162.3% |
| `alpha_1626_ethusdt_30m_gp_diff4_max2_mul_eff_8_vsu_0_5_lo` | ETHUSDT | 30m | long_only | -98.4% | -74.8% | 98.5% | -3.71 | -3.80 | -3.49 | -69.3% | 4,092 | 36.5% | 0.71 | -37.9% |
| `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls` | ETHUSDT | 1d | long_short | +38.2% | +5.5% | 80.3% | 0.39 | -0.03 | 1.64 | +241.8% | 28 | 39.3% | 1.53 | +162.3% |
| `alpha_1628_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_so` | ETHUSDT | 5m | short_only | -91.5% | -81.2% | 92.3% | -5.83 | -5.42 | -7.64 | -50.6% | 2,538 | 19.2% | 0.60 | -43.2% |
| `alpha_1629_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_absorp` | ETHUSDT | 4h | long_only | -53.0% | -14.0% | 60.1% | -0.83 | -0.88 | -0.69 | -14.1% | 89 | 42.7% | 0.57 | -64.4% |
| `alpha_1630_ethusdt_15m_gp_sub_wick_4_mul_gt05_volr_0_3_ls` | ETHUSDT | 15m | long_short | -41.3% | -19.4% | 42.7% | -1.66 | -1.54 | -3.44 | -11.7% | 216 | 34.3% | 0.49 | -59.2% |
| `alpha_1631_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_so` | ETHUSDT | 1h | short_only | -95.5% | -54.1% | 96.4% | -2.40 | -2.75 | -1.74 | -54.5% | 2,963 | 25.8% | 0.74 | +12.7% |
| `alpha_1632_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_so` | ETHUSDT | 30m | short_only | -68.9% | -32.2% | 70.9% | -1.31 | -0.88 | -2.47 | -43.1% | 1,353 | 32.8% | 0.81 | -37.9% |
| `alpha_1633_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo` | ETHUSDT | 4h | long_only | -84.1% | -30.8% | 86.2% | -0.83 | -0.64 | -1.25 | -56.4% | 681 | 40.2% | 0.79 | -64.4% |
| `alpha_1634_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 5m | short_only | -96.1% | -89.0% | 96.3% | -6.82 | -6.77 | -6.95 | -62.3% | 3,207 | 54.3% | 0.55 | -43.2% |
| `alpha_1635_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls` | ETHUSDT | 1d | long_short | -59.5% | -14.0% | 80.6% | -0.05 | -0.35 | 0.87 | +62.8% | 206 | 55.3% | 0.97 | +162.3% |
| `alpha_1636_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_so` | ETHUSDT | 15m | short_only | -63.6% | -33.7% | 70.7% | -1.35 | -0.98 | -2.65 | -34.8% | 1,303 | 24.2% | 0.82 | -59.2% |
| `alpha_1637_ethusdt_5m_gp_min2_diff4_add_eff_8_ret_0_5_lo` | ETHUSDT | 5m | long_only | -58.4% | -44.8% | 58.7% | -5.53 | -6.43 | -3.79 | -18.2% | 824 | 23.5% | 0.48 | -43.2% |
| `alpha_1638_ethusdt_4h_kalman_efficiency_trend_18_5_0_55_3_30_ls` | ETHUSDT | 4h | long_short | +285.9% | +31.1% | 47.7% | 0.80 | 0.88 | 0.59 | +28.1% | 155 | 36.8% | 1.52 | -64.4% |
| `alpha_1639_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_so` | ETHUSDT | 15m | short_only | -83.7% | -52.1% | 87.5% | -2.90 | -2.24 | -4.47 | -55.8% | 1,868 | 32.5% | 0.72 | -59.2% |
| `alpha_1640_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l` | ETHUSDT | 1d | long_only | +121.6% | +14.2% | 57.3% | 0.52 | 0.51 | 0.55 | +29.1% | 28 | 50.0% | 1.79 | +162.3% |
| `alpha_1641_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_so` | ETHUSDT | 1h | short_only | -27.5% | -7.7% | 45.8% | -0.26 | -0.11 | -0.58 | -17.8% | 531 | 29.0% | 0.93 | +12.7% |
| `alpha_1642_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 30m | short_only | -85.5% | -47.4% | 86.6% | -1.57 | -1.48 | -1.81 | -44.7% | 948 | 65.3% | 0.72 | -37.9% |
| `alpha_1643_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo` | ETHUSDT | 4h | long_only | -72.5% | -22.8% | 79.5% | -0.45 | -0.30 | -0.81 | -44.4% | 120 | 58.3% | 0.76 | -64.4% |
| `alpha_1644_ethusdt_1h_gp_add_sub_mul_wick_1_wick_0_3_ls` | ETHUSDT | 1h | long_short | -99.7% | -76.3% | 99.7% | -2.98 | -3.30 | -2.31 | -76.9% | 4,800 | 46.8% | 0.75 | +12.7% |
| `alpha_1645_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_so` | ETHUSDT | 5m | short_only | -100.0% | -100.0% | 100.0% | -35.40 | -33.48 | -41.05 | -99.4% | 15,362 | 17.3% | 0.35 | -43.2% |
| `alpha_1646_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust` | ETHUSDT | 1d | long_only | +86.2% | +10.9% | 30.6% | 0.58 | 0.48 | 0.92 | +30.3% | 18 | 72.2% | 2.50 | +162.3% |
| `alpha_1647_ethusdt_1h_comp_kalman_eff_vwap_volum_dip_in_ls` | ETHUSDT | 1h | long_short | +9.6% | +2.3% | 25.8% | 0.23 | 0.53 | -0.33 | -7.4% | 100 | 44.0% | 1.13 | +12.7% |
| `alpha_1648_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_so` | ETHUSDT | 15m | short_only | -100.0% | -96.4% | 100.0% | -10.19 | -9.54 | -12.34 | -91.5% | 7,966 | 22.8% | 0.58 | -59.2% |
| `alpha_1649_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_so` | ETHUSDT | 30m | short_only | -60.3% | -26.4% | 62.1% | -1.02 | -1.00 | -1.08 | -23.2% | 811 | 25.6% | 0.81 | -37.9% |
| `alpha_1650_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls` | ETHUSDT | 1d | long_short | -20.1% | -3.7% | 84.3% | 0.22 | -0.19 | 1.45 | +178.6% | 26 | 38.5% | 1.26 | +162.3% |
| `alpha_1651_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_so` | ETHUSDT | 5m | short_only | -91.2% | -80.8% | 91.6% | -7.22 | -8.41 | -5.07 | -44.5% | 2,320 | 25.8% | 0.53 | -43.2% |
| `alpha_1652_ethusdt_4h_comp_asymmetric_vwap_volum_filter_lo` | ETHUSDT | 4h | long_only | +157.5% | +20.9% | 23.0% | 0.89 | 1.07 | 0.48 | +13.7% | 159 | 47.2% | 1.58 | -64.4% |
| `alpha_1653_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo` | ETHUSDT | 1d | long_only | -75.5% | -20.9% | 79.8% | -0.56 | -0.38 | -0.90 | -51.7% | 62 | 33.9% | 0.51 | +162.3% |
| `alpha_1654_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5` | ETHUSDT | 1h | short_only | -77.5% | -31.2% | 81.0% | -0.92 | -1.26 | -0.07 | -8.8% | 619 | 67.8% | 0.78 | +12.7% |
| `alpha_1655_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_absorp` | ETHUSDT | 4h | long_only | -59.0% | -16.4% | 70.2% | -0.63 | -0.85 | 0.01 | -2.6% | 84 | 45.2% | 0.60 | -64.4% |
| `alpha_1656_ethusdt_15m_gp_sub_wick_4_add_wick_1_zs_0_3_ls` | ETHUSDT | 15m | long_short | -99.9% | -94.3% | 99.9% | -5.34 | -5.28 | -5.80 | -82.7% | 6,241 | 53.7% | 0.71 | -59.2% |
| `alpha_1657_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_so` | ETHUSDT | 1d | short_only | -52.1% | -11.6% | 76.7% | -0.06 | -0.24 | 0.62 | +27.8% | 68 | 55.9% | 0.89 | +162.3% |
| `alpha_1658_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_ls` | ETHUSDT | 4h | long_short | -91.2% | -38.5% | 92.9% | -1.20 | -1.02 | -1.61 | -62.5% | 995 | 40.0% | 0.75 | -64.4% |
| `alpha_1659_ethusdt_30m_gp_mul_gt05_vsurge_12_tanh_0_5_lo` | ETHUSDT | 30m | long_only | -93.2% | -59.1% | 93.3% | -4.00 | -3.87 | -4.29 | -57.6% | 2,271 | 33.5% | 0.61 | -37.9% |
| `alpha_1660_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_so` | ETHUSDT | 4h | short_only | -61.4% | -17.4% | 69.6% | -0.54 | -0.45 | -0.79 | -29.4% | 363 | 40.2% | 0.78 | -64.4% |
| `alpha_1661_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian` | ETHUSDT | 1d | long_short | -100.0% | -52.9% | 100.0% | 0.27 | 0.42 | -0.92 | -90.2% | 51 | 52.9% | 0.41 | +162.3% |
| `alpha_1662_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_so` | ETHUSDT | 30m | short_only | -94.1% | -60.9% | 94.8% | -3.12 | -3.68 | -1.64 | -33.7% | 2,835 | 25.3% | 0.73 | -37.9% |
| `alpha_1663_ethusdt_1h_comp_kalman_eff_vwap_volum_dip_in_lo` | ETHUSDT | 1h | long_only | -3.8% | -1.0% | 19.0% | -0.05 | 0.20 | -1.10 | -8.0% | 52 | 42.3% | 0.97 | +12.7% |
| `alpha_1664_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 5m | short_only | -94.2% | -85.5% | 94.5% | -5.67 | -5.81 | -5.35 | -56.8% | 2,727 | 56.8% | 0.56 | -43.2% |
| `alpha_1665_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_ls` | ETHUSDT | 4h | long_short | +17.2% | +3.2% | 64.7% | 0.34 | 0.49 | -0.04 | -22.5% | 233 | 31.3% | 1.17 | -64.4% |
| `alpha_1666_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_so` | ETHUSDT | 15m | short_only | -56.4% | -28.6% | 63.9% | -1.16 | -0.72 | -2.76 | -33.4% | 1,115 | 25.9% | 0.83 | -59.2% |
| `alpha_1667_ethusdt_5m_gp_ema8_sub_wick_12_ltm05_f_0_5_lo` | ETHUSDT | 5m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | -43.2% |
| `alpha_1668_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust` | ETHUSDT | 1d | long_only | +84.6% | +10.8% | 15.1% | 0.81 | 0.95 | 0.50 | +11.6% | 12 | 75.0% | 5.19 | +162.3% |
| `alpha_1669_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_ls` | ETHUSDT | 4h | long_short | -73.9% | -23.6% | 80.3% | -0.46 | -0.28 | -0.87 | -49.1% | 444 | 52.9% | 0.87 | -64.4% |
| `alpha_1670_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_so` | ETHUSDT | 30m | short_only | -27.2% | -10.0% | 43.7% | -0.41 | 0.08 | -1.97 | -26.3% | 523 | 36.3% | 0.90 | -37.9% |
| `alpha_1671_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_so` | ETHUSDT | 15m | short_only | -99.6% | -89.5% | 99.6% | -7.73 | -7.73 | -7.86 | -77.1% | 4,986 | 21.9% | 0.59 | -59.2% |
| `alpha_1672_ethusdt_1h_gp_sub_ret_8_mul_gt05_volr_0_3_ls` | ETHUSDT | 1h | long_short | -83.1% | -36.0% | 85.2% | -0.75 | -0.48 | -1.46 | -57.3% | 2,055 | 33.2% | 0.90 | +12.7% |
| `alpha_1673_ethusdt_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls` | ETHUSDT | 1d | long_short | -16.9% | -3.0% | 78.8% | 0.22 | -0.11 | 1.13 | +114.6% | 23 | 43.5% | 1.27 | +162.3% |
| `alpha_1674_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 30m | short_only | -85.4% | -47.3% | 87.1% | -1.64 | -1.80 | -1.22 | -33.7% | 783 | 64.2% | 0.68 | -37.9% |
| `alpha_1675_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_so` | ETHUSDT | 5m | short_only | -87.7% | -75.8% | 89.0% | -5.14 | -4.80 | -6.47 | -45.4% | 2,121 | 19.4% | 0.61 | -43.2% |
| `alpha_1676_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_lo` | ETHUSDT | 1d | long_only | -47.1% | -10.1% | 56.9% | -0.17 | -0.23 | 0.01 | -4.8% | 102 | 50.0% | 0.85 | +162.3% |
| `alpha_1677_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo` | ETHUSDT | 4h | long_only | -73.7% | -23.5% | 76.8% | -0.68 | -0.61 | -0.85 | -40.4% | 571 | 38.5% | 0.81 | -64.4% |
| `alpha_1678_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_so` | ETHUSDT | 15m | short_only | -49.9% | -24.5% | 56.6% | -1.39 | -0.90 | -3.16 | -28.4% | 669 | 33.9% | 0.76 | -59.2% |
| `alpha_1679_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_so` | ETHUSDT | 1h | short_only | -88.6% | -42.0% | 90.6% | -1.80 | -2.39 | -0.57 | -22.8% | 1,826 | 25.6% | 0.75 | +12.7% |
| `alpha_1680_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_absorpt` | ETHUSDT | 4h | long_only | -25.8% | -5.8% | 37.0% | -0.53 | -0.56 | -0.49 | -5.7% | 43 | 41.9% | 0.62 | -64.4% |
| `alpha_1681_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian` | ETHUSDT | 1d | long_short | -98.8% | -51.9% | 98.9% | 0.19 | 0.41 | -1.02 | -91.3% | 42 | 45.2% | 0.32 | +162.3% |
| `alpha_1682_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_so` | ETHUSDT | 30m | short_only | -49.4% | -20.3% | 52.7% | -0.80 | -0.67 | -1.12 | -22.8% | 697 | 26.0% | 0.84 | -37.9% |
| `alpha_1683_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 15m | short_only | -86.4% | -55.5% | 87.2% | -2.16 | -2.18 | -2.10 | -40.3% | 1,305 | 63.5% | 0.69 | -59.2% |
| `alpha_1684_ethusdt_4h_comp_asymmetric_donchian_b_filter_ls` | ETHUSDT | 4h | long_short | +326.5% | +33.7% | 40.9% | 0.82 | 0.64 | 1.27 | +113.4% | 208 | 38.5% | 1.45 | -64.4% |
| `alpha_1685_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo` | ETHUSDT | 1d | long_only | -58.5% | -13.7% | 69.8% | -0.48 | -0.37 | -0.71 | -33.7% | 38 | 44.7% | 0.53 | +162.3% |
| `alpha_1686_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_so` | ETHUSDT | 5m | short_only | -55.4% | -42.2% | 59.6% | -3.10 | -3.73 | -1.87 | -15.1% | 737 | 33.2% | 0.63 | -43.2% |
| `alpha_1687_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_so` | ETHUSDT | 5m | short_only | -100.0% | -99.9% | 100.0% | -22.51 | -20.10 | -31.52 | -96.1% | 9,649 | 17.4% | 0.40 | -43.2% |
| `alpha_1688_ethusdt_1h_gp_add_diff4_min2_eff_16_wi_0_3_ls` | ETHUSDT | 1h | long_short | -94.5% | -51.7% | 94.9% | -1.15 | -1.13 | -1.18 | -60.0% | 1,902 | 42.8% | 0.85 | +12.7% |
| `alpha_1689_ethusdt_4h_liquidity_sweep_reversal_40_0_38_6_lo` | ETHUSDT | 4h | long_only | -64.3% | -18.6% | 71.4% | -0.59 | -0.70 | -0.36 | -19.7% | 145 | 51.0% | 0.71 | -64.4% |
| `alpha_1690_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_so` | ETHUSDT | 1h | short_only | -4.7% | -1.2% | 39.9% | 0.04 | 0.33 | -0.53 | -15.9% | 445 | 30.1% | 1.01 | +12.7% |
| `alpha_1691_ethusdt_4h_kalman_efficiency_trend_18_8_0_4_3_30_ls` | ETHUSDT | 4h | long_short | +92.8% | +14.0% | 54.8% | 0.51 | 0.67 | 0.12 | -9.5% | 194 | 36.1% | 1.28 | -64.4% |
| `alpha_1692_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8` | ETHUSDT | 1h | short_only | -79.0% | -32.3% | 82.7% | -0.98 | -1.35 | -0.06 | -8.0% | 515 | 68.0% | 0.74 | +12.7% |
| `alpha_1693_nasdaq_1d_gp_mul_eff_8_mul_gt05_volr_0_35_so` | NASDAQ | 1d | short_only | -1.8% | -2.7% | 1.9% | -1.16 | 0.00 | -2.11 | -1.8% | 1 | 0.0% | 0.00 | +10.2% |
| `alpha_1694_nasdaq_4h_comp_asymmetric_impulse_ef_agree_so` | NASDAQ | 4h | short_only | +1.3% | +2.0% | 8.0% | 0.22 | 0.69 | -0.49 | -1.7% | 21 | 33.3% | 1.12 | +10.1% |
| `alpha_1695_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_so` | NASDAQ | 1d | short_only | -2.9% | -4.2% | 7.7% | -0.45 | -1.58 | 1.43 | +3.0% | 10 | 50.0% | 0.67 | +10.2% |
| `alpha_1696_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust` | NASDAQ | 1d | short_only | -6.1% | -8.9% | 10.5% | -0.53 | -1.27 | 0.19 | +0.3% | 9 | 22.2% | 0.30 | +10.2% |
| `alpha_1697_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 4h | short_only | -14.2% | -20.3% | 15.3% | -1.51 | -2.34 | -0.49 | -2.3% | 120 | 28.3% | 0.70 | +10.1% |
| `alpha_1698_nasdaq_4h_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 4h | short_only | -0.4% | -0.6% | 13.5% | 0.01 | -2.22 | 3.49 | +11.1% | 51 | 33.3% | 1.00 | +10.1% |
| `alpha_1699_nasdaq_1h_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 1h | short_only | -8.8% | -12.7% | 16.8% | -1.11 | -2.72 | 3.34 | +6.9% | 141 | 58.9% | 0.78 | +9.9% |
| `alpha_1700_nasdaq_15m_gp_sub_max2_min2_eff_32_vsu_0_3_ls` | NASDAQ | 15m | long_short | -94.1% | -98.5% | 94.1% | -20.32 | -23.28 | -15.53 | -53.5% | 3,004 | 17.8% | 0.30 | +10.1% |
| `alpha_1701_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_so` | NASDAQ | 30m | short_only | -23.4% | -32.6% | 24.3% | -4.60 | -5.44 | -3.63 | -8.0% | 235 | 22.1% | 0.46 | +9.9% |
| `alpha_1702_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian` | NASDAQ | 1d | long_short | -5.2% | -7.6% | 10.8% | -0.42 | 1.70 | -0.95 | -6.2% | 2 | 50.0% | 0.06 | +10.2% |
| `alpha_1703_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_so` | NASDAQ | 5m | short_only | -73.5% | -86.0% | 73.6% | -16.29 | -18.56 | -13.73 | -35.1% | 1,272 | 13.7% | 0.26 | +10.0% |
| `alpha_1704_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls` | NASDAQ | 4h | long_short | -18.6% | -26.3% | 29.9% | -1.24 | -0.73 | -2.04 | -12.7% | 42 | 33.3% | 0.61 | +10.1% |
| `alpha_1705_nasdaq_1h_comp_kalman_eff_vwap_volum_dip_in_lo` | NASDAQ | 1h | long_only | -2.5% | -3.7% | 4.3% | -1.02 | -1.63 | 2.24 | +0.7% | 10 | 60.0% | 0.42 | +9.9% |
| `alpha_1706_nasdaq_30m_gp_mul_ema20_ret_4_gt10_max_0_5_lo` | NASDAQ | 30m | long_only | -0.6% | -0.9% | 2.6% | -0.24 | 0.75 | -2.26 | -1.8% | 17 | 58.8% | 0.88 | +9.9% |
| `alpha_1707_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo` | NASDAQ | 4h | long_only | -9.2% | -13.3% | 10.6% | -1.71 | -1.49 | -2.18 | -3.9% | 72 | 36.1% | 0.62 | +10.1% |
| `alpha_1708_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 1d | short_only | -11.6% | -16.7% | 13.9% | -1.54 | -3.03 | 0.99 | +2.6% | 25 | 24.0% | 0.40 | +10.2% |
| `alpha_1709_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 4h | long_short | -18.4% | -26.0% | 19.2% | -2.31 | -1.58 | -3.75 | -10.6% | 47 | 48.9% | 0.43 | +10.1% |
| `alpha_1710_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5` | NASDAQ | 15m | short_only | -44.2% | -57.8% | 45.2% | -6.85 | -7.93 | -4.56 | -11.5% | 597 | 39.5% | 0.39 | +10.1% |
| `alpha_1711_nasdaq_1h_gp_add_add_max2_vsurge_12_v_0_3_ls` | NASDAQ | 1h | long_short | -31.4% | -42.7% | 40.3% | -2.95 | -3.73 | -2.35 | -12.3% | 330 | 36.1% | 0.62 | +9.9% |
| `alpha_1712_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_so` | NASDAQ | 5m | short_only | -61.5% | -75.7% | 61.7% | -15.23 | -18.01 | -12.05 | -25.7% | 852 | 11.4% | 0.15 | +10.0% |
| `alpha_1713_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_so` | NASDAQ | 30m | short_only | -18.6% | -26.2% | 18.6% | -2.86 | -4.30 | -0.83 | -2.4% | 183 | 19.7% | 0.56 | +9.9% |
| `alpha_1714_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_so` | NASDAQ | 1d | short_only | -3.4% | -5.0% | 9.7% | -0.47 | -0.45 | -0.77 | -0.7% | 5 | 40.0% | 0.60 | +10.2% |
| `alpha_1715_nasdaq_5m_gp_mul_eff_16_mul_eff_16_gt_0_5_lo` | NASDAQ | 5m | long_only | -26.2% | -36.1% | 26.2% | -9.58 | -10.23 | -9.46 | -11.2% | 331 | 16.3% | 0.19 | +10.0% |
| `alpha_1716_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 15m | short_only | -90.0% | -96.7% | 90.1% | -23.58 | -27.31 | -18.06 | -47.6% | 2,194 | 15.3% | 0.25 | +10.1% |
| `alpha_1717_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian` | NASDAQ | 1d | long_short | -0.7% | -1.0% | 10.8% | -0.01 | 0.00 | -0.01 | -0.7% | 2 | 50.0% | 0.07 | +10.2% |
| `alpha_1718_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls` | NASDAQ | 4h | long_short | -11.1% | -15.9% | 22.5% | -0.70 | 0.29 | -2.08 | -12.5% | 36 | 36.1% | 0.72 | +10.1% |
| `alpha_1719_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +10.2% |
| `alpha_1720_nasdaq_1h_comp_kalman_eff_vwap_volum_dip_in_ls` | NASDAQ | 1h | long_short | -4.6% | -6.7% | 5.3% | -1.07 | -0.56 | -1.99 | -3.1% | 15 | 46.7% | 0.51 | +9.9% |
| `alpha_1721_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5` | NASDAQ | 30m | short_only | -23.4% | -32.6% | 25.1% | -3.29 | -3.82 | -1.78 | -3.4% | 286 | 52.8% | 0.58 | +9.9% |
| `alpha_1722_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo` | NASDAQ | 1d | long_only | +0.3% | +0.4% | 10.8% | 0.11 | 1.08 | -0.66 | -4.1% | 5 | 60.0% | 1.09 | +10.2% |
| `alpha_1723_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_so` | NASDAQ | 15m | short_only | -28.2% | -38.7% | 28.4% | -5.97 | -7.18 | -3.57 | -6.3% | 356 | 19.1% | 0.42 | +10.1% |
| `alpha_1724_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_so` | NASDAQ | 1h | short_only | -7.1% | -10.3% | 10.2% | -0.94 | -1.50 | -0.04 | -0.3% | 82 | 28.1% | 0.73 | +9.9% |
| `alpha_1725_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo` | NASDAQ | 4h | long_only | -12.3% | -17.7% | 14.1% | -1.49 | -1.23 | -1.98 | -6.1% | 23 | 43.5% | 0.34 | +10.1% |
| `alpha_1726_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 5m | short_only | -99.9% | -100.0% | 99.9% | -64.29 | -72.92 | -53.28 | -89.1% | 7,050 | 9.3% | 0.12 | +10.0% |
| `alpha_1727_nasdaq_4h_gp_sub_ret_8_add_add_vsurge_0_5_lo` | NASDAQ | 4h | long_only | -9.5% | -13.7% | 15.4% | -1.37 | -0.08 | -3.50 | -9.0% | 39 | 25.6% | 0.58 | +10.1% |
| `alpha_1728_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls` | NASDAQ | 4h | long_short | -6.7% | -9.7% | 17.7% | -0.44 | 0.47 | -1.72 | -9.3% | 35 | 37.1% | 0.83 | +10.1% |
| `alpha_1729_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_so` | NASDAQ | 15m | short_only | -38.4% | -51.2% | 38.9% | -5.97 | -7.36 | -3.91 | -11.2% | 370 | 17.3% | 0.40 | +10.1% |
| `alpha_1730_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1` | NASDAQ | 5m | short_only | -86.6% | -94.9% | 86.7% | -22.96 | -24.47 | -20.02 | -43.5% | 1,972 | 18.9% | 0.14 | +10.0% |
| `alpha_1731_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_so` | NASDAQ | 1h | short_only | -15.8% | -22.5% | 18.0% | -3.64 | -5.28 | -1.35 | -2.5% | 154 | 25.3% | 0.51 | +9.9% |
| `alpha_1732_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 30m | short_only | -67.4% | -81.0% | 67.5% | -13.04 | -14.71 | -10.27 | -26.7% | 1,032 | 18.3% | 0.35 | +9.9% |
| `alpha_1733_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo` | NASDAQ | 4h | long_only | -12.0% | -17.2% | 12.0% | -2.71 | -2.20 | -4.13 | -5.0% | 56 | 35.7% | 0.39 | +10.1% |
| `alpha_1734_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_so` | NASDAQ | 1d | short_only | +2.4% | +3.6% | 10.0% | 0.30 | -1.48 | 1.65 | +8.7% | 2 | 50.0% | 1.51 | +10.2% |
| `alpha_1735_nasdaq_15m_gp_sub_ret_8_mul_gt05_volr_0_3_ls` | NASDAQ | 15m | long_short | -83.1% | -92.8% | 83.4% | -13.80 | -15.65 | -10.47 | -36.8% | 1,685 | 19.5% | 0.40 | +10.1% |
| `alpha_1736_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt` | NASDAQ | 4h | long_only | -12.6% | -18.0% | 15.4% | -1.74 | -1.28 | -2.62 | -6.9% | 27 | 48.1% | 0.40 | +10.1% |
| `alpha_1737_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo` | NASDAQ | 1d | long_only | -1.5% | -2.3% | 4.4% | -0.43 | -0.97 | 0.57 | +0.6% | 2 | 50.0% | 0.08 | +10.2% |
| `alpha_1738_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_so` | NASDAQ | 1h | short_only | -45.7% | -59.4% | 45.8% | -7.22 | -8.91 | -4.85 | -14.4% | 502 | 21.3% | 0.44 | +9.9% |
| `alpha_1739_nasdaq_1d_comp_asymmetric_impulse_ef_agree_so` | NASDAQ | 1d | short_only | -9.8% | -14.1% | 11.5% | -1.00 | -0.61 | -1.57 | -7.0% | 5 | 40.0% | 0.25 | +10.2% |
| `alpha_1740_nasdaq_30m_gp_min2_min2_neg_vsurge_36_0_5_lo` | NASDAQ | 30m | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +9.9% |
| `alpha_1741_nasdaq_4h_liquidity_sweep_reversal_16_0_28_16_ls` | NASDAQ | 4h | long_short | -11.6% | -16.7% | 23.1% | -0.69 | -1.94 | 1.11 | +5.9% | 63 | 55.6% | 0.81 | +10.1% |
| `alpha_1742_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b` | NASDAQ | 1d | long_short | -0.0% | -0.0% | 1.1% | -0.02 | -0.63 | 1.27 | +0.5% | 1 | 0.0% | 0.00 | +10.2% |
| `alpha_1743_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 5m | short_only | -82.4% | -92.3% | 82.5% | -20.42 | -22.36 | -16.81 | -37.7% | 1,724 | 20.1% | 0.15 | +10.0% |
| `alpha_1744_nasdaq_1h_comp_kalman_eff_liquidity_dip_in_ls` | NASDAQ | 1h | long_short | -0.2% | -0.3% | 5.5% | 0.02 | 0.43 | -0.97 | -1.8% | 46 | 54.4% | 1.00 | +9.9% |
| `alpha_1745_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_so` | NASDAQ | 30m | short_only | -8.7% | -12.7% | 8.8% | -2.26 | -2.94 | -1.37 | -2.2% | 108 | 26.9% | 0.60 | +9.9% |
| `alpha_1746_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo` | NASDAQ | 1d | long_only | +2.6% | +3.9% | 10.8% | 0.35 | 0.22 | 0.54 | +1.9% | 4 | 75.0% | 10.44 | +10.2% |
| `alpha_1747_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls` | NASDAQ | 4h | long_short | -8.7% | -12.7% | 21.6% | -0.65 | -0.25 | -1.33 | -6.5% | 35 | 37.1% | 0.73 | +10.1% |
| `alpha_1748_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_so` | NASDAQ | 15m | short_only | -34.5% | -46.5% | 34.7% | -5.23 | -6.12 | -4.06 | -11.8% | 326 | 18.1% | 0.42 | +10.1% |
| `alpha_1749_nasdaq_5m_gp_mul_eff_16_tanh_ret_8_0_5_lo` | NASDAQ | 5m | long_only | -55.2% | -69.5% | 56.4% | -14.46 | -15.28 | -13.26 | -22.8% | 825 | 21.2% | 0.26 | +10.0% |
| `alpha_1750_nasdaq_1h_gp_sub_ret_8_mul_gt05_volr_0_3_ls` | NASDAQ | 1h | long_short | -34.3% | -46.2% | 36.9% | -3.29 | -3.53 | -2.80 | -10.9% | 400 | 27.5% | 0.64 | +9.9% |
| `alpha_1751_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8` | NASDAQ | 30m | short_only | -19.5% | -27.5% | 21.0% | -2.73 | -3.38 | -0.77 | -1.5% | 236 | 55.9% | 0.60 | +9.9% |
| `alpha_1752_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_so` | NASDAQ | 1d | short_only | -2.1% | -3.1% | 4.4% | -0.70 | 1.42 | -3.76 | -4.3% | 3 | 33.3% | 0.53 | +10.2% |
| `alpha_1753_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_so` | NASDAQ | 5m | short_only | -69.7% | -82.9% | 69.8% | -15.71 | -19.05 | -12.57 | -32.4% | 1,080 | 12.8% | 0.24 | +10.0% |
| `alpha_1754_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo` | NASDAQ | 4h | long_only | -12.0% | -17.3% | 14.8% | -1.90 | -1.00 | -4.17 | -7.6% | 83 | 38.5% | 0.58 | +10.1% |
| `alpha_1755_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_so` | NASDAQ | 15m | short_only | -79.1% | -90.1% | 79.1% | -17.08 | -19.26 | -14.11 | -38.2% | 1,458 | 15.2% | 0.28 | +10.1% |
| `alpha_1756_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo` | NASDAQ | 1d | long_only | -0.5% | -0.8% | 2.0% | -0.22 | -1.68 | 0.57 | +0.6% | 1 | 0.0% | 0.00 | +10.2% |
| `alpha_1757_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt` | NASDAQ | 4h | long_short | -7.0% | -10.2% | 7.2% | -1.99 | -1.17 | -3.36 | -4.6% | 20 | 30.0% | 0.35 | +10.1% |
| `alpha_1758_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8` | NASDAQ | 15m | short_only | -38.6% | -51.4% | 39.8% | -5.68 | -6.91 | -2.94 | -7.4% | 528 | 42.0% | 0.44 | +10.1% |
| `alpha_1759_nasdaq_4h_comp_kalman_eff_vwap_volum_filter_ls` | NASDAQ | 4h | long_short | +8.3% | +12.5% | 5.6% | 1.09 | 1.26 | 0.82 | +2.1% | 56 | 55.4% | 1.38 | +10.1% |
| `alpha_1760_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_so` | NASDAQ | 30m | short_only | -18.1% | -25.6% | 19.4% | -2.94 | -4.48 | -0.45 | -1.2% | 165 | 19.4% | 0.53 | +9.9% |
| `alpha_1761_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_so` | NASDAQ | 5m | short_only | -25.5% | -35.3% | 26.1% | -6.57 | -8.05 | -4.08 | -6.3% | 251 | 16.3% | 0.27 | +10.0% |
| `alpha_1762_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_so` | NASDAQ | 1d | short_only | -6.6% | -9.5% | 9.9% | -0.77 | -0.92 | -0.19 | -0.2% | 4 | 25.0% | 0.12 | +10.2% |
| `alpha_1763_nasdaq_1h_gp_ema20_min2_eff_8_mul_ret_0_3_ls` | NASDAQ | 1h | long_short | +2.1% | +3.1% | 15.3% | 0.25 | 0.22 | 0.32 | +1.0% | 78 | 38.5% | 1.07 | +9.9% |
| `alpha_1764_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls` | NASDAQ | 4h | long_short | -13.7% | -19.6% | 23.0% | -1.27 | 0.06 | -3.59 | -13.7% | 28 | 39.3% | 0.58 | +10.1% |
| `alpha_1765_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_so` | NASDAQ | 30m | short_only | -55.0% | -69.3% | 55.0% | -10.50 | -12.17 | -7.75 | -18.9% | 705 | 20.0% | 0.37 | +9.9% |
| `alpha_1766_nasdaq_1h_comp_kalman_eff_liquidity_dip_in_lo` | NASDAQ | 1h | long_only | +3.9% | +5.8% | 2.7% | 1.07 | 1.31 | 0.45 | +0.4% | 26 | 65.4% | 1.54 | +9.9% |
| `alpha_1767_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b` | NASDAQ | 1d | long_only | +0.0% | +0.0% | 0.0% | 0.00 | 0.00 | 0.00 | +0.0% | 0 | 0.0% | 0.00 | +10.2% |
| `alpha_1768_nasdaq_15m_thermo_entropy_regime_45_1_2_0_25_so` | NASDAQ | 15m | short_only | -6.1% | -8.8% | 8.5% | -1.56 | -2.48 | 0.32 | +0.4% | 120 | 30.0% | 0.73 | +10.1% |
| `alpha_1769_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo` | NASDAQ | 4h | long_only | -13.6% | -19.4% | 19.1% | -1.18 | -0.39 | -2.29 | -11.2% | 20 | 55.0% | 0.43 | +10.1% |
| `alpha_1770_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls` | NASDAQ | 1d | long_short | +14.9% | +22.8% | 6.1% | 1.38 | 0.57 | 2.44 | +12.1% | 10 | 80.0% | 3.65 | +10.2% |
| `alpha_1771_nasdaq_1h_damped_oscillator_reversion_36_14_1_0_1_8_1` | NASDAQ | 1h | short_only | -9.0% | -13.1% | 16.8% | -1.25 | -2.97 | 2.96 | +6.2% | 128 | 61.7% | 0.75 | +9.9% |
| `alpha_1772_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_so` | NASDAQ | 5m | short_only | -99.2% | -99.9% | 99.2% | -45.08 | -48.45 | -40.66 | -78.8% | 4,746 | 9.8% | 0.14 | +10.0% |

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

- `alpha_1770_nasdaq_1d_hurst_variance_regime_6_96_0_12_1_6_ls`: เหตุผล `TRADES_LT_30`
- `alpha_1705_nasdaq_1h_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1734_nasdaq_1d_kalman_efficiency_trend_12_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_1627_ethusdt_1d_kalman_efficiency_trend_40_8_0_25_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1650_ethusdt_1d_kalman_efficiency_trend_40_8_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1695_nasdaq_1d_hurst_variance_regime_3_36_0_12_1_6_so`: เหตุผล `TRADES_LT_30`
- `alpha_1742_nasdaq_1d_vwap_volume_dislocation_32_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30`
- `alpha_1673_ethusdt_1d_kalman_efficiency_trend_40_8_0_55_3_30_ls`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1708_nasdaq_1d_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `TRADES_LT_30`
- `alpha_1646_ethusdt_1d_vwap_volume_dislocation_32_2_0_1_45_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1635_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1657_ethusdt_1d_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1756_nasdaq_1d_asymmetric_semivariance_60_0_32_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1737_nasdaq_1d_asymmetric_semivariance_60_0_22_momentum_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1640_ethusdt_1d_asymmetric_semivariance_24_0_42_momentum_l`: เหตุผล `TRADES_LT_30, MAX_DD_EXCEEDS_50PCT`
- `alpha_1613_ethusdt_1d_gp_sub_ret_8_mul_gt05_volr_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1746_nasdaq_1d_hurst_variance_regime_8_72_0_16_1_8_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1668_ethusdt_1d_vwap_volume_dislocation_32_2_3_1_7_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1766_nasdaq_1h_comp_kalman_eff_liquidity_dip_in_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1587_xauusd_4h_gp_mul_add_tanh_ret_8_wick_0_5_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1617_ethusdt_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `MAX_DD_EXCEEDS_50PCT`
- `alpha_1581_xauusd_1d_kalman_efficiency_trend_12_3_0_25_3_30_so`: เหตุผล `TRADES_LT_30`
- `alpha_1696_nasdaq_1d_vwap_volume_dislocation_20_1_6_1_25_thrust`: เหตุผล `TRADES_LT_30`
- `alpha_1601_xauusd_1d_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `TRADES_LT_30`
- `alpha_1691_ethusdt_4h_kalman_efficiency_trend_18_8_0_4_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1676_ethusdt_1d_comp_heiken_ma_ibs_revers_dip_in_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1655_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE`
- `alpha_1667_ethusdt_5m_gp_ema8_sub_wick_12_ltm05_f_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1719_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1740_nasdaq_30m_gp_min2_min2_neg_vsurge_36_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1767_nasdaq_1d_vwap_volume_dislocation_48_2_3_1_7_thrust_b`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1717_nasdaq_1d_asymmetric_semivariance_60_0_42_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1665_ethusdt_4h_kalman_efficiency_trend_18_8_0_25_3_30_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1724_nasdaq_1h_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1611_xauusd_30m_gp_min2_diff4_sub_ret_32_ef_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1692_ethusdt_1h_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1654_ethusdt_1h_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1762_nasdaq_1d_liquidity_sweep_reversal_16_0_28_10_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1597_xauusd_30m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1582_xauusd_4h_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1647_ethusdt_1h_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1620_ethusdt_4h_gp_sub_fundz_21_mul_gt05_vo_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1689_ethusdt_4h_liquidity_sweep_reversal_40_0_38_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1760_nasdaq_30m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1697_nasdaq_4h_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1694_nasdaq_4h_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1680_ethusdt_4h_vwap_volume_dislocation_32_2_3_1_7_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1690_ethusdt_1h_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1580_xauusd_4h_comp_asymmetric_vwap_volum_filter_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1679_ethusdt_1h_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1641_ethusdt_1h_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1624_ethusdt_4h_liquidity_sweep_reversal_40_0_28_10_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1722_nasdaq_1d_hurst_variance_regime_8_72_0_12_1_6_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1629_ethusdt_4h_vwap_volume_dislocation_32_2_0_1_45_absorp`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1685_ethusdt_1d_hurst_variance_regime_6_96_0_2_2_0_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1622_ethusdt_1d_asymmetric_semivariance_24_0_42_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1751_nasdaq_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1714_nasdaq_1d_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1660_ethusdt_4h_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1643_ethusdt_4h_liquidity_sweep_reversal_40_0_28_16_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1579_xauusd_1d_gp_mul_add_wick_1_zs24_ret_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1713_nasdaq_30m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1625_ethusdt_1d_hurst_variance_regime_3_36_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1677_ethusdt_4h_hurst_variance_regime_4_36_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1669_ethusdt_4h_liquidity_sweep_reversal_24_0_38_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1653_ethusdt_1d_hurst_variance_regime_6_96_0_16_1_8_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1661_ethusdt_1d_asymmetric_semivariance_36_0_22_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1702_nasdaq_1d_asymmetric_semivariance_60_0_32_contrarian`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1744_nasdaq_1h_comp_kalman_eff_liquidity_dip_in_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1592_xauusd_4h_liquidity_sweep_reversal_16_0_28_6_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1681_ethusdt_1d_asymmetric_semivariance_36_0_32_contrarian`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1618_ethusdt_1h_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1649_ethusdt_30m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1586_xauusd_30m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1663_ethusdt_1h_comp_kalman_eff_vwap_volum_dip_in_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1682_ethusdt_30m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1688_ethusdt_1h_gp_add_diff4_min2_eff_16_wi_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1674_ethusdt_30m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1633_ethusdt_4h_hurst_variance_regime_4_36_0_12_1_6_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1588_xauusd_1h_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1747_nasdaq_4h_kalman_efficiency_trend_18_3_0_25_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1731_nasdaq_1h_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1745_nasdaq_30m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1672_ethusdt_1h_gp_sub_ret_8_mul_gt05_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1603_xauusd_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1739_nasdaq_1d_comp_asymmetric_impulse_ef_agree_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1658_ethusdt_4h_hurst_variance_regime_3_96_0_12_1_6_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1662_ethusdt_30m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1593_xauusd_30m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1728_nasdaq_4h_comp_asymmetric_donchian_b_filter_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1631_ethusdt_1h_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1721_nasdaq_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1623_ethusdt_1h_comp_kalman_eff_vwap_volum_filter_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1642_ethusdt_30m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1602_xauusd_1h_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1686_ethusdt_5m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1670_ethusdt_30m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1725_nasdaq_4h_liquidity_sweep_reversal_24_0_28_10_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1720_nasdaq_1h_comp_kalman_eff_vwap_volum_dip_in_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1704_nasdaq_4h_kalman_efficiency_trend_12_8_0_4_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1718_nasdaq_4h_kalman_efficiency_trend_12_8_0_55_3_30_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1584_xauusd_1h_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1683_ethusdt_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1693_nasdaq_1d_gp_mul_eff_8_mul_gt05_volr_0_35_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1707_nasdaq_4h_hurst_variance_regime_3_72_0_16_1_8_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1621_ethusdt_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1706_nasdaq_30m_gp_mul_ema20_ret_4_gt10_max_0_5_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1769_nasdaq_4h_liquidity_sweep_reversal_24_0_28_16_lo`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1644_ethusdt_1h_gp_add_sub_mul_wick_1_wick_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1591_xauusd_1d_hurst_variance_regime_3_36_0_12_1_6_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1711_nasdaq_1h_gp_add_add_max2_vsurge_12_v_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1608_xauusd_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1632_ethusdt_30m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1736_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1636_ethusdt_15m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1666_ethusdt_15m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1750_nasdaq_1h_gp_sub_ret_8_mul_gt05_volr_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1758_nasdaq_15m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1678_ethusdt_15m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1757_nasdaq_4h_vwap_volume_dislocation_20_2_0_1_45_absorpt`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1630_ethusdt_15m_gp_sub_wick_4_mul_gt05_volr_0_3_ls`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1626_ethusdt_30m_gp_diff4_max2_mul_eff_8_vsu_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1727_nasdaq_4h_gp_sub_ret_8_add_add_vsurge_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1596_xauusd_15m_thermo_entropy_regime_30_1_25_0_15_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1723_nasdaq_15m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1764_nasdaq_4h_kalman_efficiency_trend_18_3_0_4_3_30_ls`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1701_nasdaq_30m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1619_ethusdt_30m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1709_nasdaq_4h_vwap_volume_dislocation_20_1_6_1_25_absorpt`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1752_nasdaq_1d_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `TRADES_LT_30, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1637_ethusdt_5m_gp_min2_diff4_add_eff_8_ret_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1589_xauusd_15m_fluid_reynolds_breakout_8_28_20_0_35_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1729_nasdaq_15m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1748_nasdaq_15m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1761_nasdaq_5m_thermo_entropy_regime_45_1_2_0_25_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1733_nasdaq_4h_hurst_variance_regime_3_72_0_2_2_0_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1754_nasdaq_4h_hurst_variance_regime_3_96_0_12_1_6_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1659_ethusdt_30m_gp_mul_gt05_vsurge_12_tanh_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1639_ethusdt_15m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1710_nasdaq_15m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1738_nasdaq_1h_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1651_ethusdt_5m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1664_ethusdt_5m_damped_oscillator_reversion_36_14_1_0_1_8`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1656_ethusdt_15m_gp_sub_wick_4_add_wick_1_zs_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1675_ethusdt_5m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1595_xauusd_5m_gp_mul_gt05_vsurge_36_tanh_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1634_ethusdt_5m_damped_oscillator_reversion_24_14_1_0_1_5`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1599_xauusd_15m_kinematic_jerk_momentum_12_6_14_0_15_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1628_ethusdt_5m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1765_nasdaq_30m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1671_ethusdt_15m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1715_nasdaq_5m_gp_mul_eff_16_mul_eff_16_gt_0_5_lo`: เหตุผล `OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1732_nasdaq_30m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1735_nasdaq_15m_gp_sub_ret_8_mul_gt05_volr_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1610_xauusd_5m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1712_nasdaq_5m_thermo_entropy_regime_30_1_25_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1648_ethusdt_15m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1753_nasdaq_5m_fluid_reynolds_breakout_10_36_20_0_45_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1749_nasdaq_5m_gp_mul_eff_16_tanh_ret_8_0_5_lo`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1703_nasdaq_5m_fluid_reynolds_breakout_8_28_20_0_35_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1604_xauusd_5m_fluid_reynolds_breakout_8_28_20_0_35_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1598_xauusd_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1755_nasdaq_15m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1700_nasdaq_15m_gp_sub_max2_min2_eff_32_vsu_0_3_ls`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1743_nasdaq_5m_damped_oscillator_reversion_36_14_1_0_1_8_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1716_nasdaq_15m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1730_nasdaq_5m_damped_oscillator_reversion_24_14_1_0_1_5_1`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1687_ethusdt_5m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1772_nasdaq_5m_kinematic_jerk_momentum_12_6_14_0_15_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1645_ethusdt_5m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
- `alpha_1726_nasdaq_5m_kinematic_jerk_momentum_8_5_14_0_12_so`: เหตุผล `MAX_DD_EXCEEDS_50PCT, OOS_NOT_PROFITABLE, OOS_SHARPE_LE_0`
