# Alpha_mining — Beta Mining Daily Summary (2026-11-24)

- **Generated (UTC):** `2026-12-02T05:10:44Z`
- **Batch Models Tested Today:** `10` | **Cumulative Total Trials (`N_trials`):** `222`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-11-24 — 10 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_006_ema_5_15` | `ema_5_15` | `fixed_0.2` (0.20%) | +2868.13 (+28.68%) | — | 21.84% | 1.31x | -0.70% | 5.92% | 12,351 (98.0%) |
| `beta_007_ema_8_21` | `ema_8_21` | `fixed_0.2` (0.20%) | +2706.53 (+27.07%) | — | 20.43% | 1.32x | -0.26% | 4.98% | 11,233 (98.1%) |
| `beta_008_ema_13_34` | `ema_13_34` | `fixed_0.2` (0.20%) | +2554.43 (+25.54%) | — | 20.31% | 1.26x | -0.71% | 4.84% | 9,812 (98.1%) |
| `beta_009_ema_20_50` | `ema_20_50` | `fixed_0.2` (0.20%) | +2472.23 (+24.72%) | — | 16.75% | 1.48x | +2.71% | 3.87% | 8,990 (98.2%) |
| `beta_010_ema_30_90` | `ema_30_90` | `fixed_0.2` (0.20%) | +2357.73 (+23.58%) | — | 16.72% | 1.41x | +1.93% | 2.76% | 7,534 (98.1%) |
| `beta_011_supertrend_7_2` | `supertrend_7_2` | `fixed_0.2` (0.20%) | +3022.50 (+30.23%) | — | 21.84% | 1.38x | -0.04% | 6.06% | 13,720 (98.0%) |
| `beta_012_supertrend_7_3` | `supertrend_7_3` | `fixed_0.2` (0.20%) | +2749.55 (+27.50%) | — | 20.32% | 1.35x | +0.40% | 5.59% | 11,415 (98.1%) |
| `beta_013_supertrend_10_2` | `supertrend_10_2` | `fixed_0.2` (0.20%) | +2937.91 (+29.38%) | — | 24.97% | 1.18x | -4.24% | 6.89% | 13,319 (98.0%) |
| `beta_014_supertrend_14_2_5` | `supertrend_14_2.5` | `fixed_0.2` (0.20%) | +2795.97 (+27.96%) | — | 24.73% | 1.13x | -5.06% | 5.69% | 12,371 (97.8%) |
| `beta_015_supertrend_14_3` | `supertrend_14_3` | `fixed_0.2` (0.20%) | +2647.64 (+26.48%) | — | 22.81% | 1.16x | -3.06% | 6.83% | 11,287 (97.9%) |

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
