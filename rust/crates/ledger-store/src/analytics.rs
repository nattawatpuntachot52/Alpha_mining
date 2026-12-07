use std::collections::BTreeMap;

use chrono::{DateTime, Datelike, Utc};

use crate::models::{
    AccumulatedCfPoint, BetaMetrics, CapitalEventRow, CapitalUtilization, EquityCurvePoint,
    EquitySnapshotRow, ExecutedVolumeSummary, LedgerAnalytics, LotRecord, MatchedTradeRow,
    PriceZoneBin, PriceZoneOrderPoint, PriceZoneProfile, WeeklyCashflowPoint,
};

fn round_dp(val: f64, decimals: i32) -> f64 {
    let factor = 10_f64.powi(decimals);
    (val * factor).round() / factor
}

fn format_bin_label(low: f64, high: f64) -> String {
    format!("{}-{}", low.round() as i64, high.round() as i64)
}

fn parse_iso_week(ts_str: &str) -> String {
    if let Ok(dt) = DateTime::parse_from_rfc3339(ts_str) {
        let iso = dt.with_timezone(&Utc).iso_week();
        return format!("{}-W{:02}", iso.year(), iso.week());
    }
    if ts_str.len() >= 10 {
        return ts_str[..10].to_string();
    }
    "UNKNOWN".into()
}

