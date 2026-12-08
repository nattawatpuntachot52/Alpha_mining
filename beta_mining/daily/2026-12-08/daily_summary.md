# Alpha_mining — Beta Mining Daily Summary (2026-12-08)

- **Generated (UTC):** `2026-12-08T11:09:06Z`
- **Batch Models Tested Today:** `46` | **Cumulative Total Trials (`N_trials`):** `476`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-12-08 — 46 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_431_tf15m_spring_hooke_60_0_7_0_5_ewma_logret_30_3_5_1_6_0` | `tf15m:spring_hooke_60_-0.7_0.5` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.43%) | +1342.18 (+13.42%) | 100.0% | 13.94% | 0.96x | +3.39% | 2.05% | 2,606 (100.0%) |
| `beta_432_tf5m_vwap_z_90_0_8_0_5_fixed_0_3_net_fixed_0_8_size_usd` | `tf5m:vwap_z_90_-0.8_0.5` | `fixed_0.3` (0.30%) | +1651.68 (+16.52%) | 100.0% | 15.94% | 1.04x | +4.88% | 2.53% | 4,316 (100.0%) |
| `beta_433_tf30m_supertrend_10_3_atr_60_4_5_0_1_1_5_net_fixed_1_2` | `tf30m:supertrend_10_3` | `atr_60_4.5_0.1_1.5` (0.56%) | +1129.51 (+11.30%) | 99.1% | 11.27% | 1.00x | +3.38% | 2.11% | 895 (100.0%) |
| `beta_434_tf5m_rsi_trend_21_50_50_inv_convex_0_2_2_8_4_0_0_2_1_8` | `tf5m:rsi_trend_21_50_50` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.38%) | +1648.19 (+16.48%) | 100.0% | 15.63% | 1.05x | +3.50% | 4.61% | 1,966 (100.0%) |
| `beta_435_tf15m_rsi_reversion_14_40_60_inv_step_0_2_3_5_2_0_0_1_2` | `tf15m:rsi_reversion_14_40_60` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.51%) | +1426.17 (+14.26%) | 100.0% | 18.35% | 0.78x | +0.55% | 4.25% | 2,682 (100.0%) |
| `beta_436_tf30m_ha_parkinson_60_4_2_0_1_1_8_net_fixed_2_0_size_eq` | `tf30m:ha` | `parkinson_60_4.2_0.1_1.8` (0.31%) | +2585.43 (+25.85%) | 60.5% | 30.71% | 0.84x | -2.42% | 9.35% | 1,603 (100.0%) |
| `beta_437_tf5m_ema_20_50_asym_vol_45_2_4_5_0_0_2_1_4_net_decay_1` | `tf5m:ema_20_50` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.24%) | +2723.76 (+27.24%) | 73.4% | 27.23% | 1.00x | +2.76% | 6.34% | 2,086 (100.0%) |
| `beta_438_tf15m_spring_hooke_45_0_5_0_6_inv_step_0_2_3_5_2_0_0_1` | `tf15m:spring_hooke_45_-0.5_0.6` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.45%) | +1491.67 (+14.92%) | 100.0% | 16.39% | 0.91x | +2.09% | 2.19% | 2,432 (100.0%) |
| `beta_439_tf5m_vwap_z_60_0_6_0_4_fixed_0_1_net_fixed_0_4_size_usd` | `tf5m:vwap_z_60_-0.6_0.4` | `fixed_0.1` (0.10%) | +2407.61 (+24.08%) | 83.5% | 23.55% | 1.02x | +4.45% | 7.61% | 7,553 (100.0%) |
| `beta_440_tf30m_rsi_reversion_14_40_60_ewma_logret_60_4_8_1_8_0_1` | `tf30m:rsi_reversion_14_40_60` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.65%) | +1247.37 (+12.47%) | 100.0% | 14.75% | 0.85x | +2.16% | 4.07% | 1,519 (100.0%) |
| `beta_441_tf15m_rsi_trend_28_50_50_atr_60_4_5_0_1_1_5_net_decay_1` | `tf15m:rsi_trend_28_50_50` | `atr_60_4.5_0.1_1.5` (0.43%) | +1870.05 (+18.70%) | 100.0% | 11.19% | 1.67x | +9.52% | 1.00% | 1,109 (100.0%) |
| `beta_442_tf30m_ha_inv_convex_0_2_2_8_4_0_0_2_1_8_net_fixed_1_0_s` | `tf30m:ha` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.45%) | +1928.24 (+19.28%) | 100.0% | 18.10% | 1.07x | +3.86% | 6.19% | 2,595 (100.0%) |
| `beta_443_tf5m_supertrend_10_3_asym_vol_45_2_4_5_0_0_2_1_4_net_de` | `tf5m:supertrend_10_3` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.24%) | +1761.06 (+17.61%) | 100.0% | 19.64% | 0.90x | +2.09% | 4.37% | 3,741 (100.0%) |
| `beta_444_tf5m_ema_20_50_logret_60_3_8_0_1_1_2_net_dyn_size_usd_7` | `tf5m:ema_20_50` | `logret_60_3.8_0.1_1.2` (0.28%) | +2388.08 (+23.88%) | 90.8% | 20.04% | 1.19x | +6.53% | 4.26% | 2,928 (100.0%) |
| `beta_445_tf15m_mtf_brake_10_30_8_parkinson_60_4_2_0_1_1_8_net_fi` | `tf15m:mtf_brake_10_30_8` | `parkinson_60_4.2_0.1_1.8` (0.28%) | +2410.44 (+24.10%) | 81.7% | 32.71% | 0.74x | -6.44% | 4.81% | 2,896 (100.0%) |
| `beta_446_tf30m_asym_skew_48_0_20_fixed_1_0_net_fixed_4_0_size_pr` | `tf30m:asym_skew_48_0.20` | `fixed_1.0` (1.00%) | +2158.56 (+21.59%) | 68.8% | 18.26% | 1.18x | +10.53% | 1.66% | 334 (100.0%) |
| `beta_447_tf15m_hurst_vr_4_48_1_15_ewma_logret_30_3_5_1_6_0_1_1_4` | `tf15m:hurst_vr_4_48_1.15` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.40%) | +2462.35 (+24.62%) | 59.6% | 33.49% | 0.74x | -7.06% | 9.63% | 2,474 (100.0%) |
| `beta_448_tf5m_sweep_rev_30_inv_convex_0_3_3_2_4_5_0_3_2_0_net_de` | `tf5m:sweep_rev_30` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.43%) | +695.98 (+6.96%) | 10.1% | 5.44% | 1.28x | +3.08% | 2.06% | 81 (100.0%) |
| `beta_449_tf30m_thermo_grid_48_6_0_78_atr_45_3_2_0_1_1_2_net_fixe` | `tf30m:thermo_grid_48_6_0.78` | `atr_45_3.2_0.1_1.2` (0.35%) | +2495.20 (+24.95%) | 45.0% | 36.94% | 0.68x | -9.37% | 10.78% | 1,319 (100.0%) |
| `beta_450_tf15m_hawkes_flow_24_0_85_1_4_inv_step_0_1_3_0_1_6_0_1` | `tf15m:hawkes_flow_24_0.85_1.4` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.42%) | +2829.84 (+28.30%) | 45.0% | 40.75% | 0.69x | -11.49% | 14.03% | 989 (100.0%) |
| `beta_451_tf5m_choppiness_grid_28_54_logret_90_4_8_0_1_1_6_net_dy` | `tf5m:choppiness_grid_28_54` | `logret_90_4.8_0.1_1.6` (0.38%) | +2978.16 (+29.78%) | 33.0% | 38.56% | 0.77x | -8.42% | 22.02% | 2,736 (100.0%) |
| `beta_452_tf30m_squeeze_pulse_30_2_0_1_4_asym_vol_60_2_8_5_5_0_2` | `tf30m:squeeze_pulse_30_2.0_1.4` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.30%) | +2150.40 (+21.50%) | 100.0% | 23.32% | 0.92x | +2.92% | 3.36% | 1,901 (100.0%) |
| `beta_453_tf15m_amihud_abs_30_0_35_parkinson_45_3_5_0_1_1_4_net_d` | `tf15m:amihud_abs_30_0.35` | `parkinson_45_3.5_0.1_1.4` (0.24%) | +2125.30 (+21.25%) | 86.2% | 22.58% | 0.94x | +2.63% | 6.23% | 5,541 (100.0%) |
| `beta_454_tf5m_kalman_er_30_0_55_fixed_2_0_net_fixed_3_0_size_usd` | `tf5m:kalman_er_30_0.55` | `fixed_2.0` (2.00%) | +1099.37 (+10.99%) | 98.2% | 8.14% | 1.35x | +5.12% | 1.99% | 642 (100.0%) |
| `beta_455_tf5m_rsi_trend_28_50_50_inv_convex_0_2_2_8_4_0_0_2_1_8` | `tf5m:rsi_trend_28_50_50` | `inv_convex_0.2_2.8_4.0_0.2_1.8` (0.34%) | +1400.08 (+14.00%) | 100.0% | 14.04% | 1.00x | +3.08% | 2.34% | 1,854 (100.0%) |
| `beta_456_tf15m_spring_hooke_60_0_7_0_5_fixed_2_0_net_fixed_4_0_s` | `tf15m:spring_hooke_60_-0.7_0.5` | `fixed_2.0` (2.00%) | +970.03 (+9.70%) | 93.6% | 7.34% | 1.32x | +4.26% | 2.19% | 467 (100.0%) |
| `beta_457_tf30m_vwap_z_60_0_6_0_4_ewma_logret_60_4_8_1_8_0_1_1_8` | `tf30m:vwap_z_60_-0.6_0.4` | `ewma_logret_60_4.8_1.8_0.1_1.8` (0.66%) | +1180.14 (+11.80%) | 98.2% | 14.37% | 0.82x | +0.85% | 3.11% | 1,136 (100.0%) |
| `beta_458_tf15m_supertrend_10_3_inv_step_0_2_3_5_2_0_0_1_2_0_net` | `tf15m:supertrend_10_3` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.45%) | +1418.78 (+14.19%) | 97.2% | 12.65% | 1.12x | +3.60% | 1.72% | 1,211 (100.0%) |
| `beta_459_tf30m_rsi_reversion_14_40_60_atr_60_4_5_0_1_1_5_net_fix` | `tf30m:rsi_reversion_14_40_60` | `atr_60_4.5_0.1_1.5` (0.54%) | +943.13 (+9.43%) | 100.0% | 14.06% | 0.67x | -0.32% | 3.54% | 1,860 (100.0%) |
| `beta_460_tf5m_ema_13_55_logret_60_3_8_0_1_1_2_net_dyn_size_usd_7` | `tf5m:ema_13_55` | `logret_60_3.8_0.1_1.2` (0.28%) | +2335.52 (+23.36%) | 89.9% | 20.61% | 1.13x | +5.38% | 3.32% | 2,936 (100.0%) |
| `beta_461_tf5m_hurst_vr_4_48_1_15_asym_vol_45_2_4_5_0_0_2_1_4_net` | `tf5m:hurst_vr_4_48_1.15` | `asym_vol_45_2.4_5.0_0.2_1.4` (0.29%) | +2367.76 (+23.68%) | 57.8% | 30.47% | 0.78x | -4.25% | 10.00% | 4,640 (100.0%) |
| `beta_462_tf30m_choppiness_grid_28_54_parkinson_45_3_5_0_1_1_4_ne` | `tf30m:choppiness_grid_28_54` | `parkinson_45_3.5_0.1_1.4` (0.26%) | +2232.69 (+22.33%) | 56.9% | 37.33% | 0.60x | -11.85% | 7.63% | 2,136 (100.0%) |
| `beta_463_tf15m_ha_fixed_1_5_net_fixed_3_0_size_prog_0_01_0_05` | `tf15m:ha` | `fixed_1.5` (1.50%) | +1458.18 (+14.58%) | 95.4% | 12.76% | 1.14x | +4.45% | 2.36% | 502 (100.0%) |
| `beta_464_tf5m_asym_skew_32_0_25_inv_convex_0_3_3_2_4_5_0_3_2_0_n` | `tf5m:asym_skew_32_0.25` | `inv_convex_0.3_3.2_4.5_0.3_2.0` (0.87%) | +2597.53 (+25.98%) | 78.9% | 29.52% | 0.88x | -0.41% | 8.70% | 1,239 (100.0%) |
| `beta_465_tf15m_thermo_grid_36_6_0_82_atr_45_3_2_0_1_1_2_net_deca` | `tf15m:thermo_grid_36_6_0.82` | `atr_45_3.2_0.1_1.2` (0.34%) | +2416.50 (+24.16%) | 33.9% | 44.30% | 0.55x | -17.95% | 13.67% | 1,548 (100.0%) |
| `beta_466_tf30m_mtf_brake_10_30_8_inv_step_0_1_3_0_1_6_0_1_1_5_ne` | `tf30m:mtf_brake_10_30_8` | `inv_step_0.1_3.0_1.6_0.1_1.5` (0.38%) | +2411.43 (+24.11%) | 85.3% | 29.03% | 0.83x | -3.04% | 6.26% | 2,514 (100.0%) |
| `beta_467_tf15m_squeeze_pulse_20_2_0_1_5_ewma_logret_30_3_5_1_6_0` | `tf15m:squeeze_pulse_20_2.0_1.5` | `ewma_logret_30_3.5_1.6_0.1_1.4` (0.47%) | +2746.88 (+27.47%) | 37.6% | 40.14% | 0.68x | -10.65% | 13.22% | 751 (100.0%) |
| `beta_468_tf5m_kalman_er_45_0_50_parkinson_60_4_2_0_1_1_8_net_dyn` | `tf5m:kalman_er_45_0.50` | `parkinson_60_4.2_0.1_1.8` (0.33%) | +3231.87 (+32.32%) | 29.4% | 45.41% | 0.71x | -14.21% | 26.73% | 2,970 (100.0%) |
| `beta_469_tf30m_amihud_abs_45_0_30_logret_90_4_8_0_1_1_6_net_fixe` | `tf30m:amihud_abs_45_0.30` | `logret_90_4.8_0.1_1.6` (0.37%) | +1958.64 (+19.59%) | 89.0% | 22.61% | 0.87x | +1.76% | 6.22% | 2,464 (100.0%) |
| `beta_470_tf5m_hawkes_flow_36_0_88_1_3_asym_vol_60_2_8_5_5_0_2_1` | `tf5m:hawkes_flow_36_0.88_1.3` | `asym_vol_60_2.8_5.5_0.2_1.6` (0.29%) | +2444.62 (+24.45%) | 73.4% | 28.11% | 0.87x | +0.02% | 8.05% | 2,861 (100.0%) |
| `beta_471_tf15m_kinematic_brake_30_0_20_fixed_0_1_net_fixed_0_6_s` | `tf15m:kinematic_brake_30_0.20` | `fixed_0.1` (0.10%) | +1540.03 (+15.40%) | 24.8% | 11.64% | 1.32x | +9.22% | 3.50% | 256 (100.0%) |
| `beta_472_tf30m_reynolds_lam_30_0_45_fixed_1_0_net_fixed_4_0_size` | `tf30m:reynolds_lam_30_0.45` | `fixed_1.0` (1.00%) | +2104.17 (+21.04%) | 42.2% | 17.52% | 1.20x | +10.51% | 3.11% | 280 (100.0%) |
| `beta_473_tf5m_sweep_rev_45_fixed_0_3_net_fixed_0_8_size_fixed_0` | `tf5m:sweep_rev_45` | `fixed_0.3` (0.30%) | +566.15 (+5.66%) | 12.8% | 5.02% | 1.13x | +2.73% | 0.82% | 107 (100.0%) |
| `beta_474_tf30m_ema_20_50_fixed_0_6_net_fixed_2_5_size_usddd_60_0` | `tf30m:ema_20_50` | `fixed_0.6` (0.60%) | +1252.04 (+12.52%) | 78.0% | 8.92% | 1.40x | +6.15% | 2.42% | 466 (100.0%) |
| `beta_475_tf15m_spring_hooke_60_0_7_0_5_inv_step_0_2_3_5_2_0_0_1` | `tf15m:spring_hooke_60_-0.7_0.5` | `inv_step_0.2_3.5_2.0_0.1_2.0` (0.55%) | +2334.82 (+23.35%) | 88.1% | 22.31% | 1.05x | +2.78% | 4.38% | 1,811 (100.0%) |
| `beta_476_tf30m_rsi_trend_21_50_50_atr_60_4_5_0_1_1_5_net_fixed_1` | `tf30m:rsi_trend_21_50_50` | `atr_60_4.5_0.1_1.5` (0.43%) | +1914.75 (+19.15%) | 99.1% | 13.36% | 1.43x | +7.42% | 2.06% | 924 (100.0%) |

## 2. Cumulative Top-9 Ranking Board (Cashflow สูงสุด → DD ต่ำสุด)

| Rank | Model ID | Trial # | Batch Date | Realized Cashflow | Max DD (%) | CF / DD | MTM Return | Liquidated? |
|---:|---|---:|---|---:|---:|---:|---:|---|
| **#1** | `beta_119_pure_grid_fixed_1_0_net_fixed_5_0_size_usd_85` | #119 | `2026-11-29` | **+3749.09** | 22.86% | 1.64x | +4.72% | NO |
| **#2** | `beta_117_pure_grid_fixed_1_0_net_fixed_3_0_size_usd_85` | #117 | `2026-11-29` | **+3715.16** | 22.53% | 1.65x | +4.43% | NO |
| **#3** | `beta_118_pure_grid_fixed_1_0_net_fixed_4_0_size_usd_85` | #118 | `2026-11-29` | **+3704.80** | 23.15% | 1.60x | +3.83% | NO |
| **#4** | `beta_116_pure_grid_fixed_1_0_net_fixed_2_0_size_usd_85` | #116 | `2026-11-29` | **+3703.51** | 22.28% | 1.66x | +4.34% | NO |
| **#5** | `beta_212_tf5m_reynolds_lam_30_0_45_fixed_0_40_net_fixed_1_0_size` | #212 | `2026-12-02` | **+3492.80** | 20.55% | 1.70x | +19.33% | NO |
| **#6** | `beta_214_tf15m_asym_skew_32_0_25_atr_60_4_5_0_1_1_5_net_fixed_1` | #214 | `2026-12-02` | **+3487.27** | 25.23% | 1.38x | +11.11% | NO |
| **#7** | `beta_174_pure_grid_fixed_0_35_net_fixed_0_8_size_fixed_0_01` | #174 | `2026-12-01` | **+3403.67** | 27.74% | 1.23x | +7.13% | NO |
| **#8** | `beta_160_kalman_er_45_0_50_fixed_0_50_net_fixed_1_0_size_fixed_0` | #160 | `2026-12-01` | **+3399.53** | 28.14% | 1.21x | +6.63% | NO |
| **#9** | `beta_156_supertrend_14_4_fixed_0_60_net_fixed_1_5_size_usd_85` | #156 | `2026-12-01` | **+3353.27** | 21.41% | 1.57x | +15.90% | NO |

### โมเดลที่ไม่ผ่าน Hard Gate (Disqualified)

- `beta_123_pure_grid_fixed_1_0_net_fixed_5_0_size_prog_0_015_0_055`: Cashflow `+4312.72`, Max DD `25.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_122_pure_grid_fixed_1_0_net_fixed_4_0_size_prog_0_015_0_055`: Cashflow `+4234.06`, Max DD `25.58%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_288_tf5m_rsi_trend_21_50_50_fixed_0_1_net_fixed_0_4_size_fi`: Cashflow `+4182.55`, Max DD `40.28%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_121_pure_grid_fixed_1_0_net_fixed_3_0_size_prog_0_015_0_055`: Cashflow `+4166.89`, Max DD `25.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_120_pure_grid_fixed_1_0_net_fixed_2_0_size_prog_0_015_0_055`: Cashflow `+4131.20`, Max DD `25.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_136_pure_grid_fixed_0_80_net_fixed_3_0_size_usd_85`: Cashflow `+3944.91`, Max DD `25.33%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_138_pure_grid_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3939.53`, Max DD `28.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_134_vwap_z_60_0_6_0_4_fixed_1_0_net_fixed_3_0_size_prog_0_0`: Cashflow `+3884.36`, Max DD `25.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_115_pure_grid_fixed_1_0_net_fixed_5_0_size_fixed_0_03`: Cashflow `+3818.70`, Max DD `27.74%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_159_kalman_er_45_0_50_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3780.81`, Max DD `28.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_133_kalman_er_30_0_55_fixed_0_80_net_fixed_2_5_size_usd_85`: Cashflow `+3774.95`, Max DD `25.61%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_141_kalman_er_30_0_55_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3773.46`, Max DD `28.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_113_pure_grid_fixed_1_0_net_fixed_3_0_size_fixed_0_03`: Cashflow `+3763.57`, Max DD `27.65%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_112_pure_grid_fixed_1_0_net_fixed_2_0_size_fixed_0_03`: Cashflow `+3761.39`, Max DD `27.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_114_pure_grid_fixed_1_0_net_fixed_4_0_size_fixed_0_03`: Cashflow `+3756.29`, Max DD `28.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_216_tf30m_hawkes_flow_24_0_85_1_4_parkinson_60_4_2_0_1_1_8`: Cashflow `+3737.81`, Max DD `34.11%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_259_tf15m_reynolds_lam_30_0_45_logret_60_3_8_0_1_1_2_net_fi`: Cashflow `+3645.41`, Max DD `35.96%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_139_pure_grid_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+3618.17`, Max DD `27.77%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_144_vwap_z_60_0_6_0_4_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3600.76`, Max DD `29.03%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_162_vwap_z_90_0_8_0_5_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+3574.57`, Max DD `29.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_232_tf30m_kalman_er_30_0_55_inv_step_0_1_3_0_1_6_0_1_1_5_ne`: Cashflow `+3574.37`, Max DD `42.04%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_354_tf5m_ha_fixed_0_2_net_fixed_0_5_size_fixed_0_05`: Cashflow `+3537.56`, Max DD `44.02%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_250_tf5m_reynolds_lam_30_0_45_parkinson_60_4_2_0_1_1_8_net`: Cashflow `+3431.05`, Max DD `38.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_408_tf5m_hawkes_flow_36_0_88_1_3_asym_vol_60_2_8_5_5_0_2_1`: Cashflow `+3369.77`, Max DD `41.54%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_213_tf5m_thermo_grid_36_6_0_82_fixed_0_1_net_fixed_0_4_size`: Cashflow `+3363.42`, Max DD `36.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_215_tf30m_squeeze_pulse_20_2_0_1_5_logret_60_3_8_0_1_1_2_ne`: Cashflow `+3362.49`, Max DD `40.49%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_308_tf5m_squeeze_pulse_20_2_0_1_5_fixed_0_2_net_fixed_0_5_s`: Cashflow `+3346.37`, Max DD `37.21%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_078_rsi_reversion_5_30_70`: Cashflow `+3324.87`, Max DD `33.24%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_235_tf5m_squeeze_pulse_20_2_0_1_5_inv_step_0_1_3_0_1_6_0_1`: Cashflow `+3318.68`, Max DD `38.46%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_367_tf15m_ema_20_50_atr_45_3_2_0_1_1_2_net_fixed_0_8_size_f`: Cashflow `+3313.19`, Max DD `40.20%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_350_tf5m_kinematic_brake_30_0_20_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+3308.64`, Max DD `33.46%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_161_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3305.72`, Max DD `30.22%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_348_tf30m_kalman_er_30_0_55_parkinson_45_3_5_0_1_1_4_net_fi`: Cashflow `+3284.37`, Max DD `40.75%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_262_tf5m_hawkes_flow_24_0_85_1_4_fixed_0_1_net_fixed_0_4_si`: Cashflow `+3283.44`, Max DD `41.49%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_140_pure_grid_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+3272.04`, Max DD `30.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_079_rsi_reversion_14_45_55`: Cashflow `+3270.53`, Max DD `33.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_076_rsi_reversion_9_35_65`: Cashflow `+3262.63`, Max DD `31.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_005_rsi_reversion_14_40_60`: Cashflow `+3247.39`, Max DD `32.76%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_468_tf5m_kalman_er_45_0_50_parkinson_60_4_2_0_1_1_8_net_dyn`: Cashflow `+3231.87`, Max DD `45.41%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_252_tf30m_hawkes_flow_24_0_85_1_4_ewma_logret_30_3_5_1_6_0`: Cashflow `+3210.22`, Max DD `41.29%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_143_kalman_er_30_0_55_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3207.74`, Max DD `30.83%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_323_tf15m_ema_20_50_parkinson_60_4_2_0_1_1_8_net_fixed_1_2`: Cashflow `+3168.35`, Max DD `40.71%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_077_rsi_reversion_9_40_60`: Cashflow `+3145.99`, Max DD `34.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_018_rsi_reversion_7_30_70`: Cashflow `+3137.62`, Max DD `31.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_001_ha_1m`: Cashflow `+3132.97`, Max DD `30.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_146_vwap_z_60_0_6_0_4_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3097.37`, Max DD `30.70%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_137_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_fix`: Cashflow `+3089.78`, Max DD `31.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_299_tf15m_reynolds_lam_30_0_45_fixed_0_1_net_fixed_0_6_size`: Cashflow `+3086.35`, Max DD `28.35%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_164_vwap_z_90_0_8_0_5_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3077.16`, Max DD `30.20%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_220_tf15m_kinematic_brake_20_0_25_logret_90_4_8_0_1_1_6_net`: Cashflow `+3076.72`, Max DD `21.45%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_019_rsi_reversion_21_40_60`: Cashflow `+3072.85`, Max DD `30.35%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_238_tf5m_kinematic_brake_30_0_20_atr_60_4_5_0_1_1_5_net_dyn`: Cashflow `+3069.30`, Max DD `34.53%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_387_tf5m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_ne`: Cashflow `+3025.52`, Max DD `40.74%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_319_tf15m_reynolds_lam_30_0_45_atr_60_4_5_0_1_1_5_net_fixed`: Cashflow `+3024.55`, Max DD `27.40%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_011_supertrend_7_2`: Cashflow `+3022.50`, Max DD `21.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_224_tf30m_asym_skew_32_0_25_parkinson_45_3_5_0_1_1_4_net_fi`: Cashflow `+2978.60`, Max DD `39.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_451_tf5m_choppiness_grid_28_54_logret_90_4_8_0_1_1_6_net_dy`: Cashflow `+2978.16`, Max DD `38.56%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_297_tf15m_kinematic_brake_30_0_20_parkinson_45_3_5_0_1_1_4`: Cashflow `+2963.52`, Max DD `31.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_046_supertrend_5_2`: Cashflow `+2960.66`, Max DD `21.76%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_037_ema_5_13`: Cashflow `+2955.13`, Max DD `21.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_036_ema_3_8`: Cashflow `+2949.75`, Max DD `25.79%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_055_supertrend_20_2`: Cashflow `+2946.19`, Max DD `25.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_013_supertrend_10_2`: Cashflow `+2937.91`, Max DD `24.97%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_221_tf30m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+2934.03`, Max DD `28.27%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_225_tf5m_squeeze_pulse_20_2_0_1_5_logret_90_4_8_0_1_1_6_net`: Cashflow `+2921.15`, Max DD `29.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_343_tf5m_asym_skew_32_0_25_inv_step_0_2_3_5_2_0_0_1_2_0_net`: Cashflow `+2913.01`, Max DD `37.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_024_rsi_trend_7_45_55`: Cashflow `+2897.12`, Max DD `22.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_017_rsi_reversion_14_35_65`: Cashflow `+2895.34`, Max DD `30.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_228_tf5m_reynolds_lam_30_0_45_atr_45_3_2_0_1_1_2_net_dyn_si`: Cashflow `+2877.72`, Max DD `25.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_072_rsi_reversion_9_30_70`: Cashflow `+2875.14`, Max DD `30.77%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_006_ema_5_15`: Cashflow `+2868.13`, Max DD `21.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_381_tf15m_asym_skew_32_0_25_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+2865.64`, Max DD `29.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_318_tf5m_squeeze_pulse_20_2_0_1_5_parkinson_45_3_5_0_1_1_4`: Cashflow `+2842.23`, Max DD `28.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_236_tf15m_hawkes_flow_24_0_85_1_4_parkinson_45_3_5_0_1_1_4`: Cashflow `+2831.83`, Max DD `40.89%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_450_tf15m_hawkes_flow_24_0_85_1_4_inv_step_0_1_3_0_1_6_0_1`: Cashflow `+2829.84`, Max DD `40.75%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_048_supertrend_12_2_5`: Cashflow `+2817.51`, Max DD `23.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_239_tf15m_reynolds_lam_30_0_45_fixed_0_4_net_fixed_1_5_size`: Cashflow `+2815.41`, Max DD `31.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_397_tf5m_ha_fixed_0_1_net_fixed_0_4_size_eqpct_0_50_0_01_0`: Cashflow `+2803.48`, Max DD `40.32%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_014_supertrend_14_2_5`: Cashflow `+2795.97`, Max DD `24.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_385_tf30m_thermo_grid_36_6_0_82_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+2777.14`, Max DD `40.98%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_355_tf5m_asym_skew_32_0_25_fixed_0_6_net_fixed_1_2_size_fix`: Cashflow `+2776.79`, Max DD `29.76%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_219_tf5m_kalman_er_45_0_50_fixed_0_3_net_fixed_0_8_size_fix`: Cashflow `+2772.37`, Max DD `47.89%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_290_tf15m_reynolds_lam_30_0_45_ewma_logret_60_4_8_1_8_0_1_1`: Cashflow `+2771.88`, Max DD `24.63%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_226_tf30m_hawkes_flow_24_0_85_1_4_inv_step_0_2_3_5_2_0_0_1`: Cashflow `+2753.10`, Max DD `29.14%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_289_tf30m_thermo_grid_36_6_0_82_inv_step_0_2_3_5_2_0_0_1_2`: Cashflow `+2752.39`, Max DD `35.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_021_rsi_trend_14_50_50`: Cashflow `+2750.93`, Max DD `19.42%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_012_supertrend_7_3`: Cashflow `+2749.55`, Max DD `20.32%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_467_tf15m_squeeze_pulse_20_2_0_1_5_ewma_logret_30_3_5_1_6_0`: Cashflow `+2746.88`, Max DD `40.14%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_052_supertrend_50_3`: Cashflow `+2735.50`, Max DD `24.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_405_tf30m_choppiness_grid_20_50_inv_step_0_1_3_0_1_6_0_1_1`: Cashflow `+2724.67`, Max DD `38.91%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_274_tf15m_hawkes_flow_24_0_85_1_4_logret_90_4_8_0_1_1_6_net`: Cashflow `+2717.99`, Max DD `40.34%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_050_supertrend_30_3`: Cashflow `+2708.17`, Max DD `24.24%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_004_supertrend_10_3`: Cashflow `+2707.76`, Max DD `22.20%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_007_ema_8_21`: Cashflow `+2706.53`, Max DD `20.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_002_ema_9_21`: Cashflow `+2704.49`, Max DD `20.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_047_supertrend_5_3`: Cashflow `+2703.37`, Max DD `20.85%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_034_rsi_trend_14_40_60`: Cashflow `+2703.07`, Max DD `19.02%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_022_rsi_trend_14_45_55`: Cashflow `+2701.17`, Max DD `21.43%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_029_supertrend_20_3`: Cashflow `+2695.92`, Max DD `24.40%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_333_tf30m_squeeze_pulse_20_2_0_1_5_fixed_0_8_net_fixed_3_0`: Cashflow `+2693.67`, Max DD `34.82%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_407_tf15m_hurst_vr_4_48_1_15_atr_45_3_2_0_1_1_2_net_decay_1`: Cashflow `+2688.35`, Max DD `41.88%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_372_tf5m_rsi_reversion_14_40_60_fixed_0_6_net_fixed_1_2_siz`: Cashflow `+2677.27`, Max DD `28.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_247_tf5m_thermo_grid_36_6_0_82_fixed_0_4_net_fixed_1_0_size`: Cashflow `+2672.69`, Max DD `36.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_049_supertrend_12_3_5`: Cashflow `+2668.96`, Max DD `20.52%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_032_supertrend_14_4`: Cashflow `+2668.83`, Max DD `18.25%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_277_tf30m_reynolds_lam_30_0_45_fixed_0_5_net_fixed_2_0_size`: Cashflow `+2668.15`, Max DD `24.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_328_tf5m_asym_skew_32_0_25_ewma_logret_30_3_5_1_6_0_1_1_4_n`: Cashflow `+2659.81`, Max DD `36.17%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_003_ema_12_26`: Cashflow `+2652.05`, Max DD `19.82%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_015_supertrend_14_3`: Cashflow `+2647.64`, Max DD `22.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_278_tf15m_kalman_er_30_0_55_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+2643.57`, Max DD `30.33%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_020_rsi_reversion_21_35_65`: Cashflow `+2638.41`, Max DD `27.46%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_273_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_f`: Cashflow `+2627.06`, Max DD `33.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_041_ema_10_30`: Cashflow `+2621.70`, Max DD `19.52%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_406_tf5m_amihud_abs_30_0_35_inv_convex_0_3_3_2_4_5_0_3_2_0`: Cashflow `+2616.48`, Max DD `34.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_243_tf30m_kalman_er_30_0_55_logret_90_4_8_0_1_1_6_net_fixed`: Cashflow `+2607.55`, Max DD `43.21%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_038_ema_8_34`: Cashflow `+2607.05`, Max DD `18.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_335_tf5m_ema_13_55_logret_90_4_8_0_1_1_6_net_dyn_size_fixed`: Cashflow `+2595.90`, Max DD `38.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_023_rsi_trend_21_50_50`: Cashflow `+2594.29`, Max DD `18.22%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_258_tf30m_squeeze_pulse_20_2_0_1_5_ewma_logret_60_4_8_1_8_0`: Cashflow `+2589.02`, Max DD `39.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_436_tf30m_ha_parkinson_60_4_2_0_1_1_8_net_fixed_2_0_size_eq`: Cashflow `+2585.43`, Max DD `30.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_223_tf15m_thermo_grid_36_6_0_82_fixed_0_2_net_fixed_0_8_siz`: Cashflow `+2580.82`, Max DD `30.53%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_341_tf30m_hawkes_flow_24_0_85_1_4_atr_45_3_2_0_1_1_2_net_fi`: Cashflow `+2574.69`, Max DD `31.24%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_008_ema_13_34`: Cashflow `+2554.43`, Max DD `20.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_330_tf30m_reynolds_lam_30_0_45_parkinson_45_3_5_0_1_1_4_net`: Cashflow `+2553.61`, Max DD `31.20%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_051_supertrend_30_4`: Cashflow `+2550.30`, Max DD `23.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_267_tf5m_vwap_z_90_0_8_0_5_fixed_0_2_net_fixed_0_5_size_fix`: Cashflow `+2547.45`, Max DD `31.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_030_supertrend_20_4`: Cashflow `+2541.56`, Max DD `22.02%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_233_tf30m_thermo_grid_36_6_0_82_fixed_0_3_net_dyn_size_prog`: Cashflow `+2531.29`, Max DD `29.58%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_035_rsi_trend_21_45_55`: Cashflow `+2521.67`, Max DD `20.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_294_tf15m_asym_skew_32_0_25_ewma_logret_60_4_8_1_8_0_1_1_8`: Cashflow `+2521.42`, Max DD `27.15%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_053_supertrend_50_4`: Cashflow `+2514.41`, Max DD `26.06%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_254_tf15m_kalman_er_45_0_50_ewma_logret_60_4_8_1_8_0_1_1_8`: Cashflow `+2497.13`, Max DD `30.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_449_tf30m_thermo_grid_48_6_0_78_atr_45_3_2_0_1_1_2_net_fixe`: Cashflow `+2495.20`, Max DD `36.94%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_363_tf15m_asym_skew_48_0_20_atr_60_4_5_0_1_1_5_net_fixed_1`: Cashflow `+2488.82`, Max DD `33.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_409_tf15m_kalman_er_30_0_55_ewma_logret_60_4_8_1_8_0_1_1_8`: Cashflow `+2486.51`, Max DD `35.36%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_314_tf30m_rsi_reversion_14_40_60_fixed_1_0_net_fixed_4_0_si`: Cashflow `+2482.83`, Max DD `36.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_296_tf5m_hawkes_flow_24_0_85_1_4_logret_60_3_8_0_1_1_2_net`: Cashflow `+2480.31`, Max DD `29.32%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_370_tf15m_kinematic_brake_20_0_25_parkinson_45_3_5_0_1_1_4`: Cashflow `+2479.35`, Max DD `25.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_009_ema_20_50`: Cashflow `+2472.23`, Max DD `16.75%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_447_tf15m_hurst_vr_4_48_1_15_ewma_logret_30_3_5_1_6_0_1_1_4`: Cashflow `+2462.35`, Max DD `33.49%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_331_tf15m_kalman_er_45_0_50_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+2460.51`, Max DD `40.57%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_016_rsi_reversion_14_30_70`: Cashflow `+2460.50`, Max DD `26.59%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_386_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_d`: Cashflow `+2457.87`, Max DD `35.51%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_276_tf5m_kinematic_brake_20_0_25_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+2445.45`, Max DD `40.31%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_025_rsi_trend_28_50_50`: Cashflow `+2441.48`, Max DD `15.79%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_269_tf5m_rsi_reversion_14_40_60_fixed_0_6_net_fixed_1_2_siz`: Cashflow `+2438.65`, Max DD `27.51%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_265_tf30m_kalman_er_45_0_50_inv_step_0_1_3_0_1_6_0_1_1_5_ne`: Cashflow `+2436.99`, Max DD `39.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_054_supertrend_10_5`: Cashflow `+2430.87`, Max DD `19.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_039_ema_13_55`: Cashflow `+2421.26`, Max DD `17.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_026_ema_21_55`: Cashflow `+2417.63`, Max DD `17.63%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_465_tf15m_thermo_grid_36_6_0_82_atr_45_3_2_0_1_1_2_net_deca`: Cashflow `+2416.50`, Max DD `44.30%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_031_ema_15_60`: Cashflow `+2395.83`, Max DD `17.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_384_tf5m_ha_asym_vol_60_2_8_5_5_0_2_1_6_net_decay_1_2_0_25`: Cashflow `+2385.16`, Max DD `39.03%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_356_tf15m_squeeze_pulse_20_2_0_1_5_atr_45_3_2_0_1_1_2_net_f`: Cashflow `+2383.98`, Max DD `35.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_366_tf5m_spring_hooke_45_0_5_0_6_fixed_0_2_net_fixed_0_5_si`: Cashflow `+2379.93`, Max DD `37.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_461_tf5m_hurst_vr_4_48_1_15_asym_vol_45_2_4_5_0_0_2_1_4_net`: Cashflow `+2367.76`, Max DD `30.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_010_ema_30_90`: Cashflow `+2357.73`, Max DD `16.72%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_358_tf5m_thermo_grid_36_6_0_82_logret_60_3_8_0_1_1_2_net_dy`: Cashflow `+2330.02`, Max DD `42.00%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_042_ema_25_75`: Cashflow `+2308.05`, Max DD `18.25%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_261_tf5m_spring_hooke_60_0_7_0_5_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+2300.62`, Max DD `28.36%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_378_tf5m_vwap_z_60_0_6_0_4_asym_vol_45_2_4_5_0_0_2_1_4_net`: Cashflow `+2298.23`, Max DD `30.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_027_ema_50_100`: Cashflow `+2294.17`, Max DD `17.15%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_389_tf5m_kalman_er_45_0_50_logret_90_4_8_0_1_1_6_net_dyn_si`: Cashflow `+2288.97`, Max DD `29.03%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_304_tf5m_kalman_er_45_0_50_ewma_logret_30_3_5_1_6_0_1_1_4_n`: Cashflow `+2276.50`, Max DD `40.07%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_040_ema_21_89`: Cashflow `+2247.11`, Max DD `17.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_043_ema_40_120`: Cashflow `+2242.51`, Max DD `16.37%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_462_tf30m_choppiness_grid_28_54_parkinson_45_3_5_0_1_1_4_ne`: Cashflow `+2232.69`, Max DD `37.33%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_300_tf5m_spring_hooke_45_0_5_0_6_logret_90_4_8_0_1_1_6_net`: Cashflow `+2169.03`, Max DD `29.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_412_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size`: Cashflow `+2157.82`, Max DD `19.20%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_332_tf5m_rsi_reversion_14_40_60_atr_45_3_2_0_1_1_2_net_dyn`: Cashflow `+2133.53`, Max DD `32.74%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_242_tf5m_rsi_reversion_14_40_60_ewma_logret_30_3_5_1_6_0_1`: Cashflow `+2115.44`, Max DD `28.66%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_147_sweep_rev_30_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+2077.94`, Max DD `14.05%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_028_ema_50_200`: Cashflow `+2064.22`, Max DD `16.90%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_044_ema_60_180`: Cashflow `+2045.53`, Max DD `18.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_362_tf30m_reynolds_lam_30_0_45_inv_step_0_1_3_0_1_6_0_1_1_5`: Cashflow `+2010.60`, Max DD `34.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_165_sweep_rev_45_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+1965.58`, Max DD `12.75%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_414_tf5m_sweep_rev_45_fixed_0_2_net_fixed_0_5_size_prog_0_0`: Cashflow `+1849.25`, Max DD `13.03%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_033_rsi_reversion_14_25_75`: Cashflow `+1840.09`, Max DD `18.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_045_ema_100_300`: Cashflow `+1800.72`, Max DD `16.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_167_sweep_rev_45_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1786.90`, Max DD `11.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_149_sweep_rev_30_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1776.99`, Max DD `11.96%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_312_tf30m_reynolds_lam_45_0_40_logret_90_4_8_0_1_1_6_net_fi`: Cashflow `+1738.83`, Max DD `27.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_324_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1682.55`, Max DD `25.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_471_tf15m_kinematic_brake_30_0_20_fixed_0_1_net_fixed_0_6_s`: Cashflow `+1540.03`, Max DD `11.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_413_tf15m_kinematic_brake_20_0_25_fixed_1_0_net_fixed_3_0_s`: Cashflow `+1424.78`, Max DD `11.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_231_tf5m_kinematic_brake_20_0_25_fixed_1_5_net_fixed_2_5_si`: Cashflow `+1215.54`, Max DD `11.45%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_260_tf30m_kinematic_brake_30_0_20_inv_step_0_2_3_5_2_0_0_1`: Cashflow `+1208.02`, Max DD `9.66%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_338_tf30m_sweep_rev_30_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1155.42`, Max DD `13.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_135_sweep_rev_30_fixed_0_75_net_fixed_2_0_size_fixed_0_02`: Cashflow `+1059.93`, Max DD `9.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_298_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1037.13`, Max DD `15.53%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_391_tf30m_reynolds_lam_45_0_40_fixed_0_8_net_fixed_3_0_size`: Cashflow `+960.72`, Max DD `11.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_390_tf15m_kinematic_brake_20_0_25_fixed_2_0_net_fixed_4_0_s`: Cashflow `+801.13`, Max DD `6.77%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_148_sweep_rev_30_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+785.85`, Max DD `7.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_264_tf30m_sweep_rev_30_parkinson_60_4_2_0_1_1_8_net_fixed_2`: Cashflow `+758.71`, Max DD `9.13%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_166_sweep_rev_45_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+752.34`, Max DD `6.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_448_tf5m_sweep_rev_30_inv_convex_0_3_3_2_4_5_0_3_2_0_net_de`: Cashflow `+695.98`, Max DD `5.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_369_tf30m_sweep_rev_30_ewma_logret_30_3_5_1_6_0_1_1_4_net_f`: Cashflow `+681.00`, Max DD `6.39%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_352_tf30m_sweep_rev_45_fixed_1_2_net_fixed_4_0_size_eqpct_0`: Cashflow `+645.08`, Max DD `7.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_191_sweep_rev_30_fixed_0_40_net_fixed_1_0_size_usd_25_0_005`: Cashflow `+594.57`, Max DD `3.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_392_tf15m_sweep_rev_45_fixed_0_1_net_fixed_0_6_size_usddd_4`: Cashflow `+571.85`, Max DD `6.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_473_tf5m_sweep_rev_45_fixed_0_3_net_fixed_0_8_size_fixed_0`: Cashflow `+566.15`, Max DD `5.02%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_192_sweep_rev_30_fixed_0_35_net_fixed_0_8_size_fixed_0_01`: Cashflow `+538.42`, Max DD `4.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_281_tf15m_sweep_rev_30_parkinson_45_3_5_0_1_1_4_net_fixed_1`: Cashflow `+490.86`, Max DD `5.38%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
