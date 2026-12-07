use std::collections::HashMap;
use std::sync::Mutex;
use std::time::Instant;

use exchange_binance::{
    AccountSummary, BookTicker, ExchangeOrder, ExchangeVenue, UserTrade, UserWsEvent,
};
use ledger_store::{LotStatus, SeenTradeInput};
use rust_decimal::prelude::ToPrimitive;
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use tracing::{info, warn};

use crate::engine::{LiveBuyAction, Z1RuntimeEngine};

#[derive(Debug, Clone, Default, Serialize, Deserialize)]
pub struct ReconcileReport {
    pub owned_open_orders: Vec<ExchangeOrder>,
    pub account: Option<AccountSummary>,
    pub adopted_orphans: usize,
    pub recovered_fills: usize,
    pub canceled_missing: usize,
}

fn parse_tp_lot_id(cid: &str) -> Option<i64> {
    let idx = cid.rfind("_TP")?;
    let suffix = &cid[idx + 3..];
    if suffix.is_empty() || !suffix.bytes().all(|b| b.is_ascii_digit()) {
        return None;
    }
    suffix.parse::<i64>().ok()
}

fn record_order_trades(
    eng: &Z1RuntimeEngine,
    trades: &[UserTrade],
    order_id: &str,
    client_order_id: &str,
    lot_id: i64,
) -> (f64, f64, f64) {
    let mut qty_sum = 0.0;
    let mut quote_sum = 0.0;
    let mut fee_sum = 0.0;
    for t in trades {
        if order_id.is_empty() || t.order_id != order_id {
            continue;
        }
        let q = t.qty.to_f64().unwrap_or(0.0);
        let p = t.price.to_f64().unwrap_or(0.0);
        let qv = t.quote_qty.to_f64().unwrap_or(q * p);
        let f = t.commission.to_f64().unwrap_or(0.0);
        qty_sum += q;
        quote_sum += qv;
        fee_sum += f;
        let _ = eng.ledger.record_seen_trade(&SeenTradeInput {
            trade_id: t.trade_id.clone(),
            order_id: t.order_id.clone(),
            client_order_id: client_order_id.to_string(),
            lot_id,
            side: t.side.clone(),
            qty: q,
            price: p,
            quote_qty: qv,
            commission: f,
            realized_pnl: t.realized_pnl.to_f64().unwrap_or(0.0),
            is_maker: t.is_maker,
            trade_time_ms: t.time_ms,
        });
    }
    (qty_sum, quote_sum, fee_sum)
}

