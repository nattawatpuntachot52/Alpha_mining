# Alpha_mining — Beta Mining Daily Summary (2026-11-30)

- **Generated (UTC):** `2026-12-02T05:10:44Z`
- **Batch Models Tested Today:** `20` | **Cumulative Total Trials (`N_trials`):** `222`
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
| **#1** | `beta_123_pure_grid_fixed_1_0_net_fixed_5_0_size_prog_0_015_0_055` | #123 | `2026-11-29` | **+4312.72** | 25.43% | 1.70x | +3.80% | NO |
| **#2** | `beta_122_pure_grid_fixed_1_0_net_fixed_4_0_size_prog_0_015_0_055` | #122 | `2026-11-29` | **+4234.06** | 25.58% | 1.66x | +2.90% | NO |
| **#3** | `beta_121_pure_grid_fixed_1_0_net_fixed_3_0_size_prog_0_015_0_055` | #121 | `2026-11-29` | **+4166.89** | 25.28% | 1.65x | +2.73% | NO |
| **#4** | `beta_120_pure_grid_fixed_1_0_net_fixed_2_0_size_prog_0_015_0_055` | #120 | `2026-11-29` | **+4131.20** | 25.09% | 1.65x | +2.62% | NO |
| **#5** | `beta_136_pure_grid_fixed_0_80_net_fixed_3_0_size_usd_85` | #136 | `2026-11-30` | **+3944.91** | 25.33% | 1.56x | +1.73% | NO |
| **#6** | `beta_138_pure_grid_fixed_0_60_net_fixed_1_5_size_usd_85` | #138 | `2026-11-30` | **+3939.53** | 28.41% | 1.39x | -3.48% | NO |
| **#7** | `beta_134_vwap_z_60_0_6_0_4_fixed_1_0_net_fixed_3_0_size_prog_0_0` | #134 | `2026-11-30` | **+3884.36** | 25.86% | 1.50x | -0.08% | NO |
| **#8** | `beta_115_pure_grid_fixed_1_0_net_fixed_5_0_size_fixed_0_03` | #115 | `2026-11-29` | **+3818.70** | 27.74% | 1.38x | -2.14% | NO |
| **#9** | `beta_159_kalman_er_45_0_50_fixed_0_60_net_fixed_1_5_size_usd_85` | #159 | `2026-12-01` | **+3780.81** | 28.10% | 1.35x | +7.94% | NO |

### โมเดลที่ไม่ผ่าน Hard Gate (Disqualified)

- `beta_215_tf30m_squeeze_pulse_20_2_0_1_5_logret_60_3_8_0_1_1_2_ne`: Cashflow `+3362.49`, Max DD `40.49%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT`
- `beta_219_tf5m_kalman_er_45_0_50_fixed_0_3_net_fixed_0_8_size_fix`: Cashflow `+2772.37`, Max DD `47.89%` — เหตุผล: `MAX_DD_EXCEEDS_40PCT`
