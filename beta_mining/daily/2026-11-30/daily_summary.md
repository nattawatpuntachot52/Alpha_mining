# Alpha_mining — Beta Mining Daily Summary (2026-11-30)

- **Generated (UTC):** `2026-12-10T01:47:01Z`
- **Batch Models Tested Today:** `20` | **Cumulative Total Trials (`N_trials`):** `500`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-11-30 — 20 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_133_kalman_er_30_0_55_fixed_0_80_net_fixed_2_5_size_usd_85` | `kalman_er_30_0.55` | `fixed_0.80` (0.80%) | +4105.77 (+41.06%) | 69.3% | 24.98% | 1.64x | +4.12% | 8.59% | 1,780 (100.0%) |
| `beta_134_vwap_z_60_0_6_0_4_fixed_1_0_net_fixed_3_0_size_prog_0_0` | `vwap_z_60_-0.6_0.4` | `fixed_1.0` (1.00%) | +4052.83 (+40.53%) | 64.7% | 25.41% | 1.59x | +2.19% | 6.59% | 1,223 (100.0%) |
| `beta_135_sweep_rev_30_fixed_0_75_net_fixed_2_0_size_fixed_0_02` | `sweep_rev_30` | `fixed_0.75` (0.75%) | +1081.87 (+10.82%) | 3.9% | 7.04% | 1.54x | +4.17% | 1.60% | 45 (100.0%) |
| `beta_136_pure_grid_fixed_0_80_net_fixed_3_0_size_usd_85` | `pure_grid` | `fixed_0.80` (0.80%) | +4313.21 (+43.13%) | 68.0% | 24.65% | 1.75x | +5.99% | 9.33% | 1,711 (100.0%) |
| `beta_137_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_fix` | `kalman_er_45_0.50` | `atr_60_4.5_0.40_1.60` (0.56%) | +3312.64 (+33.13%) | 68.6% | 30.60% | 1.08x | -9.14% | 9.91% | 7,280 (100.0%) |
| `beta_138_pure_grid_fixed_0_60_net_fixed_1_5_size_usd_85` | `pure_grid` | `fixed_0.60` (0.60%) | +4354.87 (+43.55%) | 60.8% | 27.42% | 1.59x | +1.26% | 12.60% | 3,456 (100.0%) |
| `beta_139_pure_grid_fixed_0_50_net_fixed_1_0_size_fixed_0_015` | `pure_grid` | `fixed_0.50` (0.50%) | +3843.83 (+38.44%) | 70.6% | 27.30% | 1.41x | -1.44% | 8.24% | 8,030 (100.0%) |
| `beta_140_pure_grid_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85` | `pure_grid` | `atr_60_4.5_0.40_1.60` (0.60%) | +3626.55 (+36.27%) | 62.1% | 29.67% | 1.22x | -6.28% | 15.18% | 9,706 (100.0%) |
| `beta_141_kalman_er_30_0_55_fixed_0_60_net_fixed_1_5_size_usd_85` | `kalman_er_30_0.55` | `fixed_0.60` (0.60%) | +4170.19 (+41.70%) | 60.8% | 27.89% | 1.50x | -0.65% | 11.91% | 2,846 (100.0%) |
| `beta_142_kalman_er_30_0_55_fixed_0_50_net_fixed_1_0_size_fixed_0` | `kalman_er_30_0.55` | `fixed_0.50` (0.50%) | +3545.48 (+35.45%) | 73.2% | 28.13% | 1.26x | -4.32% | 7.88% | 5,995 (100.0%) |
| `beta_143_kalman_er_30_0_55_atr_60_4_5_0_40_1_60_net_dyn_size_usd` | `kalman_er_30_0.55` | `atr_60_4.5_0.40_1.60` (0.55%) | +3562.04 (+35.62%) | 62.1% | 29.85% | 1.19x | -6.83% | 15.19% | 6,589 (100.0%) |
| `beta_144_vwap_z_60_0_6_0_4_fixed_0_60_net_fixed_1_5_size_usd_85` | `vwap_z_60_-0.6_0.4` | `fixed_0.60` (0.60%) | +3941.89 (+39.42%) | 61.4% | 28.16% | 1.40x | -2.61% | 11.89% | 2,862 (100.0%) |
| `beta_145_vwap_z_60_0_6_0_4_fixed_0_50_net_fixed_1_0_size_fixed_0` | `vwap_z_60_-0.6_0.4` | `fixed_0.50` (0.50%) | +3224.46 (+32.24%) | 77.1% | 27.50% | 1.17x | -5.18% | 7.51% | 6,098 (100.0%) |
| `beta_146_vwap_z_60_0_6_0_4_atr_60_4_5_0_40_1_60_net_dyn_size_usd` | `vwap_z_60_-0.6_0.4` | `atr_60_4.5_0.40_1.60` (0.51%) | +3421.10 (+34.21%) | 61.4% | 29.79% | 1.15x | -8.05% | 13.64% | 7,679 (100.0%) |
| `beta_147_sweep_rev_30_fixed_0_60_net_fixed_1_5_size_usd_85` | `sweep_rev_30` | `fixed_0.60` (0.60%) | +2169.11 (+21.69%) | 3.9% | 10.73% | 2.02x | +14.11% | 2.06% | 45 (100.0%) |
| `beta_148_sweep_rev_30_fixed_0_50_net_fixed_1_0_size_fixed_0_015` | `sweep_rev_30` | `fixed_0.50` (0.50%) | +805.22 (+8.05%) | 3.9% | 5.40% | 1.49x | +3.03% | 1.22% | 47 (100.0%) |
| `beta_149_sweep_rev_30_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85` | `sweep_rev_30` | `atr_60_4.5_0.40_1.60` (1.42%) | +1867.51 (+18.68%) | 4.6% | 8.69% | 2.15x | +11.74% | 2.06% | 46 (100.0%) |
| `beta_150_rsi_trend_28_50_50_fixed_0_60_net_fixed_1_5_size_usd_85` | `rsi_trend_28_50_50` | `fixed_0.60` (0.60%) | +3492.65 (+34.93%) | 87.6% | 21.26% | 1.64x | +6.24% | 4.55% | 1,766 (100.0%) |
| `beta_151_rsi_trend_28_50_50_fixed_0_50_net_fixed_1_0_size_fixed` | `rsi_trend_28_50_50` | `fixed_0.50` (0.50%) | +2164.39 (+21.64%) | 100.0% | 15.26% | 1.42x | +1.38% | 3.23% | 2,863 (100.0%) |
| `beta_152_rsi_trend_28_50_50_atr_60_4_5_0_40_1_60_net_dyn_size_us` | `rsi_trend_28_50_50` | `atr_60_4.5_0.40_1.60` (0.51%) | +3232.41 (+32.32%) | 89.5% | 20.18% | 1.60x | +4.88% | 5.96% | 3,600 (100.0%) |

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