/// Reconcile local SQLite WAL ledger against exchange open orders, fills, and account balance.
///
/// Strictly enforces `MANAGED_ONLY` prefix filtering, adopts exchange-side orphan bot orders
/// after a crash/timeout so duplicates are impossible, and recovers fills missed offline.
pub async fn reconcile_with_venue<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
    now_ms: i64,
) -> Result<ReconcileReport, String> {
    let (symbol, prefix, model_spec) = {
        let eng = engine.lock().expect("engine mutex");
        (
            eng.config.symbol.clone(),
            eng.config.client_prefix.clone(),
            eng.config.signal_spec.clone(),
        )
    };

    let owned_open = venue
        .fetch_owned_open_orders(&symbol)
        .await
        .map_err(|e| format!("fetch_owned_open_orders failed: {e}"))?;
    let account = venue.fetch_account_summary(&symbol).await.ok();

    let mut report = ReconcileReport {
        owned_open_orders: owned_open.clone(),
        account: account.clone(),
        ..ReconcileReport::default()
    };

    let open_by_cid: HashMap<String, &ExchangeOrder> = owned_open
        .iter()
        .filter(|o| o.client_order_id.starts_with(&prefix))
        .map(|o| (o.client_order_id.clone(), o))
        .collect();

    // 1. Update portfolio risk inputs, adopt exchange orphans, backfill orderIds, find missing local orders
    let (missing_buys, missing_tps) = {
        let mut eng = engine.lock().expect("engine mutex");
        if let Some(acct) = &account {
            eng.portfolio_cash_usd = acct.available_balance_usd;
            if acct.uni_mmr > Decimal::ZERO {
                eng.portfolio_uni_mmr = acct.uni_mmr;
            }
        }

        let open_buys = eng
            .ledger
            .list_lots(Some(&[LotStatus::OpenBuy]))
            .unwrap_or_default();
        let open_tps = eng
            .ledger
            .list_lots(Some(&[LotStatus::OpenTp]))
            .unwrap_or_default();

        for (cid, ord) in &open_by_cid {
            if ord.side.eq_ignore_ascii_case("BUY") {
                if eng
                    .ledger
                    .find_lot_by_client_buy_id(cid)
                    .ok()
                    .flatten()
                    .is_none()
                {
                    let px = ord.price.to_f64().unwrap_or(0.0);
                    let qty = ord.orig_qty.to_f64().unwrap_or(0.0);
                    if let Ok(Some(lot_id)) =
                        eng.ledger
                            .adopt_orphan_buy_lot(cid, &ord.order_id, px, qty, &model_spec)
                    {
                        report.adopted_orphans += 1;
                        let _ = eng.ledger.log_event(
                            "WARN",
                            "ORPHAN_BUY_ADOPTED",
                            &format!(
                                "Adopted exchange BUY {cid} as lot #{lot_id} ({qty:.4} ETH @ {px:.2})"
                            ),
                        );
                    }
                }
            } else if ord.side.eq_ignore_ascii_case("SELL") {
                if let Some(target_id) = parse_tp_lot_id(cid) {
                    if let Ok(Some(lot)) = eng.ledger.get_lot(target_id) {
                        if lot.status == "HOLDING" {
                            let tp_px = ord.price.to_f64().unwrap_or(0.0);
                            if eng
                                .ledger
                                .attach_tp_order(target_id, cid, &ord.order_id, tp_px)
                                .is_ok()
                            {
                                report.adopted_orphans += 1;
                                let _ = eng.ledger.log_event(
                                    "WARN",
                                    "ORPHAN_TP_ADOPTED",
                                    &format!(
                                        "Re-attached exchange TP {cid} to lot #{target_id} @ {tp_px:.2}"
                                    ),
                                );
                            }
                        }
                    }
                }
            }
        }

        // Backfill order_ids for persisted intents still resting on exchange
        for lot in &open_buys {
            if lot.buy_order_id.is_empty() {
                if let Some(ord) = open_by_cid.get(&lot.client_buy_id) {
                    if !ord.order_id.is_empty() {
                        let _ = eng.ledger.update_buy_order_id(lot.lot_id, &ord.order_id);
                    }
                }
            }
        }
        for lot in &open_tps {
            if lot.sell_order_id.is_empty() && !lot.client_sell_id.is_empty() {
                if let Some(ord) = open_by_cid.get(&lot.client_sell_id) {
                    if !ord.order_id.is_empty() {
                        let tp_px = if lot.tp_price > 0.0 {
                            lot.tp_price
                        } else {
                            ord.price.to_f64().unwrap_or(0.0)
                        };
                        let _ = eng.ledger.attach_tp_order(
                            lot.lot_id,
                            &lot.client_sell_id,
                            &ord.order_id,
                            tp_px,
                        );
                    }
                }
            }
        }

        let refreshed_buys = eng
            .ledger
            .list_lots(Some(&[LotStatus::OpenBuy]))
            .unwrap_or_default();
        let refreshed_tps = eng
            .ledger
            .list_lots(Some(&[LotStatus::OpenTp]))
            .unwrap_or_default();
        let miss_b: Vec<_> = refreshed_buys
            .into_iter()
            .filter(|l| !open_by_cid.contains_key(&l.client_buy_id))
            .collect();
        let miss_t: Vec<_> = refreshed_tps
            .into_iter()
            .filter(|l| {
                !l.client_sell_id.is_empty() && !open_by_cid.contains_key(&l.client_sell_id)
            })
            .collect();
        (miss_b, miss_t)
    };

    if missing_buys.is_empty() && missing_tps.is_empty() {
        return Ok(report);
    }

    // 2. Fetch recent user trades & exact order status for any missing local orders (outside lock)
    let trades = venue
        .fetch_user_trades(&symbol, 200)
        .await
        .unwrap_or_default();
    let mut buy_statuses = Vec::with_capacity(missing_buys.len());
    for lot in &missing_buys {
        let oid = (!lot.buy_order_id.is_empty()).then_some(lot.buy_order_id.as_str());
        let ord = venue
            .fetch_order_by_client_id(&symbol, &lot.client_buy_id, oid)
            .await
            .ok()
            .flatten();
        buy_statuses.push((lot.clone(), ord));
    }
    let mut tp_statuses = Vec::with_capacity(missing_tps.len());
    for lot in &missing_tps {
        let oid = (!lot.sell_order_id.is_empty()).then_some(lot.sell_order_id.as_str());
        let ord = venue
            .fetch_order_by_client_id(&symbol, &lot.client_sell_id, oid)
            .await
            .ok()
            .flatten();
        tp_statuses.push((lot.clone(), ord));
    }

    // 3. Commit reconciled lot transitions into SQLite WAL
    let mut eng = engine.lock().expect("engine mutex");
    for (lot, ord_opt) in buy_statuses {
        let oid = ord_opt
            .as_ref()
            .map(|o| o.order_id.as_str())
            .filter(|s| !s.is_empty())
            .unwrap_or(lot.buy_order_id.as_str());
        let (t_qty, t_quote, t_fee) =
            record_order_trades(&eng, &trades, oid, &lot.client_buy_id, lot.lot_id);
        let exec_qty = ord_opt
            .as_ref()
            .map(|o| o.executed_qty.to_f64().unwrap_or(0.0))
            .unwrap_or(0.0)
            .max(t_qty);
        let avg_px = ord_opt
            .as_ref()
            .map(|o| o.avg_price.to_f64().unwrap_or(0.0))
            .filter(|p| *p > 0.0)
            .unwrap_or_else(|| {
                if t_qty > 1e-9 && t_quote > 0.0 {
                    t_quote / t_qty
                } else {
                    lot.target_buy_price
                }
            });
        let status_u = ord_opt
            .as_ref()
            .map(|o| o.status.to_ascii_uppercase())
            .unwrap_or_default();

        if exec_qty > 1e-9
            && (status_u.is_empty()
                || matches!(
                    status_u.as_str(),
                    "FILLED" | "CANCELED" | "EXPIRED" | "PARTIALLY_FILLED"
                ))
        {
            if eng
                .ledger
                .mark_buy_filled(lot.lot_id, exec_qty, avg_px, t_fee)
                .is_ok()
            {
                report.recovered_fills += 1;
                eng.refresh_dynamic_tp();
                let _ = eng.ledger.log_event(
                    "INFO",
                    "BUY_FILL_RECONCILED",
                    &format!(
                        "Reconciled BUY fill for lot #{} ({:.4} ETH @ {:.2}, fee={:.4})",
                        lot.lot_id, exec_qty, avg_px, t_fee
                    ),
                );
            }
        } else if (ord_opt.is_none()
            || matches!(status_u.as_str(), "CANCELED" | "EXPIRED" | "REJECTED"))
            && eng.ledger.mark_buy_canceled(lot.lot_id).is_ok()
        {
            report.canceled_missing += 1;
            let _ = eng.ledger.log_event(
                "WARN",
                "BUY_CANCELED_RECONCILED",
                &format!(
                    "Marked missing BUY {} as CANCELED (exchange status={})",
                    lot.client_buy_id,
                    if status_u.is_empty() {
                        "NOT_FOUND"
                    } else {
                        &status_u
                    }
                ),
            );
        }
    }

    for (lot, ord_opt) in tp_statuses {
        let oid = ord_opt
            .as_ref()
            .map(|o| o.order_id.as_str())
            .filter(|s| !s.is_empty())
            .unwrap_or(lot.sell_order_id.as_str());
        let (t_qty, t_quote, t_fee) =
            record_order_trades(&eng, &trades, oid, &lot.client_sell_id, lot.lot_id);
        let exec_qty = ord_opt
            .as_ref()
            .map(|o| o.executed_qty.to_f64().unwrap_or(0.0))
            .unwrap_or(0.0)
            .max(t_qty);
        let avg_exit = ord_opt
            .as_ref()
            .map(|o| o.avg_price.to_f64().unwrap_or(0.0))
            .filter(|p| *p > 0.0)
            .unwrap_or_else(|| {
                if t_qty > 1e-9 && t_quote > 0.0 {
                    t_quote / t_qty
                } else {
                    lot.tp_price
                }
            });
        let status_u = ord_opt
            .as_ref()
            .map(|o| o.status.to_ascii_uppercase())
            .unwrap_or_default();

        if exec_qty > 1e-9 {
            if let Ok(realized) = eng
                .ledger
                .mark_tp_filled(lot.lot_id, exec_qty, avg_exit, t_fee)
            {
                report.recovered_fills += 1;
                eng.refresh_dynamic_tp();
                let _ = eng.ledger.log_event(
                    "INFO",
                    "TP_FILL_RECONCILED",
                    &format!(
                        "Reconciled TP fill for lot #{} ({:.4} ETH @ {:.2} -> Net CF {:+.4} USDC)",
                        lot.lot_id, exec_qty, avg_exit, realized
                    ),
                );
            }
        } else if (ord_opt.is_none()
            || matches!(status_u.as_str(), "CANCELED" | "EXPIRED" | "REJECTED"))
            && eng.ledger.clear_tp_order(lot.lot_id).is_ok()
        {
            report.canceled_missing += 1;
            let _ = eng.ledger.log_event(
                "WARN",
                "TP_CLEARED_RECONCILED",
                &format!(
                    "Cleared missing TP {} -> lot #{} returned to HOLDING for re-post",
                    lot.client_sell_id, lot.lot_id
                ),
            );
        }
    }

    if report.recovered_fills > 0 && eng.telemetry.mark_price > 0.0 {
        let _ = eng.ledger.record_equity_snapshot(
            now_ms,
            eng.telemetry.mark_price,
            eng.config.effective_max_open_qty().to_f64().unwrap_or(0.20),
            eng.config.zone_low.to_f64().unwrap_or(1000.0),
            eng.config.zone_high.to_f64().unwrap_or(2000.0),
            0,
            true,
        );
    }

    Ok(report)
}

