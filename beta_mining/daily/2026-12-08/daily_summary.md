# Alpha_mining — Beta Mining Daily Summary (2026-12-08)

- **Generated (UTC):** `2026-12-10T01:47:01Z`
- **Batch Models Tested Today:** `46` | **Cumulative Total Trials (`N_trials`):** `500`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-12-08 — 46 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_458_tf15m_spring_hooke_60_0_7_0_5_ewma_logret_30_3_5_1_6_0` | `tf15m:spring_hooke_60_-0.7_0.5` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.42%) | +1855.96 (+18.56%) | 100.0% | 13.36% | 1.39x | +0.29% | 2.05% | 3,605 (100.0%) |
| `beta_459_tf5m_vwap_z_90_0_8_0_5_fixed_0_3_net_fixed_0_8_size_usd` | `tf5m:vwap_z_90_-0.8_0.5` | `fixed_0.3` (0.30%) | +2248.09 (+22.48%) | 100.0% | 15.18% | 1.48x | +2.12% | 2.53% | 5,960 (100.0%) |
| `beta_448_tf30m_supertrend_10_3_atr_60_4_5_0_1_1_5_net_fixed_1_2` | `tf30m:supertrend_10_3` | `atr_60_4.5_0.1_1.5` (0.55%) | +1427.91 (+14.28%) | 97.4% | 10.98% | 1.30x | +2.25% | 2.11% | 1,200 (100.0%) |
| `beta_460_tf5m_rsi_trend_21_50_50_inv_convex_0_2_2_8_4_0_0_2_1_8` | `tf5m:rsi_trend_21_50_50` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.37%) | +2167.49 (+21.67%) | 100.0% | 14.96% | 1.45x | +1.94% | 4.61% | 2,721 (100.0%) |
| `beta_461_tf15m_rsi_reversion_14_40_60_inv_step_0_2_3_5_2_0_0_1_2` | `tf15m:rsi_reversion_14_40_60` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.50%) | +1989.69 (+19.90%) | 100.0% | 17.49% | 1.14x | -1.65% | 4.25% | 3,693 (100.0%) |
| `beta_462_tf30m_ha_parkinson_60_4_2_0_1_1_8_net_fixed_2_0_size_eq` | `tf30m:ha` | `parkinson_60_4.2_0.1_1.8` (0.30%) | +3784.49 (+37.84%) | 65.4% | 29.21% | 1.30x | -4.19% | 9.35% | 2,243 (100.0%) |
| `beta_463_tf5m_ema_20_50_asym_vol_45_2_4_5_0_0_2_1_4_net_decay_1` | `tf5m:ema_20_50` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.23%) | +3863.77 (+38.64%) | 77.8% | 24.87% | 1.55x | +2.25% | 6.34% | 2,998 (100.0%) |
| `beta_464_tf15m_spring_hooke_45_0_5_0_6_inv_step_0_2_3_5_2_0_0_1` | `tf15m:spring_hooke_45_-0.5_0.6` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.45%) | +1998.81 (+19.99%) | 100.0% | 15.71% | 1.27x | -0.89% | 2.19% | 3,272 (100.0%) |
| `beta_465_tf5m_vwap_z_60_0_6_0_4_fixed_0_1_net_fixed_0_4_size_usd` | `tf5m:vwap_z_60_-0.6_0.4` | `fixed_0.1` (0.10%) | +3287.21 (+32.87%) | 84.3% | 24.03% | 1.37x | +1.33% | 7.61% | 10,539 (100.0%) |
| `beta_466_tf30m_rsi_reversion_14_40_60_ewma_logret_60_4_8_1_8_0_1` | `tf30m:rsi_reversion_14_40_60` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.64%) | +1728.51 (+17.29%) | 100.0% | 14.15% | 1.22x | -0.31% | 4.07% | 2,094 (100.0%) |
| `beta_467_tf15m_rsi_trend_28_50_50_atr_60_4_5_0_1_1_5_net_decay_1` | `tf15m:rsi_trend_28_50_50` | `atr_60_4.5_0.1_1.5` (0.42%) | +2430.77 (+24.31%) | 99.3% | 11.22% | 2.17x | +8.24% | 1.00% | 1,535 (100.0%) |
| `beta_468_tf30m_ha_inv_convex_0_2_2_8_4_0_0_2_1_8_net_fixed_1_0_s` | `tf30m:ha` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.43%) | +2578.34 (+25.78%) | 99.3% | 17.15% | 1.50x | +2.44% | 6.19% | 3,578 (100.0%) |
| `beta_469_tf5m_supertrend_10_3_asym_vol_45_2_4_5_0_0_2_1_4_net_de` | `tf5m:supertrend_10_3` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.24%) | +2366.09 (+23.66%) | 100.0% | 18.67% | 1.27x | -0.71% | 4.37% | 5,073 (100.0%) |
| `beta_470_tf5m_ema_20_50_logret_60_3_8_0_1_1_2_net_dyn_size_usd_7` | `tf5m:ema_20_50` | `logret_60_3.8_0.1_1.2` (0.28%) | +3205.67 (+32.06%) | 91.5% | 18.73% | 1.71x | +3.63% | 4.26% | 4,066 (100.0%) |
| `beta_471_tf15m_mtf_brake_10_30_8_parkinson_60_4_2_0_1_1_8_net_fi` | `tf15m:mtf_brake_10_30_8` | `parkinson_60_4.2_0.1_1.8` (0.27%) | +3296.53 (+32.97%) | 81.0% | 30.40% | 1.08x | -9.48% | 4.81% | 3,926 (100.0%) |
| `beta_472_tf30m_asym_skew_48_0_20_fixed_1_0_net_fixed_4_0_size_pr` | `tf30m:asym_skew_48_0.20` | `fixed_1.0` (1.00%) | +2862.01 (+28.62%) | 66.0% | 18.70% | 1.53x | +8.81% | 1.66% | 450 (100.0%) |
| `beta_473_tf15m_hurst_vr_4_48_1_15_ewma_logret_30_3_5_1_6_0_1_1_4` | `tf15m:hurst_vr_4_48_1.15` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.39%) | +3332.79 (+33.33%) | 57.5% | 31.28% | 1.07x | -10.26% | 9.63% | 3,358 (100.0%) |
| `beta_474_tf5m_sweep_rev_30_inv_convex_0_3_3_2_4_5_0_3_2_0_net_de` | `tf5m:sweep_rev_30` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.44%) | +862.16 (+8.62%) | 9.8% | 5.49% | 1.57x | +2.82% | 2.06% | 111 (100.0%) |
| `beta_475_tf30m_thermo_grid_48_6_0_78_atr_45_3_2_0_1_1_2_net_fixe` | `tf30m:thermo_grid_48_6_0.78` | `atr_45_3.2_0.1_1.2` (0.34%) | +3753.07 (+37.53%) | 49.0% | 33.55% | 1.12x | -8.70% | 10.78% | 1,962 (100.0%) |
| `beta_476_tf15m_hawkes_flow_24_0_85_1_4_inv_step_0_1_3_0_1_6_0_1` | `tf15m:hawkes_flow_24_0.85_1.4` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.43%) | +3797.78 (+37.98%) | 47.1% | 37.91% | 1.00x | -13.72% | 14.03% | 1,322 (100.0%) |
| `beta_477_tf5m_choppiness_grid_28_54_logret_90_4_8_0_1_1_6_net_dy` | `tf5m:choppiness_grid_28_54` | `logret_90_4.8_0.1_1.6` (0.36%) | +3909.96 (+39.10%) | 36.6% | 35.98% | 1.09x | -11.01% | 22.02% | 3,588 (100.0%) |
| `beta_478_tf30m_squeeze_pulse_30_2_0_1_4_asym_vol_60_2_8_5_5_0_2` | `tf30m:squeeze_pulse_30_2.0_1.4` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.29%) | +2903.22 (+29.03%) | 98.7% | 21.91% | 1.32x | +0.64% | 3.36% | 2,640 (100.0%) |
| `beta_479_tf15m_amihud_abs_30_0_35_parkinson_45_3_5_0_1_1_4_net_d` | `tf15m:amihud_abs_30_0.35` | `parkinson_45_3.5_0.1_1.4` (0.24%) | +2951.75 (+29.52%) | 87.6% | 21.05% | 1.40x | -0.79% | 6.23% | 7,853 (100.0%) |
| `beta_480_tf5m_kalman_er_30_0_55_fixed_2_0_net_fixed_3_0_size_usd` | `tf5m:kalman_er_30_0.55` | `fixed_2.0` (2.00%) | +1478.66 (+14.79%) | 97.4% | 7.89% | 1.87x | +4.75% | 1.99% | 858 (100.0%) |
| `beta_452_tf5m_rsi_trend_28_50_50_inv_convex_0_2_2_8_4_0_0_2_1_8` | `tf5m:rsi_trend_28_50_50` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.34%) | +1800.07 (+18.00%) | 100.0% | 13.57% | 1.33x | +1.23% | 2.34% | 2,526 (100.0%) |
| `beta_441_tf15m_spring_hooke_60_0_7_0_5_fixed_2_0_net_fixed_4_0_s` | `tf15m:spring_hooke_60_-0.7_0.5` | `fixed_2.0` (2.00%) | +1323.65 (+13.24%) | 93.5% | 7.37% | 1.79x | +3.47% | 2.19% | 637 (100.0%) |
| `beta_481_tf30m_vwap_z_60_0_6_0_4_ewma_logret_60_4_8_1_8_0_1_1_8` | `tf30m:vwap_z_60_-0.6_0.4` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.65%) | +1615.95 (+16.16%) | 98.0% | 13.84% | 1.17x | -1.58% | 3.11% | 1,590 (100.0%) |
| `beta_482_tf15m_supertrend_10_3_inv_step_0_2_3_5_2_0_0_1_2_0_net` | `tf15m:supertrend_10_3` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.44%) | +1813.02 (+18.13%) | 96.7% | 12.23% | 1.48x | +2.06% | 1.72% | 1,602 (100.0%) |
| `beta_483_tf30m_rsi_reversion_14_40_60_atr_60_4_5_0_1_1_5_net_fix` | `tf30m:rsi_reversion_14_40_60` | `atr_60_4.5_0.1_1.5` (0.53%) | +1336.21 (+13.36%) | 100.0% | 13.58% | 0.98x | -3.02% | 3.54% | 2,571 (100.0%) |
| `beta_484_tf5m_ema_13_55_logret_60_3_8_0_1_1_2_net_dyn_size_usd_7` | `tf5m:ema_13_55` | `logret_60_3.8_0.1_1.2` (0.27%) | +3140.57 (+31.41%) | 90.8% | 19.28% | 1.63x | +2.38% | 3.32% | 4,097 (100.0%) |
| `beta_485_tf5m_hurst_vr_4_48_1_15_asym_vol_45_2_4_5_0_0_2_1_4_net` | `tf5m:hurst_vr_4_48_1.15` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.28%) | +3452.90 (+34.53%) | 62.8% | 28.83% | 1.20x | -6.72% | 10.00% | 6,540 (100.0%) |
| `beta_486_tf30m_choppiness_grid_28_54_parkinson_45_3_5_0_1_1_4_ne` | `tf30m:choppiness_grid_28_54` | `parkinson_45_3.5_0.1_1.4` (0.25%) | +3094.27 (+30.94%) | 53.6% | 34.88% | 0.89x | -15.14% | 7.63% | 2,719 (100.0%) |
| `beta_487_tf15m_ha_fixed_1_5_net_fixed_3_0_size_prog_0_01_0_05` | `tf15m:ha` | `fixed_1.5` (1.50%) | +1987.63 (+19.88%) | 94.8% | 12.22% | 1.63x | +3.49% | 2.36% | 685 (100.0%) |
| `beta_488_tf5m_asym_skew_32_0_25_inv_convex_0_3_3_2_4_5_0_3_2_0_n` | `tf5m:asym_skew_32_0.25` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.84%) | +3770.20 (+37.70%) | 83.0% | 26.89% | 1.40x | -0.59% | 8.70% | 1,784 (100.0%) |
| `beta_489_tf15m_thermo_grid_36_6_0_82_atr_45_3_2_0_1_1_2_net_deca` | `tf15m:thermo_grid_36_6_0.82` | `atr_45_3.2_0.1_1.2` (0.32%) | +3605.43 (+36.05%) | 39.9% | 40.43% | 0.89x | -17.97% | 13.67% | 2,347 (100.0%) |
| `beta_490_tf30m_mtf_brake_10_30_8_inv_step_0_1_3_0_1_6_0_1_1_5_ne` | `tf30m:mtf_brake_10_30_8` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.39%) | +3037.14 (+30.37%) | 82.3% | 31.57% | 0.96x | -8.69% | 6.26% | 3,095 (100.0%) |
| `beta_491_tf15m_squeeze_pulse_20_2_0_1_5_ewma_logret_30_3_5_1_6_0` | `tf15m:squeeze_pulse_20_2.0_1.5` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.45%) | +3626.30 (+36.26%) | 39.9% | 37.59% | 0.96x | -13.76% | 13.22% | 1,058 (100.0%) |
| `beta_492_tf5m_kalman_er_45_0_50_parkinson_60_4_2_0_1_1_8_net_dyn` | `tf5m:kalman_er_45_0.50` | `parkinson_60_4.2_0.1_1.8` (0.32%) | +3153.18 (+31.53%) | 25.5% | 45.77% | 0.69x | -26.90% | 26.73% | 2,957 (100.0%) |
| `beta_493_tf30m_amihud_abs_45_0_30_logret_90_4_8_0_1_1_6_net_fixe` | `tf30m:amihud_abs_45_0.30` | `logret_90_4.8_0.1_1.6` (0.37%) | +2717.87 (+27.18%) | 90.2% | 21.21% | 1.28x | -2.22% | 6.22% | 3,431 (100.0%) |
| `beta_494_tf5m_hawkes_flow_36_0_88_1_3_asym_vol_60_2_8_5_5_0_2_1` | `tf5m:hawkes_flow_36_0.88_1.3` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.28%) | +3551.38 (+35.51%) | 75.8% | 25.70% | 1.38x | -0.82% | 8.05% | 4,153 (100.0%) |
| `beta_495_tf15m_kinematic_brake_30_0_20_fixed_0_1_net_fixed_0_6_s` | `tf15m:kinematic_brake_30_0.20` | `fixed_0.1` (0.10%) | +1896.35 (+18.96%) | 22.9% | 12.30% | 1.54x | +7.99% | 3.50% | 341 (100.0%) |
| `beta_496_tf30m_reynolds_lam_30_0_45_fixed_1_0_net_fixed_4_0_size` | `tf30m:reynolds_lam_30_0.45` | `fixed_1.0` (1.00%) | +2696.25 (+26.96%) | 40.5% | 17.41% | 1.55x | +6.08% | 3.11% | 375 (100.0%) |
| `beta_497_tf5m_sweep_rev_45_fixed_0_3_net_fixed_0_8_size_fixed_0` | `tf5m:sweep_rev_45` | `fixed_0.3` (0.30%) | +708.05 (+7.08%) | 11.8% | 7.71% | 0.92x | +2.93% | 0.82% | 143 (100.0%) |
| `beta_498_tf30m_ema_20_50_fixed_0_6_net_fixed_2_5_size_usddd_60_0` | `tf30m:ema_20_50` | `fixed_0.6` (0.60%) | +1620.63 (+16.21%) | 77.8% | 10.15% | 1.60x | +5.20% | 2.42% | 640 (100.0%) |
| `beta_499_tf15m_spring_hooke_60_0_7_0_5_inv_step_0_2_3_5_2_0_0_1` | `tf15m:spring_hooke_60_-0.7_0.5` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.57%) | +3066.83 (+30.67%) | 88.9% | 21.31% | 1.44x | -1.75% | 4.38% | 2,380 (100.0%) |
| `beta_500_tf30m_rsi_trend_21_50_50_atr_60_4_5_0_1_1_5_net_fixed_1` | `tf30m:rsi_trend_21_50_50` | `atr_60_4.5_0.1_1.5` (0.43%) | +2484.62 (+24.85%) | 98.7% | 12.79% | 1.94x | +5.87% | 2.06% | 1,254 (100.0%) |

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
