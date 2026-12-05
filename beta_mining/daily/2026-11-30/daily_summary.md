# Alpha_mining — Beta Mining Daily Summary (2026-11-30)

- **Generated (UTC):** `2026-12-05T15:13:37Z`
- **Batch Models Tested Today:** `20` | **Cumulative Total Trials (`N_trials`):** `339`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-11-30 — 20 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_133_kalman_er_30_0_55_fixed_0_80_net_fixed_2_5_size_usd_85` | `kalman_er_30_0.55` | `fixed_0.80` (0.80%) | +3774.95 (+37.75%) | 67.8% | 25.61% | 1.47x | +0.23% | 8.59% | 1,636 (100.0%) |
| `beta_134_vwap_z_60_0_6_0_4_fixed_1_0_net_fixed_3_0_size_prog_0_0` | `vwap_z_60_-0.6_0.4` | `fixed_1.0` (1.00%) | +3884.36 (+38.84%) | 62.9% | 25.86% | 1.50x | -0.08% | 6.59% | 1,122 (100.0%) |
| `beta_135_sweep_rev_30_fixed_0_75_net_fixed_2_0_size_fixed_0_02` | `sweep_rev_30` | `fixed_0.75` (0.75%) | +1059.93 (+10.60%) | 3.5% | 9.80% | 1.08x | +3.84% | 1.60% | 45 (100.0%) |
| `beta_136_pure_grid_fixed_0_80_net_fixed_3_0_size_usd_85` | `pure_grid` | `fixed_0.80` (0.80%) | +3944.91 (+39.45%) | 66.4% | 25.33% | 1.56x | +1.73% | 9.33% | 1,566 (100.0%) |
| `beta_137_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_fix` | `kalman_er_45_0.50` | `atr_60_4.5_0.40_1.60` (0.56%) | +3089.78 (+30.90%) | 67.1% | 31.28% | 0.99x | -11.95% | 9.91% | 6,679 (100.0%) |
| `beta_138_pure_grid_fixed_0_60_net_fixed_1_5_size_usd_85` | `pure_grid` | `fixed_0.60` (0.60%) | +3939.53 (+39.40%) | 58.7% | 28.41% | 1.39x | -3.48% | 12.60% | 3,132 (100.0%) |
| `beta_139_pure_grid_fixed_0_50_net_fixed_1_0_size_fixed_0_015` | `pure_grid` | `fixed_0.50` (0.50%) | +3618.17 (+36.18%) | 69.2% | 27.77% | 1.30x | -4.28% | 8.24% | 7,486 (100.0%) |
| `beta_140_pure_grid_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85` | `pure_grid` | `atr_60_4.5_0.40_1.60` (0.61%) | +3272.04 (+32.72%) | 60.1% | 30.64% | 1.07x | -10.41% | 15.18% | 8,776 (100.0%) |
| `beta_141_kalman_er_30_0_55_fixed_0_60_net_fixed_1_5_size_usd_85` | `kalman_er_30_0.55` | `fixed_0.60` (0.60%) | +3773.46 (+37.73%) | 58.7% | 28.86% | 1.31x | -5.19% | 11.91% | 2,578 (100.0%) |
| `beta_142_kalman_er_30_0_55_fixed_0_50_net_fixed_1_0_size_fixed_0` | `kalman_er_30_0.55` | `fixed_0.50` (0.50%) | +3332.18 (+33.32%) | 72.0% | 28.61% | 1.16x | -7.03% | 7.88% | 5,573 (100.0%) |
| `beta_143_kalman_er_30_0_55_atr_60_4_5_0_40_1_60_net_dyn_size_usd` | `kalman_er_30_0.55` | `atr_60_4.5_0.40_1.60` (0.56%) | +3207.74 (+32.08%) | 60.1% | 30.83% | 1.04x | -10.78% | 15.19% | 5,942 (100.0%) |
| `beta_144_vwap_z_60_0_6_0_4_fixed_0_60_net_fixed_1_5_size_usd_85` | `vwap_z_60_-0.6_0.4` | `fixed_0.60` (0.60%) | +3600.76 (+36.01%) | 59.4% | 29.03% | 1.24x | -6.43% | 11.89% | 2,614 (100.0%) |
| `beta_145_vwap_z_60_0_6_0_4_fixed_0_50_net_fixed_1_0_size_fixed_0` | `vwap_z_60_-0.6_0.4` | `fixed_0.50` (0.50%) | +3047.64 (+30.48%) | 76.2% | 27.89% | 1.09x | -7.36% | 7.51% | 5,706 (100.0%) |
| `beta_146_vwap_z_60_0_6_0_4_atr_60_4_5_0_40_1_60_net_dyn_size_usd` | `vwap_z_60_-0.6_0.4` | `atr_60_4.5_0.40_1.60` (0.52%) | +3097.37 (+30.97%) | 59.4% | 30.70% | 1.01x | -11.70% | 13.64% | 6,962 (100.0%) |
| `beta_147_sweep_rev_30_fixed_0_60_net_fixed_1_5_size_usd_85` | `sweep_rev_30` | `fixed_0.60` (0.60%) | +2077.94 (+20.78%) | 3.5% | 14.05% | 1.48x | +13.08% | 2.06% | 45 (100.0%) |
| `beta_148_sweep_rev_30_fixed_0_50_net_fixed_1_0_size_fixed_0_015` | `sweep_rev_30` | `fixed_0.50` (0.50%) | +785.85 (+7.86%) | 3.5% | 7.47% | 1.05x | +2.77% | 1.22% | 47 (100.0%) |
| `beta_149_sweep_rev_30_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85` | `sweep_rev_30` | `atr_60_4.5_0.40_1.60` (1.42%) | +1776.99 (+17.77%) | 4.2% | 11.96% | 1.49x | +10.73% | 2.06% | 46 (100.0%) |
| `beta_150_rsi_trend_28_50_50_fixed_0_60_net_fixed_1_5_size_usd_85` | `rsi_trend_28_50_50` | `fixed_0.60` (0.60%) | +3275.26 (+32.75%) | 87.4% | 21.68% | 1.51x | +3.66% | 4.55% | 1,646 (100.0%) |
| `beta_151_rsi_trend_28_50_50_fixed_0_50_net_fixed_1_0_size_fixed` | `rsi_trend_28_50_50` | `fixed_0.50` (0.50%) | +2067.67 (+20.68%) | 100.0% | 15.38% | 1.34x | +0.13% | 3.23% | 2,712 (100.0%) |
| `beta_152_rsi_trend_28_50_50_atr_60_4_5_0_40_1_60_net_dyn_size_us` | `rsi_trend_28_50_50` | `atr_60_4.5_0.40_1.60` (0.52%) | +3036.61 (+30.37%) | 89.5% | 20.54% | 1.48x | +2.53% | 5.96% | 3,372 (100.0%) |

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
- `beta_250_tf5m_reynolds_lam_30_0_45_parkinson_60_4_2_0_1_1_8_net`: Cashflow `+3431.05`, Max DD `38.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_213_tf5m_thermo_grid_36_6_0_82_fixed_0_1_net_fixed_0_4_size`: Cashflow `+3363.42`, Max DD `36.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_215_tf30m_squeeze_pulse_20_2_0_1_5_logret_60_3_8_0_1_1_2_ne`: Cashflow `+3362.49`, Max DD `40.49%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_308_tf5m_squeeze_pulse_20_2_0_1_5_fixed_0_2_net_fixed_0_5_s`: Cashflow `+3346.37`, Max DD `37.21%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_078_rsi_reversion_5_30_70`: Cashflow `+3324.87`, Max DD `33.24%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_235_tf5m_squeeze_pulse_20_2_0_1_5_inv_step_0_1_3_0_1_6_0_1`: Cashflow `+3318.68`, Max DD `38.46%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_161_kalman_er_45_0_50_atr_60_4_5_0_40_1_60_net_dyn_size_usd`: Cashflow `+3305.72`, Max DD `30.22%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_262_tf5m_hawkes_flow_24_0_85_1_4_fixed_0_1_net_fixed_0_4_si`: Cashflow `+3283.44`, Max DD `41.49%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_140_pure_grid_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+3272.04`, Max DD `30.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_079_rsi_reversion_14_45_55`: Cashflow `+3270.53`, Max DD `33.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_076_rsi_reversion_9_35_65`: Cashflow `+3262.63`, Max DD `31.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_005_rsi_reversion_14_40_60`: Cashflow `+3247.39`, Max DD `32.76%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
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
- `beta_319_tf15m_reynolds_lam_30_0_45_atr_60_4_5_0_1_1_5_net_fixed`: Cashflow `+3024.55`, Max DD `27.40%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_011_supertrend_7_2`: Cashflow `+3022.50`, Max DD `21.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_224_tf30m_asym_skew_32_0_25_parkinson_45_3_5_0_1_1_4_net_fi`: Cashflow `+2978.60`, Max DD `39.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_297_tf15m_kinematic_brake_30_0_20_parkinson_45_3_5_0_1_1_4`: Cashflow `+2963.52`, Max DD `31.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_046_supertrend_5_2`: Cashflow `+2960.66`, Max DD `21.76%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_037_ema_5_13`: Cashflow `+2955.13`, Max DD `21.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_036_ema_3_8`: Cashflow `+2949.75`, Max DD `25.79%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_055_supertrend_20_2`: Cashflow `+2946.19`, Max DD `25.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_013_supertrend_10_2`: Cashflow `+2937.91`, Max DD `24.97%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_221_tf30m_rsi_reversion_14_40_60_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+2934.03`, Max DD `28.27%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_225_tf5m_squeeze_pulse_20_2_0_1_5_logret_90_4_8_0_1_1_6_net`: Cashflow `+2921.15`, Max DD `29.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_024_rsi_trend_7_45_55`: Cashflow `+2897.12`, Max DD `22.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_017_rsi_reversion_14_35_65`: Cashflow `+2895.34`, Max DD `30.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_228_tf5m_reynolds_lam_30_0_45_atr_45_3_2_0_1_1_2_net_dyn_si`: Cashflow `+2877.72`, Max DD `25.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_072_rsi_reversion_9_30_70`: Cashflow `+2875.14`, Max DD `30.77%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_006_ema_5_15`: Cashflow `+2868.13`, Max DD `21.84%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_318_tf5m_squeeze_pulse_20_2_0_1_5_parkinson_45_3_5_0_1_1_4`: Cashflow `+2842.23`, Max DD `28.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_236_tf15m_hawkes_flow_24_0_85_1_4_parkinson_45_3_5_0_1_1_4`: Cashflow `+2831.83`, Max DD `40.89%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_048_supertrend_12_2_5`: Cashflow `+2817.51`, Max DD `23.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_239_tf15m_reynolds_lam_30_0_45_fixed_0_4_net_fixed_1_5_size`: Cashflow `+2815.41`, Max DD `31.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_014_supertrend_14_2_5`: Cashflow `+2795.97`, Max DD `24.73%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_219_tf5m_kalman_er_45_0_50_fixed_0_3_net_fixed_0_8_size_fix`: Cashflow `+2772.37`, Max DD `47.89%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_290_tf15m_reynolds_lam_30_0_45_ewma_logret_60_4_8_1_8_0_1_1`: Cashflow `+2771.88`, Max DD `24.63%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_226_tf30m_hawkes_flow_24_0_85_1_4_inv_step_0_2_3_5_2_0_0_1`: Cashflow `+2753.10`, Max DD `29.14%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_289_tf30m_thermo_grid_36_6_0_82_inv_step_0_2_3_5_2_0_0_1_2`: Cashflow `+2752.39`, Max DD `35.23%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_021_rsi_trend_14_50_50`: Cashflow `+2750.93`, Max DD `19.42%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_012_supertrend_7_3`: Cashflow `+2749.55`, Max DD `20.32%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_052_supertrend_50_3`: Cashflow `+2735.50`, Max DD `24.93%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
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
- `beta_243_tf30m_kalman_er_30_0_55_logret_90_4_8_0_1_1_6_net_fixed`: Cashflow `+2607.55`, Max DD `43.21%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_038_ema_8_34`: Cashflow `+2607.05`, Max DD `18.57%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_335_tf5m_ema_13_55_logret_90_4_8_0_1_1_6_net_dyn_size_fixed`: Cashflow `+2595.90`, Max DD `38.54%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_023_rsi_trend_21_50_50`: Cashflow `+2594.29`, Max DD `18.22%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_258_tf30m_squeeze_pulse_20_2_0_1_5_ewma_logret_60_4_8_1_8_0`: Cashflow `+2589.02`, Max DD `39.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_223_tf15m_thermo_grid_36_6_0_82_fixed_0_2_net_fixed_0_8_siz`: Cashflow `+2580.82`, Max DD `30.53%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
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
- `beta_314_tf30m_rsi_reversion_14_40_60_fixed_1_0_net_fixed_4_0_si`: Cashflow `+2482.83`, Max DD `36.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_296_tf5m_hawkes_flow_24_0_85_1_4_logret_60_3_8_0_1_1_2_net`: Cashflow `+2480.31`, Max DD `29.32%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_009_ema_20_50`: Cashflow `+2472.23`, Max DD `16.75%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_331_tf15m_kalman_er_45_0_50_logret_60_3_8_0_1_1_2_net_fixed`: Cashflow `+2460.51`, Max DD `40.57%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_016_rsi_reversion_14_30_70`: Cashflow `+2460.50`, Max DD `26.59%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_276_tf5m_kinematic_brake_20_0_25_ewma_logret_60_4_8_1_8_0_1`: Cashflow `+2445.45`, Max DD `40.31%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_025_rsi_trend_28_50_50`: Cashflow `+2441.48`, Max DD `15.79%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_269_tf5m_rsi_reversion_14_40_60_fixed_0_6_net_fixed_1_2_siz`: Cashflow `+2438.65`, Max DD `27.51%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_265_tf30m_kalman_er_45_0_50_inv_step_0_1_3_0_1_6_0_1_1_5_ne`: Cashflow `+2436.99`, Max DD `39.78%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_054_supertrend_10_5`: Cashflow `+2430.87`, Max DD `19.41%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_039_ema_13_55`: Cashflow `+2421.26`, Max DD `17.09%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_026_ema_21_55`: Cashflow `+2417.63`, Max DD `17.63%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_031_ema_15_60`: Cashflow `+2395.83`, Max DD `17.86%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_010_ema_30_90`: Cashflow `+2357.73`, Max DD `16.72%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_042_ema_25_75`: Cashflow `+2308.05`, Max DD `18.25%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_261_tf5m_spring_hooke_60_0_7_0_5_parkinson_45_3_5_0_1_1_4_n`: Cashflow `+2300.62`, Max DD `28.36%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_027_ema_50_100`: Cashflow `+2294.17`, Max DD `17.15%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_304_tf5m_kalman_er_45_0_50_ewma_logret_30_3_5_1_6_0_1_1_4_n`: Cashflow `+2276.50`, Max DD `40.07%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT, ACTIVE_TRADING_BELOW_70PCT`
- `beta_040_ema_21_89`: Cashflow `+2247.11`, Max DD `17.81%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_043_ema_40_120`: Cashflow `+2242.51`, Max DD `16.37%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_300_tf5m_spring_hooke_45_0_5_0_6_logret_90_4_8_0_1_1_6_net`: Cashflow `+2169.03`, Max DD `29.71%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_332_tf5m_rsi_reversion_14_40_60_atr_45_3_2_0_1_1_2_net_dyn`: Cashflow `+2133.53`, Max DD `32.74%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_242_tf5m_rsi_reversion_14_40_60_ewma_logret_30_3_5_1_6_0_1`: Cashflow `+2115.44`, Max DD `28.66%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_147_sweep_rev_30_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+2077.94`, Max DD `14.05%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_028_ema_50_200`: Cashflow `+2064.22`, Max DD `16.90%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_044_ema_60_180`: Cashflow `+2045.53`, Max DD `18.44%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_165_sweep_rev_45_fixed_0_60_net_fixed_1_5_size_usd_85`: Cashflow `+1965.58`, Max DD `12.75%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_033_rsi_reversion_14_25_75`: Cashflow `+1840.09`, Max DD `18.16%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_045_ema_100_300`: Cashflow `+1800.72`, Max DD `16.31%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_167_sweep_rev_45_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1786.90`, Max DD `11.10%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_149_sweep_rev_30_atr_60_4_5_0_40_1_60_net_dyn_size_usd_85`: Cashflow `+1776.99`, Max DD `11.96%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_312_tf30m_reynolds_lam_45_0_40_logret_90_4_8_0_1_1_6_net_fi`: Cashflow `+1738.83`, Max DD `27.04%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_324_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1682.55`, Max DD `25.08%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_231_tf5m_kinematic_brake_20_0_25_fixed_1_5_net_fixed_2_5_si`: Cashflow `+1215.54`, Max DD `11.45%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_260_tf30m_kinematic_brake_30_0_20_inv_step_0_2_3_5_2_0_0_1`: Cashflow `+1208.02`, Max DD `9.66%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_338_tf30m_sweep_rev_30_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1155.42`, Max DD `13.28%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_135_sweep_rev_30_fixed_0_75_net_fixed_2_0_size_fixed_0_02`: Cashflow `+1059.93`, Max DD `9.80%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_298_tf30m_sweep_rev_45_inv_step_0_2_3_5_2_0_0_1_2_0_net_fix`: Cashflow `+1037.13`, Max DD `15.53%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_148_sweep_rev_30_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+785.85`, Max DD `7.47%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_264_tf30m_sweep_rev_30_parkinson_60_4_2_0_1_1_8_net_fixed_2`: Cashflow `+758.71`, Max DD `9.13%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_166_sweep_rev_45_fixed_0_50_net_fixed_1_0_size_fixed_0_015`: Cashflow `+752.34`, Max DD `6.64%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_191_sweep_rev_30_fixed_0_40_net_fixed_1_0_size_usd_25_0_005`: Cashflow `+594.57`, Max DD `3.99%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_192_sweep_rev_30_fixed_0_35_net_fixed_0_8_size_fixed_0_01`: Cashflow `+538.42`, Max DD `4.87%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
- `beta_281_tf15m_sweep_rev_30_parkinson_45_3_5_0_1_1_4_net_fixed_1`: Cashflow `+490.86`, Max DD `5.38%` — เหตุผล: `ACTIVE_TRADING_BELOW_70PCT`