/// Submit compile-time `RiskGate`-approved Maker TP sells for all `HOLDING` lots.
pub async fn sync_holding_tps_with_venue<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
    now_ms: i64,
) -> Result<usize, String> {
    let planned = {
        let mut eng = engine.lock().expect("engine mutex");
        if !eng.config.mode.sends_live_orders() {
            return Ok(0);
        }
        eng.plan_holding_tp_orders(now_ms)
    };
    if planned.is_empty() {
        return Ok(0);
    }

    let mut placed = 0usize;
    for (lot_id, approved) in planned {
        let cid = approved.order().client_order_id.clone();
        let tp_px = approved.order().price.to_f64().unwrap_or(0.0);
        let t0 = Instant::now();
        match venue.submit_order(approved).await {
            Ok(receipt) => {
                let ms = t0.elapsed().as_secs_f64() * 1000.0;
                let mut eng = engine.lock().expect("engine mutex");
                eng.record_order_send_ms(ms);
                let _ = eng
                    .ledger
                    .attach_tp_order(lot_id, &cid, &receipt.order_id, tp_px);
                let _ = eng.ledger.append_audit_event(
                    eng.config.mode.as_str(),
                    "LIVE_TP_PLACED",
                    &cid,
                    &eng.config.symbol,
                    "SUBMITTED",
                    &format!("orderId={} send_ms={ms:.1}", receipt.order_id),
                    &format!(r#"{{"lot_id":{lot_id},"price":{tp_px}}}"#),
                );
                let _ = eng.ledger.log_event(
                    "INFO",
                    "TP_PLACED",
                    &format!(
                        "Lot #{lot_id} TP placed {cid} @ {tp_px:.2} (orderId={}, {ms:.1}ms)",
                        receipt.order_id
                    ),
                );
                placed += 1;
            }
            Err(err) => {
                warn!(lot_id, %cid, "Live TP submit failed: {err}");
                let mut eng = engine.lock().expect("engine mutex");
                eng.telemetry.last_error = format!("TP submit failed ({cid}): {err}");
                let _ = eng.ledger.log_event(
                    "WARN",
                    "TP_SUBMIT_ERR",
                    &format!("Lot #{lot_id} TP {cid} rejected: {err}"),
                );
            }
        }
    }
    Ok(placed)
}

/// Execute one live Canary/Live decision cycle (TP sync + BUY place/cancel/replace) via `ExchangeVenue`.
pub async fn execute_live_buy_tick<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
    bt: &BookTicker,
    now_ms: i64,
) -> Result<String, String> {
    let mode_sends_live = {
        let eng = engine.lock().expect("engine mutex");
        eng.config.mode.sends_live_orders()
    };
    if !mode_sends_live {
        return Ok("NOT_LIVE_MODE".into());
    }

    // Always prioritize posting TP sells for any HOLDING lots first
    let _ = sync_holding_tps_with_venue(engine, venue, now_ms).await;

    let mid = (bt.bid + bt.ask) / Decimal::from(2);
    let (symbol, model_spec, action) = {
        let mut eng = engine.lock().expect("engine mutex");
        let act = eng.plan_live_buy_action(bt, mid, now_ms);
        (
            eng.config.symbol.clone(),
            eng.config.signal_spec.clone(),
            act,
        )
    };

    match action {
        LiveBuyAction::NoOp(reason) => Ok(reason),
        LiveBuyAction::CancelOrder {
            lot_id,
            client_order_id,
            reason,
        } => {
            let t0 = Instant::now();
            match venue.cancel_owned_order(&symbol, &client_order_id).await {
                Ok(_) => {
                    let ms = t0.elapsed().as_secs_f64() * 1000.0;
                    let mut eng = engine.lock().expect("engine mutex");
                    eng.record_order_cancel_ms(ms);
                    let _ = eng.ledger.mark_buy_canceled(lot_id);
                    let _ = eng.ledger.log_event(
                        "INFO",
                        "BUY_CANCELED",
                        &format!("Canceled BUY {client_order_id} ({reason}, {ms:.1}ms)"),
                    );
                    Ok(format!("CANCELED:{client_order_id}"))
                }
                Err(err) => {
                    let mut eng = engine.lock().expect("engine mutex");
                    eng.telemetry.last_error = format!("Cancel failed ({client_order_id}): {err}");
                    Err(err.to_string())
                }
            }
        }
        LiveBuyAction::ReplaceOrder {
            cancel_lot_id,
            cancel_client_order_id,
            approved,
        } => {
            let t_c = Instant::now();
            match venue
                .cancel_owned_order(&symbol, &cancel_client_order_id)
                .await
            {
                Ok(_) => {
                    let c_ms = t_c.elapsed().as_secs_f64() * 1000.0;
                    let mut eng = engine.lock().expect("engine mutex");
                    eng.record_order_cancel_ms(c_ms);
                    let _ = eng.ledger.mark_buy_canceled(cancel_lot_id);
                }
                Err(err) => {
                    let mut eng = engine.lock().expect("engine mutex");
                    eng.telemetry.last_error =
                        format!("Replace cancel failed ({cancel_client_order_id}): {err}");
                    return Err(err.to_string());
                }
            }
            submit_new_buy_intent(engine, venue, *approved, &model_spec).await
        }
        LiveBuyAction::PlaceOrder(approved) => {
            submit_new_buy_intent(engine, venue, *approved, &model_spec).await
        }
    }
}

