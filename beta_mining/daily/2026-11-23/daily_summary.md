# Alpha_mining — Beta Mining Daily Summary (2026-11-23)

- **Generated (UTC):** `2026-12-02T04:54:27Z`
- **Batch Models Tested Today:** `5` | **Cumulative Total Trials (`N_trials`):** `222`
- **Top-9 Ranking Rule:** `Net Realized Cashflow DESC -> Max MTM DD % ASC` | **Hard Gate:** `No Liquidation` & `Max DD <= 40%`

## 1. สรุปโมเดลที่ Mine วันนี้ (2026-11-23 — 5 โมเดล)

| Model ID | Signal | Spacing (Avg%) | Realized Cashflow | Wk+ % | Max DD (%) | CF / DD | MTM Return | Crash -46% DD | Trades (Win%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `beta_001_ha_1m` | `ha_1m` | `fixed_0.2` (0.20%) | +3166.40 (+31.66%) | — | 30.70% | 1.03x | -10.02% | 9.48% | 16,067 (98.0%) |
| `beta_002_ema_9_21` | `ema_9_21` | `fixed_0.2` (0.20%) | +2704.49 (+27.04%) | — | 20.23% | 1.34x | -0.61% | 5.20% | 11,232 (98.0%) |
| `beta_003_ema_12_26` | `ema_12_26` | `fixed_0.2` (0.20%) | +2652.05 (+26.52%) | — | 19.82% | 1.34x | -0.31% | 4.54% | 10,535 (98.0%) |
| `beta_004_supertrend_10_3` | `supertrend_10_3` | `fixed_0.2` (0.20%) | +2707.76 (+27.08%) | — | 22.20% | 1.22x | -2.99% | 6.26% | 11,250 (98.0%) |
| `beta_005_rsi_reversion_14_40_60` | `rsi_reversion_14_40_60` | `fixed_0.2` (0.20%) | +3282.71 (+32.83%) | — | 32.67% | 1.00x | -11.90% | 10.13% | 19,712 (98.1%) |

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
