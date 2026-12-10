# Alpha_mining — Beta Mining Daily Summary (2026-12-06)

- **Generated (UTC):** `2026-12-10T01:47:01Z`
- **Batch Models Tested Today:** `60` | **Cumulative Total Trials (`N_trials`):** `500`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-12-06 — 60 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_360_tf15m_thermo_grid_36_6_0_82_fixed_2_0_net_fixed_4_0_siz` | `tf15m:thermo_grid_36_6_0.82` | `fixed_2.0` (2.00%) | +2932.27 (+29.32%) | 88.2% | 20.96% | 1.40x | +1.68% | 4.98% | 510 (100.0%) |
| `beta_361_tf5m_hawkes_flow_24_0_85_1_4_ewma_logret_60_4_8_1_8_0_1` | `tf5m:hawkes_flow_24_0.85_1.4` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.55%) | +1412.50 (+14.12%) | 100.0% | 11.65% | 1.21x | -0.61% | 3.09% | 3,963 (100.0%) |
| `beta_362_tf30m_reynolds_lam_30_0_45_inv_step_0_1_3_0_1_6_0_1_1_5` | `tf30m:reynolds_lam_30_0.45` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.62%) | +2898.41 (+28.98%) | 41.8% | 31.83% | 0.91x | -9.79% | 13.52% | 525 (100.0%) |
| `beta_363_tf15m_asym_skew_48_0_20_atr_60_4_5_0_1_1_5_net_fixed_1` | `tf15m:asym_skew_48_0.20` | `atr_60_4.5_0.1_1.5` (0.50%) | +3616.84 (+36.17%) | 66.7% | 30.31% | 1.19x | -5.22% | 9.73% | 1,291 (100.0%) |
| `beta_364_tf30m_supertrend_14_4_logret_90_4_8_0_1_1_6_net_fixed_2` | `tf30m:supertrend_14_4` | `logret_90_4.8_0.1_1.6` (0.48%) | +3088.88 (+30.89%) | 87.6% | 12.58% | 2.46x | +15.31% | 3.15% | 876 (100.0%) |
| `beta_365_tf5m_kalman_er_30_0_55_parkinson_60_4_2_0_1_1_8_net_dyn` | `tf5m:kalman_er_30_0.55` | `parkinson_60_4.2_0.1_1.8` (0.32%) | +3004.78 (+30.05%) | 77.8% | 27.40% | 1.10x | -6.66% | 7.84% | 14,817 (100.0%) |
| `beta_366_tf5m_spring_hooke_45_0_5_0_6_fixed_0_2_net_fixed_0_5_si` | `tf5m:spring_hooke_45_-0.5_0.6` | `fixed_0.2` (0.20%) | +3535.98 (+35.36%) | 46.4% | 34.03% | 1.04x | -11.24% | 9.69% | 5,069 (100.0%) |
| `beta_367_tf15m_ema_20_50_atr_45_3_2_0_1_1_2_net_fixed_0_8_size_f` | `tf15m:ema_20_50` | `atr_45_3.2_0.1_1.2` (0.33%) | +4235.75 (+42.36%) | 54.2% | 37.64% | 1.13x | -9.84% | 11.51% | 1,051 (100.0%) |
| `beta_368_tf30m_rsi_trend_21_50_50_inv_step_0_2_3_5_2_0_0_1_2_0_n` | `tf30m:rsi_trend_21_50_50` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.44%) | +2599.68 (+26.00%) | 86.3% | 14.43% | 1.80x | +7.23% | 2.36% | 928 (100.0%) |
| `beta_369_tf30m_sweep_rev_30_ewma_logret_30_3_5_1_6_0_1_1_4_net_f` | `tf30m:sweep_rev_30` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.62%) | +930.07 (+9.30%) | 30.1% | 7.56% | 1.23x | +1.52% | 1.22% | 309 (100.0%) |
| `beta_370_tf15m_kinematic_brake_20_0_25_parkinson_45_3_5_0_1_1_4` | `tf15m:kinematic_brake_20_0.25` | `parkinson_45_3.5_0.1_1.4` (0.83%) | +3272.72 (+32.73%) | 28.1% | 25.08% | 1.30x | +2.62% | 4.87% | 277 (100.0%) |
| `beta_371_tf30m_vwap_z_60_0_6_0_4_logret_60_3_8_0_1_1_2_net_fixed` | `tf30m:vwap_z_60_-0.6_0.4` | `logret_60_3.8_0.1_1.2` (0.36%) | +2213.95 (+22.14%) | 98.7% | 20.75% | 1.07x | -5.55% | 3.98% | 2,068 (100.0%) |
| `beta_372_tf5m_rsi_reversion_14_40_60_fixed_0_6_net_fixed_1_2_siz` | `tf5m:rsi_reversion_14_40_60` | `fixed_0.6` (0.60%) | +4085.48 (+40.85%) | 64.7% | 26.01% | 1.57x | +1.03% | 6.80% | 3,058 (100.0%) |
| `beta_373_tf15m_squeeze_pulse_20_2_0_1_5_fixed_1_2_net_fixed_3_0` | `tf15m:squeeze_pulse_20_2.0_1.5` | `fixed_1.2` (1.20%) | +1078.78 (+10.79%) | 90.2% | 7.31% | 1.48x | +2.25% | 1.28% | 689 (100.0%) |
| `beta_374_tf15m_amihud_abs_45_0_30_atr_60_4_5_0_1_1_5_net_decay_1` | `tf15m:amihud_abs_45_0.30` | `atr_60_4.5_0.1_1.5` (0.45%) | +2131.01 (+21.31%) | 96.7% | 17.49% | 1.22x | -2.13% | 4.97% | 5,472 (100.0%) |
| `beta_375_tf5m_choppiness_grid_20_50_fixed_1_2_net_fixed_2_0_size` | `tf5m:choppiness_grid_20_50` | `fixed_1.2` (1.20%) | +1894.24 (+18.94%) | 98.7% | 9.63% | 1.97x | +6.53% | 2.21% | 1,505 (100.0%) |
| `beta_376_tf30m_hurst_vr_6_60_1_10_inv_convex_0_3_3_2_4_5_0_3_2_0` | `tf30m:hurst_vr_6_60_1.10` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.69%) | +2215.23 (+22.15%) | 100.0% | 20.34% | 1.09x | -4.79% | 3.77% | 2,597 (100.0%) |
| `beta_377_tf15m_mtf_brake_8_24_6_ewma_logret_30_3_5_1_6_0_1_1_4_n` | `tf15m:mtf_brake_8_24_6` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.32%) | +1455.89 (+14.56%) | 100.0% | 13.26% | 1.10x | -2.12% | 2.25% | 5,582 (100.0%) |
| `beta_378_tf5m_vwap_z_60_0_6_0_4_asym_vol_45_2_4_5_0_0_2_1_4_net` | `tf5m:vwap_z_60_-0.6_0.4` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.31%) | +3214.29 (+32.14%) | 60.8% | 28.30% | 1.14x | -4.61% | 13.15% | 4,700 (100.0%) |
| `beta_379_tf30m_rsi_trend_21_50_50_inv_step_0_1_3_0_1_6_0_1_1_5_n` | `tf30m:rsi_trend_21_50_50` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.35%) | +2856.37 (+28.56%) | 99.3% | 17.30% | 1.65x | +3.71% | 2.66% | 1,597 (100.0%) |
| `beta_380_tf5m_supertrend_14_4_parkinson_60_4_2_0_1_1_8_net_dyn_s` | `tf5m:supertrend_14_4` | `parkinson_60_4.2_0.1_1.8` (0.31%) | +2106.84 (+21.07%) | 100.0% | 13.17% | 1.60x | +2.17% | 2.78% | 4,335 (100.0%) |
| `beta_381_tf15m_asym_skew_32_0_25_logret_60_3_8_0_1_1_2_net_fixed` | `tf15m:asym_skew_32_0.25` | `logret_60_3.8_0.1_1.2` (0.32%) | +4160.80 (+41.61%) | 58.8% | 27.09% | 1.54x | +1.33% | 6.91% | 1,934 (100.0%) |
| `beta_382_tf30m_spring_hooke_45_0_5_0_6_fixed_1_5_net_fixed_5_0_s` | `tf30m:spring_hooke_45_-0.5_0.6` | `fixed_1.5` (1.50%) | +1175.73 (+11.76%) | 88.2% | 7.78% | 1.51x | +1.57% | 2.02% | 607 (100.0%) |
| `beta_383_tf15m_ema_20_50_inv_step_0_2_3_5_2_0_0_1_2_0_net_fixed` | `tf15m:ema_20_50` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.56%) | +3447.63 (+34.48%) | 92.8% | 28.38% | 1.22x | -3.93% | 5.39% | 1,054 (100.0%) |
| `beta_384_tf5m_ha_asym_vol_60_2_8_5_5_0_2_1_6_net_decay_1_2_0_25` | `tf5m:ha` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.30%) | +3185.01 (+31.85%) | 47.1% | 36.68% | 0.87x | -16.52% | 15.63% | 3,415 (100.0%) |
| `beta_385_tf30m_thermo_grid_36_6_0_82_ewma_logret_60_4_8_1_8_0_1` | `tf30m:thermo_grid_36_6_0.82` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.55%) | +4199.94 (+42.00%) | 42.5% | 36.87% | 1.14x | -9.72% | 18.54% | 890 (100.0%) |
| `beta_386_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_d` | `tf15m:squeeze_pulse_20_2.0_1.5` | `atr_45_3.2_0.1_1.2` (0.42%) | +3536.04 (+35.36%) | 53.6% | 32.69% | 1.08x | -8.80% | 8.16% | 1,496 (100.0%) |
| `beta_387_tf5m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_ne` | `tf5m:rsi_reversion_14_40_60` | `parkinson_45_3.5_0.1_1.4` (0.25%) | +3538.25 (+35.38%) | 34.6% | 40.53% | 0.87x | -17.65% | 23.69% | 3,079 (100.0%) |
| `beta_388_tf30m_hawkes_flow_36_0_88_1_3_inv_convex_0_2_2_8_4_0_0` | `tf30m:hawkes_flow_36_0.88_1.3` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.51%) | +3200.03 (+32.00%) | 98.7% | 21.32% | 1.50x | +2.99% | 4.69% | 2,014 (100.0%) |
| `beta_389_tf5m_kalman_er_45_0_50_logret_90_4_8_0_1_1_6_net_dyn_si` | `tf5m:kalman_er_45_0.50` | `logret_90_4.8_0.1_1.6` (0.41%) | +3293.67 (+32.94%) | 68.6% | 26.73% | 1.23x | -4.05% | 9.61% | 10,003 (100.0%) |
| `beta_390_tf15m_kinematic_brake_20_0_25_fixed_2_0_net_fixed_4_0_s` | `tf15m:kinematic_brake_20_0.25` | `fixed_2.0` (2.00%) | +1005.00 (+10.05%) | 26.1% | 6.89% | 1.46x | +3.81% | 1.56% | 147 (100.0%) |
| `beta_391_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size` | `tf30m:reynolds_lam_45_0.40` | `fixed_0.8` (0.80%) | +1264.69 (+12.65%) | 26.8% | 11.69% | 1.08x | +0.35% | 2.48% | 326 (100.0%) |
| `beta_392_tf15m_sweep_rev_45_fixed_0_1_net_fixed_0_6_size_usddd_4` | `tf15m:sweep_rev_45` | `fixed_0.1` (0.10%) | +776.41 (+7.76%) | 24.2% | 7.97% | 0.97x | +1.55% | 1.08% | 303 (100.0%) |
| `beta_393_tf30m_ha_fixed_0_6_net_fixed_2_5_size_usd_75_0_01_0_05` | `tf30m:ha` | `fixed_0.6` (0.60%) | +3831.95 (+38.32%) | 86.3% | 19.46% | 1.97x | +7.93% | 5.94% | 1,478 (100.0%) |
| `beta_394_tf5m_rsi_trend_28_50_50_inv_convex_0_3_3_2_4_5_0_3_2_0` | `tf5m:rsi_trend_28_50_50` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.47%) | +1904.14 (+19.04%) | 100.0% | 12.98% | 1.47x | +2.73% | 3.35% | 1,865 (100.0%) |
| `beta_395_tf30m_spring_hooke_60_0_7_0_5_atr_60_4_5_0_1_1_5_net_fi` | `tf30m:spring_hooke_60_-0.7_0.5` | `atr_60_4.5_0.1_1.5` (0.53%) | +1812.63 (+18.13%) | 98.7% | 15.03% | 1.21x | -1.55% | 2.64% | 1,964 (100.0%) |
| `beta_396_tf30m_spring_hooke_45_0_5_0_6_atr_60_4_5_0_1_1_5_net_fi` | `tf30m:spring_hooke_45_-0.5_0.6` | `atr_60_4.5_0.1_1.5` (0.51%) | +1333.20 (+13.33%) | 99.3% | 8.70% | 1.53x | +1.80% | 1.47% | 2,330 (100.0%) |
| `beta_397_tf5m_ha_fixed_0_1_net_fixed_0_4_size_eqpct_0_50_0_01_0` | `tf5m:ha` | `fixed_0.1` (0.10%) | +4067.94 (+40.68%) | 39.9% | 37.52% | 1.08x | -11.62% | 16.65% | 9,078 (100.0%) |
| `beta_398_tf15m_squeeze_pulse_20_2_0_1_5_ewma_logret_30_3_5_1_6_0` | `tf15m:squeeze_pulse_20_2.0_1.5` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.43%) | +3631.17 (+36.31%) | 88.2% | 19.83% | 1.83x | +8.31% | 5.14% | 2,764 (100.0%) |
| `beta_399_tf30m_rsi_trend_28_50_50_asym_vol_45_2_4_5_0_0_2_1_4_ne` | `tf30m:rsi_trend_28_50_50` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.24%) | +1681.47 (+16.81%) | 98.0% | 9.99% | 1.68x | +5.23% | 1.32% | 2,155 (100.0%) |
| `beta_400_tf5m_supertrend_10_3_inv_convex_0_2_2_8_4_0_0_2_1_8_net` | `tf5m:supertrend_10_3` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.37%) | +1971.29 (+19.71%) | 100.0% | 13.20% | 1.49x | +2.75% | 4.29% | 3,173 (100.0%) |
| `beta_401_tf15m_vwap_z_90_0_8_0_5_inv_step_0_2_3_5_2_0_0_1_2_0_ne` | `tf15m:vwap_z_90_-0.8_0.5` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.54%) | +2219.13 (+22.19%) | 99.3% | 18.00% | 1.23x | -2.66% | 3.30% | 2,132 (100.0%) |
| `beta_402_tf30m_ema_13_55_parkinson_60_4_2_0_1_1_8_net_fixed_2_0` | `tf30m:ema_13_55` | `parkinson_60_4.2_0.1_1.8` (0.33%) | +3626.08 (+36.26%) | 69.9% | 25.94% | 1.40x | -0.76% | 3.98% | 932 (100.0%) |
| `beta_403_tf5m_asym_skew_32_0_25_logret_60_3_8_0_1_1_2_net_dyn_si` | `tf5m:asym_skew_32_0.25` | `logret_60_3.8_0.1_1.2` (0.29%) | +3112.72 (+31.13%) | 96.7% | 20.28% | 1.53x | +1.88% | 8.11% | 6,787 (100.0%) |
| `beta_404_tf15m_thermo_grid_36_6_0_82_fixed_2_0_net_fixed_4_0_siz` | `tf15m:thermo_grid_36_6_0.82` | `fixed_2.0` (2.00%) | +2084.78 (+20.85%) | 91.5% | 11.90% | 1.75x | +6.22% | 3.00% | 534 (100.0%) |
| `beta_405_tf30m_choppiness_grid_20_50_inv_step_0_1_3_0_1_6_0_1_1` | `tf30m:choppiness_grid_20_50` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.42%) | +3507.00 (+35.07%) | 50.3% | 36.68% | 0.96x | -14.46% | 14.11% | 2,412 (100.0%) |
| `beta_406_tf5m_amihud_abs_30_0_35_inv_convex_0_3_3_2_4_5_0_3_2_0` | `tf5m:amihud_abs_30_0.35` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.86%) | +3790.89 (+37.91%) | 66.0% | 31.71% | 1.20x | -7.16% | 12.18% | 3,122 (100.0%) |
| `beta_407_tf15m_hurst_vr_4_48_1_15_atr_45_3_2_0_1_1_2_net_decay_1` | `tf15m:hurst_vr_4_48_1.15` | `atr_45_3.2_0.1_1.2` (0.33%) | +3156.67 (+31.57%) | 32.0% | 40.44% | 0.78x | -21.01% | 16.07% | 1,770 (100.0%) |
| `beta_408_tf5m_hawkes_flow_36_0_88_1_3_asym_vol_60_2_8_5_5_0_2_1` | `tf5m:hawkes_flow_36_0.88_1.3` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.28%) | +3746.75 (+37.47%) | 32.0% | 40.46% | 0.93x | -17.39% | 20.53% | 1,561 (100.0%) |
| `beta_409_tf15m_kalman_er_30_0_55_ewma_logret_60_4_8_1_8_0_1_1_8` | `tf15m:kalman_er_30_0.55` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.62%) | +3398.31 (+33.98%) | 56.2% | 32.94% | 1.03x | -11.14% | 14.60% | 2,567 (100.0%) |
| `beta_410_tf30m_mtf_brake_8_24_6_logret_90_4_8_0_1_1_6_net_fixed` | `tf30m:mtf_brake_8_24_6` | `logret_90_4.8_0.1_1.6` (0.33%) | +2844.61 (+28.45%) | 94.8% | 18.44% | 1.54x | +2.64% | 3.99% | 2,664 (100.0%) |
| `beta_411_tf5m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_ne` | `tf5m:rsi_reversion_14_40_60` | `parkinson_45_3.5_0.1_1.4` (0.26%) | +2588.99 (+25.89%) | 90.8% | 20.57% | 1.26x | +0.48% | 5.18% | 10,952 (100.0%) |
| `beta_412_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size` | `tf30m:reynolds_lam_45_0.40` | `fixed_0.8` (0.80%) | +2779.23 (+27.79%) | 24.2% | 19.10% | 1.45x | +5.03% | 3.95% | 302 (100.0%) |
| `beta_413_tf15m_kinematic_brake_20_0_25_fixed_1_0_net_fixed_3_0_s` | `tf15m:kinematic_brake_20_0.25` | `fixed_1.0` (1.00%) | +1748.48 (+17.48%) | 28.1% | 11.43% | 1.53x | +6.54% | 2.94% | 246 (100.0%) |
| `beta_414_tf5m_sweep_rev_45_fixed_0_2_net_fixed_0_5_size_prog_0_0` | `tf5m:sweep_rev_45` | `fixed_0.2` (0.20%) | +2090.41 (+20.90%) | 11.8% | 16.43% | 1.27x | +13.81% | 0.83% | 148 (100.0%) |
| `beta_415_tf30m_supertrend_10_3_fixed_1_5_net_fixed_5_0_size_usd` | `tf30m:supertrend_10_3` | `fixed_1.5` (1.50%) | +1763.87 (+17.64%) | 60.8% | 9.60% | 1.84x | +6.94% | 1.63% | 273 (100.0%) |
| `beta_416_tf15m_spring_hooke_60_0_7_0_5_inv_step_0_2_3_5_2_0_0_1` | `tf15m:spring_hooke_60_-0.7_0.5` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.48%) | +1997.27 (+19.97%) | 100.0% | 15.84% | 1.26x | -1.39% | 3.22% | 2,891 (100.0%) |
| `beta_417_tf5m_thermo_grid_36_6_0_82_asym_vol_45_2_4_5_0_0_2_1_4` | `tf5m:thermo_grid_36_6_0.82` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.26%) | +3191.02 (+31.91%) | 79.1% | 27.87% | 1.15x | -6.04% | 7.27% | 8,223 (100.0%) |
| `beta_418_tf30m_ha_inv_convex_0_2_2_8_4_0_0_2_1_8_net_fixed_1_0_s` | `tf30m:ha` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.59%) | +3175.50 (+31.75%) | 99.3% | 25.82% | 1.23x | -3.08% | 7.65% | 2,984 (100.0%) |
| `beta_419_tf15m_rsi_trend_28_50_50_logret_60_3_8_0_1_1_2_net_fixe` | `tf15m:rsi_trend_28_50_50` | `logret_60_3.8_0.1_1.2` (0.28%) | +3884.19 (+38.84%) | 85.6% | 23.90% | 1.63x | +2.77% | 5.37% | 1,736 (100.0%) |

## 2. Cumulative Top-9 Ranking Board (Cashflow สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Trial # | Batch Date | Realized Cashflow | Max DD (%) | CF / DD | MTM Return | Liquidated? |
|---:|---|---:|---|---:|---:|---:|---:|---|
| **#1** | `beta_119_pure_grid_fixed_1_0_net_fixed_5_0_size_usd_85` | #119 | `2026-11-29` | **+4085.99** | 22.28% | 1.83x | +8.36% | NO |
| **#2** | `beta_228_tf5m_reynolds_lam_30_0_45_atr_45_3_2_0_1_1_2_net_dyn_si` | #228 | `2026-12-02` | **+4065.47** | 24.53% | 1.66x | +4.96% | NO |
| **#3** | `beta_357_tf30m_hawkes_flow_36_0_88_1_3_inv_step_0_2_3_5_2_0_0_1` | #357 | `2026-12-05` | **+4060.71** | 27.07% | 1.50x | +1.70% | NO |
| **#4** | `beta_118_pure_grid_fixed_1_0_net_fixed_4_0_size_usd_85` | #118 | `2026-11-29` | **+4015.63** | 22.61% | 1.78x | +7.21% | NO |
| **#5** | `beta_112_pure_grid_fixed_1_0_net_fixed_2_0_size_fixed_0_03` | #112 | `2026-11-29` | **+4013.81** | 26.91% | 1.49x | +0.47% | NO |
| **#6** | `beta_355_tf5m_asym_skew_32_0_25_fixed_0_6_net_fixed_1_2_size_fix` | #355 | `2026-12-05` | **+4009.37** | 27.03% | 1.48x | +0.72% | NO |
| **#7** | `beta_117_pure_grid_fixed_1_0_net_fixed_3_0_size_usd_85` | #117 | `2026-11-29` | **+3996.98** | 22.05% | 1.81x | +7.52% | NO |
| **#8** | `beta_226_tf30m_hawkes_flow_24_0_85_1_4_inv_step_0_2_3_5_2_0_0_1` | #226 | `2026-12-02` | **+3977.88** | 26.48% | 1.50x | +1.43% | NO |
| **#9** | `beta_116_pure_grid_fixed_1_0_net_fixed_2_0_size_usd_85` | #116 | `2026-11-29` | **+3968.66** | 21.83% | 1.82x | +7.26% | NO |

### โมเดลที่ไม่ผ่าน Hard Gate (Disqualified)

- `beta_308_tf5m_squeeze_pulse_20_2_0_1_5_fixed_0_2_net_fixed_0_5_s`: Cashflow `+5264.86`, Max DD `32.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_123_pure_grid_fixed_1_0_net_fixed_5_0_size_prog_0_015_0_055`: Cashflow `+4524.00`, Max DD `24.92%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_122_pure_grid_fixed_1_0_net_fixed_4_0_size_prog_0_015_0_055`: Cashflow `+4430.32`, Max DD `25.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_319_tf15m_reynolds_lam_30_0_45_atr_60_4_5_0_1_1_5_net_fixed`: Cashflow `+4375.96`, Max DD `24.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_348_tf30m_kalman_er_30_0_55_parkinson_45_3_5_0_1_1_4_net_fi`: Cashflow `+4375.38`, Max DD `37.67%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_250_tf5m_reynolds_lam_30_0_45_parkinson_60_4_2_0_1_1_8_net`: Cashflow `+4362.82`, Max DD `35.74%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_350_tf5m_kinematic_brake_30_0_20_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+4360.69`, Max DD `31.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_138_pure_grid_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+4354.87`, Max DD `27.42%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_121_pure_grid_fixed_1_0_net_fixed_3_0_size_prog_0_015_0_055`: Cashflow `+4345.18`, Max DD `24.83%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_235_tf5m_squeeze_pulse_20_2_0_1_5_inv_step_0_1_3_0_1_6_0_1`: Cashflow `+4328.59`, Max DD `35.77%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_136_pure_grid_fixed_0_80_net_fixed_3_0_size_usd_85`: Cashflow `+4313.21`, Max DD `24.65%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_120_pure_grid_fixed_1_0_net_fixed_2_0_size_prog_0_015_0_055`: Cashflow `+4298.05`, Max DD `24.66%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_367_tf15m_ema_20_50_atr_45_3_2_0_1_1_2_net_fixed_0_8_size_f`: Cashflow `+4235.75`, Max DD `37.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_225_tf5m_squeeze_pulse_20_2_0_1_5_logret_90_4_8_0_1_1_6_net`: Cashflow `+4228.81`, Max DD `26.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_159_kalman_er_45_0_50_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+4214.49`, Max DD `27.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_385_tf30m_thermo_grid_36_6_0_82_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+4199.94`, Max DD `36.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_297_tf15m_kinematic_brake_30_0_20_parkinson_45_3_5_0_1_1_4`: Cashflow `+4184.61`, Max DD `31.24%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_141_kalman_er_30_0_55_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+4170.19`, Max DD `27.89%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_252_tf30m_hawkes_flow_24_0_85_1_4_ewma_logret_30_3_5_1_6_0`: Cashflow `+4166.59`, Max DD `38.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_381_tf15m_asym_skew_32_0_25_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+4160.80`, Max DD `27.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_259_tf15m_reynolds_lam_30_0_45_logret_60_3_8_0_1_1_2_net_fi`: Cashflow `+4137.89`, Max DD `34.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_115_pure_grid_fixed_1_0_net_fixed_5_0_size_fixed_0_03`: Cashflow `+4136.48`, Max DD `27.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_133_kalman_er_30_0_55_fixed_0_80_net_fixed_2_5_size_usd_85`: Cashflow `+4105.77`, Max DD `24.98%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_232_tf30m_kalman_er_30_0_55_inv_step_0_1_3_0_1_6_0_1_1_5_ne`: Cashflow `+4103.95`, Max DD `40.52%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_289_tf30m_thermo_grid_36_6_0_82_inv_step_0_2_3_5_2_0_0_1_2`: Cashflow `+4085.92`, Max DD `31.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_372_tf5m_rsi_reversion_14_40_60_fixed_0_6_net_fixed_1_2_siz`: Cashflow `+4085.48`, Max DD `26.01%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_216_tf30m_hawkes_flow_24_0_85_1_4_parkinson_60_4_2_0_1_1_8`: Cashflow `+4076.50`, Max DD `33.35%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_397_tf5m_ha_fixed_0_1_net_fixed_0_4_size_eqpct_0_50_0_01_0`: Cashflow `+4067.94`, Max DD `37.52%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_134_vwap_z_60_0_6_0_4_fixed_1_0_net_fixed_3_0_size_prog_0_0`: Cashflow `+4052.83`, Max DD `25.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_114_pure_grid_fixed_1_0_net_fixed_4_0_size_fixed_0_03`: Cashflow `+4048.15`, Max DD `27.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_113_pure_grid_fixed_1_0_net_fixed_3_0_size_fixed_0_03`: Cashflow `+4029.64`, Max DD `27.11%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_238_tf5m_kinematic_brake_30_0_20_atr_60_4_5_0_1_1_5_net_dyn`: Cashflow `+4005.13`, Max DD `32.30%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_233_tf30m_thermo_grid_36_6_0_82_fixed_0_3_net_dyn_size_prog`: Cashflow `+3990.94`, Max DD `26.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_331_tf15m_kalman_er_45_0_50_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+3980.73`, Max DD `36.17%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_144_vwap_z_60_0_6_0_4_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3941.89`, Max DD `28.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_162_vwap_z_90_0_8_0_5_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3926.24`, Max DD `28.36%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_290_tf15m_reynolds_lam_30_0_45_ewma_logret_60_4_8_1_8_0_1_1`: Cashflow `+3913.68`, Max DD `22.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_477_tf5m_choppiness_grid_28_54_logret_90_4_8_0_1_1_6_net_dy`: Cashflow `+3909.96`, Max DD `35.98%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_323_tf15m_ema_20_50_parkinson_60_4_2_0_1_1_8_net_fixed_1_2`: Cashflow `+3898.93`, Max DD `38.62%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_318_tf5m_squeeze_pulse_20_2_0_1_5_parkinson_45_3_5_0_1_1_4`: Cashflow `+3877.85`, Max DD `27.19%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_333_tf30m_squeeze_pulse_20_2_0_1_5_fixed_0_8_net_fixed_3_0`: Cashflow `+3865.59`, Max DD `31.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_239_tf15m_reynolds_lam_30_0_45_fixed_0_4_net_fixed_1_5_size`: Cashflow `+3863.62`, Max DD `29.45%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_215_tf30m_squeeze_pulse_20_2_0_1_5_logret_60_3_8_0_1_1_2_ne`: Cashflow `+3815.86`, Max DD `39.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_476_tf15m_hawkes_flow_24_0_85_1_4_inv_step_0_1_3_0_1_6_0_1`: Cashflow `+3797.78`, Max DD `37.91%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_406_tf5m_amihud_abs_30_0_35_inv_convex_0_3_3_2_4_5_0_3_2_0`: Cashflow `+3790.89`, Max DD `31.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_462_tf30m_ha_parkinson_60_4_2_0_1_1_8_net_fixed_2_0_size_eq`: Cashflow `+3784.49`, Max DD `29.21%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_343_tf5m_asym_skew_32_0_25_inv_step_0_2_3_5_2_0_0_1_2_0_net`: Cashflow `+3775.54`, Max DD `35.14%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_230_tf15m_vwap_z_90_0_8_0_5_parkinson_60_4_2_0_1_1_8_net_fi`: Cashflow `+3773.77`, Max DD `30.45%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_335_tf5m_ema_13_55_logret_90_4_8_0_1_1_6_net_dyn_size_fixed`: Cashflow `+3763.08`, Max DD `35.26%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_262_tf5m_hawkes_flow_24_0_85_1_4_fixed_0_1_net_fixed_0_4_si`: Cashflow `+3762.11`, Max DD `40.10%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_277_tf30m_reynolds_lam_30_0_45_fixed_0_5_net_fixed_2_0_size`: Cashflow `+3758.82`, Max DD `27.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_236_tf15m_hawkes_flow_24_0_85_1_4_parkinson_45_3_5_0_1_1_4`: Cashflow `+3757.79`, Max DD `38.17%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_213_tf5m_thermo_grid_36_6_0_82_fixed_0_1_net_fixed_0_4_size`: Cashflow `+3756.52`, Max DD `35.92%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_475_tf30m_thermo_grid_48_6_0_78_atr_45_3_2_0_1_1_2_net_fixe`: Cashflow `+3753.07`, Max DD `33.55%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_219_tf5m_kalman_er_45_0_50_fixed_0_3_net_fixed_0_8_size_fix`: Cashflow `+3752.52`, Max DD `44.54%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_408_tf5m_hawkes_flow_36_0_88_1_3_asym_vol_60_2_8_5_5_0_2_1`: Cashflow `+3746.75`, Max DD `40.46%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_278_tf15m_kalman_er_30_0_55_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+3729.61`, Max DD `27.90%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_274_tf15m_hawkes_flow_24_0_85_1_4_logret_90_4_8_0_1_1_6_net`: Cashflow `+3704.66`, Max DD `37.46%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_224_tf30m_asym_skew_32_0_25_parkinson_45_3_5_0_1_1_4_net_fi`: Cashflow `+3693.43`, Max DD `37.82%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_299_tf15m_reynolds_lam_30_0_45_fixed_0_1_net_fixed_0_6_size`: Cashflow `+3687.61`, Max DD `29.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_328_tf5m_asym_skew_32_0_25_ewma_logret_30_3_5_1_6_0_1_1_4_n`: Cashflow `+3681.29`, Max DD `33.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_161_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3679.74`, Max DD `29.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_288_tf5m_rsi_trend_21_50_50_fixed_0_1_net_fixed_0_4_size_fi`: Cashflow `+3674.84`, Max DD `46.68%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_247_tf5m_thermo_grid_36_6_0_82_fixed_0_4_net_fixed_1_0_size`: Cashflow `+3671.34`, Max DD `34.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_254_tf15m_kalman_er_45_0_50_ewma_logret_60_4_8_1_8_0_1_1_8`: Cashflow `+3666.61`, Max DD `27.48%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_304_tf5m_kalman_er_45_0_50_ewma_logret_30_3_5_1_6_0_1_1_4_n`: Cashflow `+3627.96`, Max DD `36.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_140_pure_grid_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+3626.55`, Max DD `29.67%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_491_tf15m_squeeze_pulse_20_2_0_1_5_ewma_logret_30_3_5_1_6_0`: Cashflow `+3626.30`, Max DD `37.59%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_296_tf5m_hawkes_flow_24_0_85_1_4_logret_60_3_8_0_1_1_2_net`: Cashflow `+3624.60`, Max DD `26.83%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_363_tf15m_asym_skew_48_0_20_atr_60_4_5_0_1_1_5_net_fixed_1`: Cashflow `+3616.84`, Max DD `30.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_314_tf30m_rsi_reversion_14_40_60_fixed_1_0_net_fixed_4_0_si`: Cashflow `+3607.02`, Max DD `33.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_489_tf15m_thermo_grid_36_6_0_82_atr_45_3_2_0_1_1_2_net_deca`: Cashflow `+3605.43`, Max DD `40.43%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_330_tf30m_reynolds_lam_30_0_45_parkinson_45_3_5_0_1_1_4_net`: Cashflow `+3585.58`, Max DD `30.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_143_kalman_er_30_0_55_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3562.04`, Max DD `29.85%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_276_tf5m_kinematic_brake_20_0_25_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+3548.08`, Max DD `37.12%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_078_rsi_reversion_5_30_70`: Cashflow `+3547.03`, Max DD `32.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_387_tf5m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_ne`: Cashflow `+3538.25`, Max DD `40.53%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_386_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_d`: Cashflow `+3536.04`, Max DD `32.69%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_366_tf5m_spring_hooke_45_0_5_0_6_fixed_0_2_net_fixed_0_5_si`: Cashflow `+3535.98`, Max DD `34.03%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_405_tf30m_choppiness_grid_20_50_inv_step_0_1_3_0_1_6_0_1_1`: Cashflow `+3507.00`, Max DD `36.68%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_079_rsi_reversion_14_45_55`: Cashflow `+3491.53`, Max DD `32.39%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_265_tf30m_kalman_er_45_0_50_inv_step_0_1_3_0_1_6_0_1_1_5_ne`: Cashflow `+3491.29`, Max DD `36.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_243_tf30m_kalman_er_30_0_55_logret_90_4_8_0_1_1_6_net_fixed`: Cashflow `+3487.43`, Max DD `40.45%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_258_tf30m_squeeze_pulse_20_2_0_1_5_ewma_logret_60_4_8_1_8_0`: Cashflow `+3480.68`, Max DD `37.27%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_076_rsi_reversion_9_35_65`: Cashflow `+3469.95`, Max DD `31.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_356_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_f`: Cashflow `+3462.04`, Max DD `33.12%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_005_rsi_reversion_14_40_60`: Cashflow `+3454.95`, Max DD `32.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_485_tf5m_hurst_vr_4_48_1_15_asym_vol_45_2_4_5_0_0_2_1_4_net`: Cashflow `+3452.90`, Max DD `28.83%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_354_tf5m_ha_fixed_0_2_net_fixed_0_5_size_fixed_0_05`: Cashflow `+3430.01`, Max DD `44.46%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_146_vwap_z_60_0_6_0_4_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3421.10`, Max DD `29.79%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_164_vwap_z_90_0_8_0_5_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3412.12`, Max DD `29.49%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_409_tf15m_kalman_er_30_0_55_ewma_logret_60_4_8_1_8_0_1_1_8`: Cashflow `+3398.31`, Max DD `32.94%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_077_rsi_reversion_9_40_60`: Cashflow `+3367.71`, Max DD `33.91%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_473_tf15m_hurst_vr_4_48_1_15_ewma_logret_30_3_5_1_6_0_1_1_4`: Cashflow `+3332.79`, Max DD `31.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_001_ha_1m`: Cashflow `+3319.32`, Max DD `30.20%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_137_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_fix`: Cashflow `+3312.64`, Max DD `30.60%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_018_rsi_reversion_7_30_70`: Cashflow `+3312.00`, Max DD `31.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_267_tf5m_vwap_z_90_0_8_0_5_fixed_0_2_net_fixed_0_5_size_fix`: Cashflow `+3309.75`, Max DD `32.22%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_220_tf15m_kinematic_brake_20_0_25_logret_90_4_8_0_1_1_6_net`: Cashflow `+3309.18`, Max DD `20.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_389_tf5m_kalman_er_45_0_50_logret_90_4_8_0_1_1_6_net_dyn_si`: Cashflow `+3293.67`, Max DD `26.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_261_tf5m_spring_hooke_60_0_7_0_5_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+3286.99`, Max DD `26.69%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_370_tf15m_kinematic_brake_20_0_25_parkinson_45_3_5_0_1_1_4`: Cashflow `+3272.72`, Max DD `25.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_300_tf5m_spring_hooke_45_0_5_0_6_logret_90_4_8_0_1_1_6_net`: Cashflow `+3252.39`, Max DD `27.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_273_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_f`: Cashflow `+3246.33`, Max DD `31.88%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_019_rsi_reversion_21_40_60`: Cashflow `+3233.99`, Max DD `29.96%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_378_tf5m_vwap_z_60_0_6_0_4_asym_vol_45_2_4_5_0_0_2_1_4_net`: Cashflow `+3214.29`, Max DD `28.30%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_221_tf30m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+3188.44`, Max DD `27.70%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_384_tf5m_ha_asym_vol_60_2_8_5_5_0_2_1_6_net_decay_1_2_0_25`: Cashflow `+3185.01`, Max DD `36.68%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_358_tf5m_thermo_grid_36_6_0_82_logret_60_3_8_0_1_1_2_net_dy`: Cashflow `+3173.38`, Max DD `39.33%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_407_tf15m_hurst_vr_4_48_1_15_atr_45_3_2_0_1_1_2_net_decay_1`: Cashflow `+3156.67`, Max DD `40.44%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_492_tf5m_kalman_er_45_0_50_parkinson_60_4_2_0_1_1_8_net_dyn`: Cashflow `+3153.18`, Max DD `45.77%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_486_tf30m_choppiness_grid_28_54_parkinson_45_3_5_0_1_1_4_ne`: Cashflow `+3094.27`, Max DD `34.88%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_362_tf30m_reynolds_lam_30_0_45_inv_step_0_1_3_0_1_6_0_1_1_5`: Cashflow `+2898.41`, Max DD `31.83%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_332_tf5m_rsi_reversion_14_40_60_atr_45_3_2_0_1_1_2_net_dyn`: Cashflow `+2896.67`, Max DD `33.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_412_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size`: Cashflow `+2779.23`, Max DD `19.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_496_tf30m_reynolds_lam_30_0_45_fixed_1_0_net_fixed_4_0_size`: Cashflow `+2696.25`, Max DD `17.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_312_tf30m_reynolds_lam_45_0_40_logret_90_4_8_0_1_1_6_net_fi`: Cashflow `+2470.24`, Max DD `25.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_324_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+2452.28`, Max DD `29.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_165_sweep_rev_45_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+2246.66`, Max DD `10.52%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_147_sweep_rev_30_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+2169.11`, Max DD `10.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_414_tf5m_sweep_rev_45_fixed_0_2_net_fixed_0_5_size_prog_0_0`: Cashflow `+2090.41`, Max DD `16.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_167_sweep_rev_45_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1971.82`, Max DD `8.92%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_495_tf15m_kinematic_brake_30_0_20_fixed_0_1_net_fixed_0_6_s`: Cashflow `+1896.35`, Max DD `12.30%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_149_sweep_rev_30_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1867.51`, Max DD `8.69%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_413_tf15m_kinematic_brake_20_0_25_fixed_1_0_net_fixed_3_0_s`: Cashflow `+1748.48`, Max DD `11.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_260_tf30m_kinematic_brake_30_0_20_inv_step_0_2_3_5_2_0_0_1`: Cashflow `+1639.26`, Max DD `16.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_338_tf30m_sweep_rev_30_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1625.64`, Max DD `15.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_298_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1507.34`, Max DD `18.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_391_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size`: Cashflow `+1264.69`, Max DD `11.69%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_135_sweep_rev_30_fixed_0_75_net_fixed_2_0_size_fixed_0_02`: Cashflow `+1081.87`, Max DD `7.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_264_tf30m_sweep_rev_30_parkinson_60_4_2_0_1_1_8_net_fixed_2`: Cashflow `+1059.79`, Max DD `10.14%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_390_tf15m_kinematic_brake_20_0_25_fixed_2_0_net_fixed_4_0_s`: Cashflow `+1005.00`, Max DD `6.89%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_369_tf30m_sweep_rev_30_ewma_logret_30_3_5_1_6_0_1_1_4_net_f`: Cashflow `+930.07`, Max DD `7.56%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_352_tf30m_sweep_rev_45_fixed_1_2_net_fixed_4_0_size_eqpct_0`: Cashflow `+899.27`, Max DD `8.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_474_tf5m_sweep_rev_30_inv_convex_0_3_3_2_4_5_0_3_2_0_net_de`: Cashflow `+862.16`, Max DD `5.49%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_166_sweep_rev_45_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+837.39`, Max DD `5.42%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_148_sweep_rev_30_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+805.22`, Max DD `5.40%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_392_tf15m_sweep_rev_45_fixed_0_1_net_fixed_0_6_size_usddd_4`: Cashflow `+776.41`, Max DD `7.97%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_497_tf5m_sweep_rev_45_fixed_0_3_net_fixed_0_8_size_fixed_0`: Cashflow `+708.05`, Max DD `7.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_281_tf15m_sweep_rev_30_parkinson_45_3_5_0_1_1_4_net_fixed_1`: Cashflow `+627.60`, Max DD `5.37%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_191_sweep_rev_30_fixed_0_40_net_fixed_1_0_size_usd_25_0_005`: Cashflow `+625.22`, Max DD `3.21%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_192_sweep_rev_30_fixed_0_35_net_fixed_0_8_size_fixed_0_01`: Cashflow `+557.98`, Max DD `3.75%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