async fn submit_new_buy_intent<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
    approved: risk_gate::ApprovedOrder,
    model_spec: &str,
) -> Result<String, String> {
    let cid = approved.order().client_order_id.clone();
    let px = approved.order().price.to_f64().unwrap_or(0.0);
    let qty = approved.order().qty.to_f64().unwrap_or(0.0);

    // Write-ahead intent persistence so even a crash mid-HTTP call is recoverable by reconcile.
    let lot_id = {
        let eng = engine.lock().expect("engine mutex");
        eng.ledger
            .create_open_buy(&cid, "", px, qty, model_spec)
            .map_err(|e| format!("write-ahead create_open_buy failed: {e}"))?
    };

    let t0 = Instant::now();
    match venue.submit_order(approved).await {
        Ok(receipt) => {
            let ms = t0.elapsed().as_secs_f64() * 1000.0;
            let mut eng = engine.lock().expect("engine mutex");
            eng.record_order_send_ms(ms);
            let _ = eng.ledger.update_buy_order_id(lot_id, &receipt.order_id);
            let _ = eng.ledger.append_audit_event(
                eng.config.mode.as_str(),
                "LIVE_BUY_PLACED",
                &cid,
                &eng.config.symbol,
                "SUBMITTED",
                &format!("orderId={} send_ms={ms:.1}", receipt.order_id),
                &format!(r#"{{"lot_id":{lot_id},"price":{px},"qty":{qty}}}"#),
            );
            let _ = eng.ledger.log_event(
                "INFO",
                "BUY_PLACED",
                &format!(
                    "Lot #{lot_id} BUY placed {cid} ({qty:.4} ETH @ {px:.2}, orderId={}, {ms:.1}ms)",
                    receipt.order_id
                ),
            );
            info!(lot_id, %cid, order_id = %receipt.order_id, send_ms = ms, "Live BUY order placed");
            Ok(format!("PLACED:{cid}"))
        }
        Err(err) => {
            let mut eng = engine.lock().expect("engine mutex");
            let _ = eng.ledger.mark_buy_canceled(lot_id);
            eng.telemetry.last_error = format!("BUY submit failed ({cid}): {err}");
            let _ = eng.ledger.append_audit_event(
                eng.config.mode.as_str(),
                "LIVE_BUY_REJECTED",
                &cid,
                &eng.config.symbol,
                "EXCHANGE_REJECTED",
                &err.to_string(),
                &format!(r#"{{"lot_id":{lot_id},"price":{px},"qty":{qty}}}"#),
            );
            Err(err.to_string())
        }
    }
}

/// Process a real-time Binance User Data Stream event and immediately post Maker TP on BUY fills.
pub async fn handle_live_user_ws_event<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
    ev: UserWsEvent,
    now_ms: i64,
) -> Result<(), String> {
    match ev {
        UserWsEvent::Connected => {
            let mut eng = engine.lock().expect("engine mutex");
            eng.telemetry.user_ws_connected = true;
            let _ = eng.ledger.log_event(
                "INFO",
                "USER_WS_CONNECTED",
                "Binance User Data Stream connected",
            );
            Ok(())
        }
        UserWsEvent::Disconnected { reason } => {
            let mut eng = engine.lock().expect("engine mutex");
            eng.telemetry.user_ws_connected = false;
            let _ = eng.ledger.log_event(
                "WARN",
                "USER_WS_DISCONNECTED",
                &format!("User Data Stream disconnected: {reason}"),
            );
            Ok(())
        }
        UserWsEvent::ListenKeyExpired => {
            let mut eng = engine.lock().expect("engine mutex");
            eng.telemetry.user_ws_connected = false;
            let _ = eng.ledger.log_event(
                "WARN",
                "LISTEN_KEY_EXPIRED",
                "User Data Stream listenKey expired; rotating",
            );
            Ok(())
        }
        UserWsEvent::OrderTradeUpdate(upd) => {
            let should_sync_tp = {
                let mut eng = engine.lock().expect("engine mutex");
                let _ = eng.on_user_trade_update(&upd, now_ms);
                eng.config.mode.sends_live_orders()
                    && upd.side.eq_ignore_ascii_case("BUY")
                    && upd.order_status == "FILLED"
            };
            if should_sync_tp {
                let _ = sync_holding_tps_with_venue(engine, venue, now_ms).await;
            }
            Ok(())
        }
    }
}

/// Cancel ONLY bot-owned orders matching `client_prefix` one-by-one (NEVER bulk `cancelAll`).
pub async fn cancel_all_owned_with_venue<V: ExchangeVenue>(
    engine: &Mutex<Z1RuntimeEngine>,
    venue: &V,
) -> Result<usize, String> {
    let (symbol, prefix) = {
        let eng = engine.lock().expect("engine mutex");
        (eng.config.symbol.clone(), eng.config.client_prefix.clone())
    };
    let owned = venue
        .fetch_owned_open_orders(&symbol)
        .await
        .map_err(|e| format!("fetch_owned_open_orders failed: {e}"))?;
    let mut canceled = 0usize;
    for ord in owned {
        if !ord.client_order_id.starts_with(&prefix) {
            continue;
        }
        let t0 = Instant::now();
        if venue
            .cancel_owned_order(&symbol, &ord.client_order_id)
            .await
            .is_ok()
        {
            let ms = t0.elapsed().as_secs_f64() * 1000.0;
            let mut eng = engine.lock().expect("engine mutex");
            eng.record_order_cancel_ms(ms);
            if ord.side.eq_ignore_ascii_case("BUY") {
                if let Ok(Some(lot)) = eng.ledger.find_lot_by_client_buy_id(&ord.client_order_id) {
                    let _ = eng.ledger.mark_buy_canceled(lot.lot_id);
                }
            } else if let Ok(Some(lot)) =
                eng.ledger.find_lot_by_client_sell_id(&ord.client_order_id)
            {
                let _ = eng.ledger.clear_tp_order(lot.lot_id);
            }
            canceled += 1;
        }
    }
    let eng = engine.lock().expect("engine mutex");
    let _ = eng.ledger.log_event(
        "WARN",
        "CANCEL_ALL_OWNED",
        &format!("Canceled {canceled} bot-owned orders (prefix={prefix}, MANAGED_ONLY)"),
    );
    Ok(canceled)
}