/// Compute War Room price-zone combat heatmap (`price_zone_profile`) matching Python `Z1Ledger`.
#[must_use]
pub fn compute_price_zone_profile(
    lots: &[LotRecord],
    bin_size: f64,
    current_price: f64,
    zone_low: f64,
    zone_high: f64,
) -> PriceZoneProfile {
    let step = if bin_size.is_finite() && bin_size > 0.0 {
        bin_size
    } else {
        20.0
    };
    let mut order_points = Vec::new();
    let mut bins_map: BTreeMap<i64, PriceZoneBin> = BTreeMap::new();
    let mut total_entries = 0usize;
    let mut total_exits = 0usize;
    let mut min_exec = f64::INFINITY;
    let mut max_exec = 0.0f64;

    let get_key = |px: f64| -> (i64, f64, f64) {
        let low = (px / step).floor() * step;
        let low_r = round_dp(low, 4);
        let high_r = round_dp(low_r + step, 4);
        let key = (low_r * 10_000.0).round() as i64;
        (key, low_r, high_r)
    };

    let ensure_bin = |map: &mut BTreeMap<i64, PriceZoneBin>, px: f64| -> i64 {
        let (key, low, high) = get_key(px);
        map.entry(key).or_insert_with(|| PriceZoneBin {
            bin_low: low,
            bin_high: high,
            label: format_bin_label(low, high),
            entry_count: 0,
            exit_count: 0,
            active_hold_count: 0,
            pending_tp_count: 0,
            entry_qty: 0.0,
            exit_qty: 0.0,
            active_hold_qty: 0.0,
            pending_tp_qty: 0.0,
            entry_notional_usd: 0.0,
            exit_notional_usd: 0.0,
            active_hold_cost_usd: 0.0,
            realized_cf_usd: 0.0,
            total_orders: 0,
            total_volume_eth: 0.0,
            total_notional_usd: 0.0,
            intensity_pct: 0.0,
            share_pct: 0.0,
            tier: "PENDING".into(),
            is_live_sector: false,
        });
        key
    };

    for lot in lots {
        let rem = (lot.filled_buy_qty - lot.filled_sell_qty).max(0.0);
        if lot.avg_entry_price > 0.0 && lot.filled_buy_qty > 0.0 {
            order_points.push(PriceZoneOrderPoint {
                lot_id: lot.lot_id,
                status: lot.status.clone(),
                entry_price: round_dp(lot.avg_entry_price, 4),
                buy_qty: round_dp(lot.filled_buy_qty, 6),
                rem_qty: round_dp(rem, 6),
                tp_price: round_dp(lot.tp_price, 4),
                exit_price: round_dp(lot.avg_exit_price, 4),
                sell_qty: round_dp(lot.filled_sell_qty, 6),
                realized_cf: round_dp(lot.realized_pnl_usd, 4),
            });

            let ek = ensure_bin(&mut bins_map, lot.avg_entry_price);
            if let Some(eb) = bins_map.get_mut(&ek) {
                eb.entry_count += 1;
                eb.entry_qty += lot.filled_buy_qty;
                eb.entry_notional_usd += lot.filled_buy_qty * lot.avg_entry_price;
            }
            total_entries += 1;
            min_exec = min_exec.min(lot.avg_entry_price);
            max_exec = max_exec.max(lot.avg_entry_price);

            if (lot.status == "HOLDING" || lot.status == "OPEN_TP") && rem > 1e-9 {
                if let Some(eb) = bins_map.get_mut(&ek) {
                    eb.active_hold_count += 1;
                    eb.active_hold_qty += rem;
                    eb.active_hold_cost_usd += rem * lot.avg_entry_price;
                }
                if lot.status == "OPEN_TP" && lot.tp_price > 0.0 {
                    let tk = ensure_bin(&mut bins_map, lot.tp_price);
                    if let Some(tb) = bins_map.get_mut(&tk) {
                        tb.pending_tp_count += 1;
                        tb.pending_tp_qty += rem;
                    }
                }
            }
        }
        if lot.status == "CLOSED" && lot.avg_exit_price > 0.0 && lot.filled_sell_qty > 0.0 {
            let xk = ensure_bin(&mut bins_map, lot.avg_exit_price);
            if let Some(xb) = bins_map.get_mut(&xk) {
                xb.exit_count += 1;
                xb.exit_qty += lot.filled_sell_qty;
                xb.exit_notional_usd += lot.filled_sell_qty * lot.avg_exit_price;
                xb.realized_cf_usd += lot.realized_pnl_usd;
            }
            total_exits += 1;
            min_exec = min_exec.min(lot.avg_exit_price);
            max_exec = max_exec.max(lot.avg_exit_price);
        }
    }

    let mut rows: Vec<PriceZoneBin> = bins_map.into_values().rev().collect();
    let total_legs = total_entries + total_exits;
    let mut max_orders = 0usize;
    for r in &mut rows {
        r.total_orders = r.entry_count + r.exit_count;
        r.total_volume_eth = round_dp(r.entry_qty + r.exit_qty, 6);
        r.total_notional_usd = round_dp(r.entry_notional_usd + r.exit_notional_usd, 2);
        r.entry_qty = round_dp(r.entry_qty, 6);
        r.exit_qty = round_dp(r.exit_qty, 6);
        r.active_hold_qty = round_dp(r.active_hold_qty, 6);
        r.pending_tp_qty = round_dp(r.pending_tp_qty, 6);
        r.entry_notional_usd = round_dp(r.entry_notional_usd, 2);
        r.exit_notional_usd = round_dp(r.exit_notional_usd, 2);
        r.active_hold_cost_usd = round_dp(r.active_hold_cost_usd, 2);
        r.realized_cf_usd = round_dp(r.realized_cf_usd, 4);
        r.is_live_sector =
            current_price > 0.0 && r.bin_low <= current_price && current_price < r.bin_high;
        max_orders = max_orders.max(r.total_orders);
    }

    let mut poc_bin: Option<PriceZoneBin> = None;
    let mut top_cf_bin: Option<PriceZoneBin> = None;
    let mut heaviest_hold_bin: Option<PriceZoneBin> = None;

    for r in &mut rows {
        r.intensity_pct = if max_orders > 0 {
            round_dp((r.total_orders as f64 / max_orders as f64) * 100.0, 2)
        } else {
            0.0
        };
        r.share_pct = if total_legs > 0 {
            round_dp((r.total_orders as f64 / total_legs as f64) * 100.0, 2)
        } else {
            0.0
        };
        r.tier = if r.total_orders == 0 {
            "PENDING".into()
        } else if r.intensity_pct >= 75.0 && r.total_orders >= 2 {
            "HOT".into()
        } else if r.intensity_pct >= 45.0 {
            "HIGH".into()
        } else {
            "ACTIVE".into()
        };

        if r.total_orders > 0 {
            let better = poc_bin.as_ref().is_none_or(|p| {
                r.total_orders > p.total_orders
                    || (r.total_orders == p.total_orders
                        && r.total_notional_usd > p.total_notional_usd)
            });
            if better {
                poc_bin = Some(r.clone());
            }
        }
        if r.realized_cf_usd > 0.0
            && top_cf_bin
                .as_ref()
                .is_none_or(|p| r.realized_cf_usd > p.realized_cf_usd)
        {
            top_cf_bin = Some(r.clone());
        }
        if r.active_hold_qty > 1e-9
            && heaviest_hold_bin
                .as_ref()
                .is_none_or(|p| r.active_hold_qty > p.active_hold_qty)
        {
            heaviest_hold_bin = Some(r.clone());
        }
    }

    let (min_px, max_px, span) = if min_exec.is_finite() {
        (
            round_dp(min_exec, 2),
            round_dp(max_exec, 2),
            round_dp((max_exec - min_exec).max(0.0), 2),
        )
    } else {
        (0.0, 0.0, 0.0)
    };

    PriceZoneProfile {
        bin_size: step,
        order_points,
        bins: rows,
        poc_bin,
        top_cf_bin,
        heaviest_hold_bin,
        total_entries,
        total_exits,
        min_exec_price: min_px,
        max_exec_price: max_px,
        active_span_usd: span,
        zone_low,
        zone_high,
        current_price,
    }
}

/// Compute full War Room dashboard analytics matching Python `Z1Ledger.analytics()`.
#[allow(clippy::too_many_arguments)]
#[must_use]
pub fn compute_ledger_analytics(
    lots: &[LotRecord],
    trades: &[MatchedTradeRow],
    snaps: &[EquitySnapshotRow],
    capital_events: Vec<CapitalEventRow>,
    cap_base_usd: f64,
    current_price: f64,
    max_open_qty: f64,
    zone_low: f64,
    zone_high: f64,
    bin_size: f64,
) -> LedgerAnalytics {
    let safe_cap = if cap_base_usd.is_finite() && cap_base_usd > 0.0 {
        cap_base_usd
    } else {
        750.0
    };

    let mut inv_cost_usd = 0.0;
    let mut pending_buy_usd = 0.0;
    let mut open_qty = 0.0;
    let mut pending_buy_qty = 0.0;
    let mut closed_lots: Vec<&LotRecord> = Vec::new();

    for lot in lots {
        match lot.status.as_str() {
            "OPEN_BUY" => {
                pending_buy_qty += lot.target_qty;
                pending_buy_usd += lot.target_qty * lot.target_buy_price;
            }
            "HOLDING" | "OPEN_TP" => {
                let rem = (lot.filled_buy_qty - lot.filled_sell_qty).max(0.0);
                open_qty += rem;
                inv_cost_usd += rem * lot.avg_entry_price;
            }
            "CLOSED" => closed_lots.push(lot),
            _ => {}
        }
    }

    closed_lots.sort_by(|a, b| {
        a.updated_utc
            .cmp(&b.updated_utc)
            .then_with(|| a.lot_id.cmp(&b.lot_id))
    });

    let mut weekly_map: BTreeMap<String, (f64, usize, f64)> = BTreeMap::new();
    let mut acc_series = Vec::with_capacity(closed_lots.len());
    let mut cum_cf = 0.0;
    for cl in closed_lots {
        let cf = cl.realized_pnl_usd;
        cum_cf += cf;
        let ts_str = if cl.updated_utc.is_empty() {
            &cl.created_utc
        } else {
            &cl.updated_utc
        };
        let wk = parse_iso_week(ts_str);
        let qty_s = if cl.filled_sell_qty > 0.0 {
            cl.filled_sell_qty
        } else {
            cl.filled_buy_qty
        };
        let vol = qty_s * (cl.avg_entry_price + cl.avg_exit_price);
        let entry = weekly_map.entry(wk).or_insert((0.0, 0, 0.0));
        entry.0 += cf;
        entry.1 += 1;
        entry.2 += vol;
        acc_series.push(AccumulatedCfPoint {
            ts: ts_str.clone(),
            lot_id: cl.lot_id,
            cashflow: round_dp(cf, 4),
            pnl: round_dp(cf, 4),
            cum_cf: round_dp(cum_cf, 4),
        });
    }

    let weekly_realized_cf: Vec<WeeklyCashflowPoint> = weekly_map
        .into_iter()
        .map(
            |(week, (net_cf, trades_cnt, volume_usdc))| WeeklyCashflowPoint {
                week,
                net_cf: round_dp(net_cf, 4),
                trades: trades_cnt,
                volume_usdc: round_dp(volume_usdc, 2),
            },
        )
        .collect();
    let weekly_mean_cf = if weekly_realized_cf.is_empty() {
        0.0
    } else {
        round_dp(
            weekly_realized_cf.iter().map(|w| w.net_cf).sum::<f64>()
                / weekly_realized_cf.len() as f64,
            4,
        )
    };

    let mut buy_vol_eth = 0.0;
    let mut sell_vol_eth = 0.0;
    let mut buy_turn_usdc = 0.0;
    let mut sell_turn_usdc = 0.0;
    let mut total_fees = 0.0;
    let mut maker_count = 0usize;
    for t in trades {
        let turn = if t.quote_qty > 0.0 {
            t.quote_qty
        } else {
            t.qty * t.price
        };
        if t.side.eq_ignore_ascii_case("BUY") {
            buy_vol_eth += t.qty;
            buy_turn_usdc += turn;
        } else if t.side.eq_ignore_ascii_case("SELL") {
            sell_vol_eth += t.qty;
            sell_turn_usdc += turn;
        }
        total_fees += t.commission;
        if t.is_maker != 0 {
            maker_count += 1;
        }
    }

    let mut eq_series = Vec::with_capacity(snaps.len());
    let mut bot_rets = Vec::new();
    let mut eth_rets = Vec::new();
    let mut daily_points: BTreeMap<String, (f64, f64)> = BTreeMap::new();
    let mut inception_date = String::new();

    if let Some(first) = snaps.first() {
        let eth0 = first.eth_price.max(1e-9);
        if first.ts_utc.len() >= 10 {
            inception_date = first.ts_utc[..10].to_string();
        }
        let mut prev_bot_eq = safe_cap;
        let mut prev_eth = eth0;
        for (idx, s) in snaps.iter().enumerate() {
            let bot_eq = safe_cap + s.bot_equity_delta;
            let bot_ret_pct = (bot_eq / safe_cap - 1.0) * 100.0;
            let eth_ret_pct = (s.eth_price / eth0 - 1.0) * 100.0;
            let util_pct = (s.inventory_cost_usd + s.pending_buy_usd) / safe_cap * 100.0;
            if s.ts_utc.len() >= 10 {
                daily_points.insert(s.ts_utc[..10].to_string(), (bot_eq, s.eth_price));
            }
            eq_series.push(EquityCurvePoint {
                ts: s.ts_utc.clone(),
                bot_ret_pct: round_dp(bot_ret_pct, 4),
                eth_ret_pct: round_dp(eth_ret_pct, 4),
                cap_util_pct: round_dp(util_pct, 2),
                inventory_cost_usd: round_dp(s.inventory_cost_usd, 2),
                pending_buy_usd: round_dp(s.pending_buy_usd, 2),
                open_qty: round_dp(s.open_qty, 4),
                eth_price: round_dp(s.eth_price, 2),
            });
            if idx > 0 && prev_bot_eq > 0.0 && prev_eth > 0.0 {
                bot_rets.push((bot_eq - prev_bot_eq) / prev_bot_eq);
                eth_rets.push((s.eth_price - prev_eth) / prev_eth);
            }
            prev_bot_eq = bot_eq;
            prev_eth = s.eth_price;
        }
    }

    let day_count = daily_points.len();
    let (reg_bot, reg_eth) = if day_count >= 3 {
        let vals: Vec<(f64, f64)> = daily_points.values().copied().collect();
        let mut db = Vec::with_capacity(vals.len() - 1);
        let mut de = Vec::with_capacity(vals.len() - 1);
        for w in vals.windows(2) {
            let (b0, e0) = w[0];
            let (b1, e1) = w[1];
            if b0 > 0.0 && e0 > 0.0 {
                db.push((b1 - b0) / b0);
                de.push((e1 - e0) / e0);
            }
        }
        (db, de)
    } else {
        (bot_rets, eth_rets)
    };

    let (mut beta_vs_eth, mut corr_vs_eth) = (0.0, 0.0);
    if reg_bot.len() >= 2 && reg_bot.len() == reg_eth.len() {
        let n = reg_bot.len() as f64;
        let mb = reg_bot.iter().sum::<f64>() / n;
        let me = reg_eth.iter().sum::<f64>() / n;
        let cov: f64 = reg_bot
            .iter()
            .zip(&reg_eth)
            .map(|(b, e)| (b - mb) * (e - me))
            .sum();
        let var_e: f64 = reg_eth.iter().map(|e| (e - me).powi(2)).sum();
        let var_b: f64 = reg_bot.iter().map(|b| (b - mb).powi(2)).sum();
        if var_e > 1e-18 {
            beta_vs_eth = cov / var_e;
        }
        if var_e > 1e-18 && var_b > 1e-18 {
            corr_vs_eth = cov / (var_e * var_b).sqrt();
        }
    }

    let inst_beta = if current_price > 0.0 {
        open_qty * current_price / safe_cap
    } else {
        0.0
    };
    let qty_util_pct = ((open_qty + pending_buy_qty) / max_open_qty.max(1e-9)) * 100.0;
    let cost_util_pct = ((inv_cost_usd + pending_buy_usd) / safe_cap) * 100.0;

    let sample_count = eq_series.len();
    let displayed_equity = if eq_series.len() > 720 {
        let last = eq_series.len() - 1;
        let mut idxs = Vec::with_capacity(720);
        for i in 0..720usize {
            let idx = ((i as f64) * (last as f64) / 719.0).round() as usize;
            if idxs.last().copied() != Some(idx) {
                idxs.push(idx);
            }
        }
        idxs.into_iter().map(|i| eq_series[i].clone()).collect()
    } else {
        eq_series
    };

    let price_zone_profile =
        compute_price_zone_profile(lots, bin_size, current_price, zone_low, zone_high);

    LedgerAnalytics {
        capital_base_usd: round_dp(safe_cap, 2),
        weekly_realized_cf,
        weekly_mean_cf,
        accumulated_cf_series: acc_series,
        equity_vs_eth_series: displayed_equity,
        capital_utilization: CapitalUtilization {
            inventory_cost_usd: round_dp(inv_cost_usd, 2),
            pending_buy_usd: round_dp(pending_buy_usd, 2),
            total_committed_usd: round_dp(inv_cost_usd + pending_buy_usd, 2),
            allocated_cap_usd: round_dp(safe_cap, 2),
            qty_util_pct: round_dp(qty_util_pct, 2),
            cost_util_pct: round_dp(cost_util_pct, 2),
            open_qty: round_dp(open_qty, 6),
            pending_buy_qty: round_dp(pending_buy_qty, 6),
        },
        executed_volume: ExecutedVolumeSummary {
            buy_volume_eth: round_dp(buy_vol_eth, 6),
            sell_volume_eth: round_dp(sell_vol_eth, 6),
            total_volume_eth: round_dp(buy_vol_eth + sell_vol_eth, 6),
            buy_turnover_usdc: round_dp(buy_turn_usdc, 2),
            sell_turnover_usdc: round_dp(sell_turn_usdc, 2),
            total_turnover_usdc: round_dp(buy_turn_usdc + sell_turn_usdc, 2),
            total_fees_usdc: round_dp(total_fees, 6),
            matched_trade_count: trades.len(),
            maker_trade_count: maker_count,
        },
        beta: BetaMetrics {
            realized_beta_vs_eth: round_dp(beta_vs_eth, 4),
            corr_vs_eth: round_dp(corr_vs_eth, 4),
            instant_exposure_beta: round_dp(inst_beta, 4),
            sample_count,
            inception_date,
            day_count,
        },
        capital_events,
        price_zone_profile,
    }
}
