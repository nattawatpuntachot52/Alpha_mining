use std::collections::VecDeque;
use std::str::FromStr;
use std::sync::Arc;
use std::time::Instant;

use chrono::{DateTime, SecondsFormat, Utc};
use exchange_binance::{BookTicker, OrderBookSnapshot, OrderTradeUpdate};
use ledger_store::{LedgerStore, LotStatus, SeenTradeInput};
use risk_gate::{
    ApprovedOrder, CandidateOrder, KillSwitchState, MarketHealth, OrderInstrument, OrderSide,
    PortfolioState, RiskGate, RiskPolicy, RiskRejection, TimeInForce,
};
use rust_decimal::prelude::ToPrimitive;
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use trading_core::{
    compute_safe_order_qty, compute_tp_price, create_signal_provider, create_spacing_provider,
    create_tp_policy, resolve_target_buy_price, Bar, DynamicTpPolicy, SignalProvider, SignalValue,
    SpacingProvider, SymbolFilters, TpMode,
};

use crate::config::{ExecutionMode, RuntimeConfig};

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct RuntimeTelemetry {
    pub running: bool,
    pub warmed_up: bool,
    pub mode: ExecutionMode,
    pub ws_connected: bool,
    pub ws_kline_connected: bool,
    pub ws_depth_connected: bool,
    pub user_ws_connected: bool,
    pub seed_source_db: String,
    pub last_db_sync_utc: String,
    pub ws_events_total: u64,
    pub closed_bars_ws: u64,
    pub last_tick_utc: String,
    pub last_tick_ms: i64,
    pub last_bar_open_ms: i64,
    pub last_bar_open_utc: String,
    pub last_price: f64,
    pub mark_price: f64,
    pub best_bid: f64,
    pub best_ask: f64,
    pub signal_value: i8,
    pub signal_label: String,
    pub spacing_pct: f64,
    pub effective_tp_pct: f64,
    pub next_order_qty: f64,
    pub next_target_buy_price: f64,
    pub entry_gate_reason: String,
    pub fast_poll_ms: f64,
    pub last_loop_ms: f64,
    pub last_order_send_ms: f64,
    pub avg_order_send_ms: f64,
    pub last_order_cancel_ms: f64,
    pub avg_order_cancel_ms: f64,
    pub kill_switch: KillSwitchState,
    pub shadow_would_buy_count: u64,
    pub shadow_would_tp_count: u64,
    pub risk_rejections_count: u64,
    pub last_error: String,
}

impl Default for RuntimeTelemetry {
    fn default() -> Self {
        Self {
            running: false,
            warmed_up: false,
            mode: ExecutionMode::Shadow,
            ws_connected: false,
            ws_kline_connected: false,
            ws_depth_connected: false,
            user_ws_connected: false,
            seed_source_db: String::new(),
            last_db_sync_utc: String::new(),
            ws_events_total: 0,
            closed_bars_ws: 0,
            last_tick_utc: String::new(),
            last_tick_ms: 0,
            last_bar_open_ms: 0,
            last_bar_open_utc: String::new(),
            last_price: 0.0,
            mark_price: 0.0,
            best_bid: 0.0,
            best_ask: 0.0,
            signal_value: 0,
            signal_label: "WARMUP".into(),
            spacing_pct: 0.35,
            effective_tp_pct: 0.30,
            next_order_qty: 0.012,
            next_target_buy_price: 0.0,
            entry_gate_reason: "INIT".into(),
            fast_poll_ms: 0.0,
            last_loop_ms: 0.0,
            last_order_send_ms: 0.0,
            avg_order_send_ms: 0.0,
            last_order_cancel_ms: 0.0,
            avg_order_cancel_ms: 0.0,
            kill_switch: KillSwitchState::Normal,
            shadow_would_buy_count: 0,
            shadow_would_tp_count: 0,
            risk_rejections_count: 0,
            last_error: String::new(),
        }
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum EngineDecision {
    NoAction(String),
    ShadowWouldBuy {
        client_order_id: String,
        price: Decimal,
        qty: Decimal,
    },
    SubmitApprovedOrder(Box<ApprovedOrder>),
    RejectedByRiskGate(RiskRejection),
}

/// Concrete exchange action plan emitted by `plan_live_buy_action` for Canary/Live dispatch.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum LiveBuyAction {
    NoOp(String),
    CancelOrder {
        lot_id: i64,
        client_order_id: String,
        reason: String,
    },
    ReplaceOrder {
        cancel_lot_id: i64,
        cancel_client_order_id: String,
        approved: Box<ApprovedOrder>,
    },
    PlaceOrder(Box<ApprovedOrder>),
}

/// Core event-driven Plan Z1 engine backed by `trading-core`, `risk-gate`, and `ledger-store`.
pub struct Z1RuntimeEngine {
    pub config: RuntimeConfig,
    pub filters: SymbolFilters,
    pub ledger: Arc<LedgerStore>,
    signal: Box<dyn SignalProvider>,
    spacing: Box<dyn SpacingProvider>,
    tp_policy: DynamicTpPolicy,
    pub telemetry: RuntimeTelemetry,
    pub portfolio_cash_usd: Decimal,
    pub portfolio_uni_mmr: Decimal,
    pub long_put_coverage_qty: Decimal,
    pub long_put_markup_strike: Option<Decimal>,
    pub surface_sanity_ok: bool,
    last_shadow_buy_sig: Option<(Decimal, Decimal)>,
    order_send_count: u64,
    order_cancel_count: u64,
    candles_1m: VecDeque<Bar>,
    forming_bar_1m: Option<Bar>,
    pub order_book: OrderBookSnapshot,
}

impl Z1RuntimeEngine {
    pub fn new(
        config: RuntimeConfig,
        filters: SymbolFilters,
        ledger: Arc<LedgerStore>,
    ) -> Result<Self, String> {
        let signal = create_signal_provider(&config.signal_spec).map_err(|e| e.to_string())?;
        let spacing = create_spacing_provider(&config.spacing_spec).map_err(|e| e.to_string())?;
        let tp_policy = create_tp_policy("net_dyn").map_err(|e| e.to_string())?;
        let telemetry = RuntimeTelemetry {
            mode: config.mode,
            running: matches!(config.mode, ExecutionMode::Shadow | ExecutionMode::Paper),
            ..RuntimeTelemetry::default()
        };
        Ok(Self {
            config,
            filters,
            ledger,
            signal,
            spacing,
            tp_policy,
            telemetry,
            portfolio_cash_usd: Decimal::from(1000),
            portfolio_uni_mmr: Decimal::from(10),
            long_put_coverage_qty: Decimal::ZERO,
            long_put_markup_strike: None,
            surface_sanity_ok: true,
            last_shadow_buy_sig: None,
            order_send_count: 0,
            order_cancel_count: 0,
            candles_1m: VecDeque::with_capacity(512),
            forming_bar_1m: None,
            order_book: OrderBookSnapshot::default(),
        })
    }

    /// Update the cached L2 order book snapshot from REST warmup or `depth20@500ms` WS.
    pub fn on_order_book(&mut self, ob: OrderBookSnapshot) {
        if !ob.bids.is_empty() || !ob.asks.is_empty() {
            self.order_book = ob;
        }
    }

    /// Aggregate stored closed 1m bars + live forming tick bar into `1m`, `5m`, or `15m` OHLCV candles.
    #[must_use]
    pub fn aggregated_candles(&self, tf_minutes: i64, limit: usize) -> Vec<Bar> {
        let tf = match tf_minutes {
            5 => 5,
            15 => 15,
            _ => 1,
        };
        let bucket_ms = tf * 60_000;
        let mut out: Vec<Bar> = Vec::with_capacity(self.candles_1m.len() / (tf as usize) + 2);

        let push_bar = |acc: &mut Vec<Bar>, bar: &Bar| {
            let b_open = (bar.open_time_ms / bucket_ms) * bucket_ms;
            if let Some(last) = acc.last_mut() {
                if last.open_time_ms == b_open {
                    last.high = last.high.max(bar.high);
                    last.low = last.low.min(bar.low);
                    last.close = bar.close;
                    last.volume += bar.volume;
                    last.close_time_ms = last.close_time_ms.max(bar.close_time_ms);
                    return;
                }
            }
            acc.push(Bar {
                open_time_ms: b_open,
                open: bar.open,
                high: bar.high,
                low: bar.low,
                close: bar.close,
                volume: bar.volume,
                close_time_ms: b_open + bucket_ms - 1,
            });
        };

        for b in &self.candles_1m {
            push_bar(&mut out, b);
        }
        if let Some(ref forming) = self.forming_bar_1m {
            if self
                .candles_1m
                .back()
                .is_none_or(|last| forming.open_time_ms > last.open_time_ms)
            {
                push_bar(&mut out, forming);
            }
        }
        let max_len = limit.clamp(10, 500);
        if out.len() > max_len {
            out.drain(..out.len() - max_len);
        }
        out
    }

    fn update_forming_bar(&mut self, mid_f: f64, now_ms: i64) {
        if mid_f <= 0.0 || !mid_f.is_finite() {
            return;
        }
        let cur_open = (now_ms / 60_000) * 60_000;
        match &mut self.forming_bar_1m {
            Some(b) if b.open_time_ms == cur_open => {
                b.high = b.high.max(mid_f);
                b.low = b.low.min(mid_f);
                b.close = mid_f;
            }
            slot => {
                *slot = Some(Bar {
                    open_time_ms: cur_open,
                    open: mid_f,
                    high: mid_f,
                    low: mid_f,
                    close: mid_f,
                    volume: 0.0,
                    close_time_ms: cur_open + 59_999,
                });
            }
        }
    }

    pub fn record_order_send_ms(&mut self, ms: f64) {
        let clamped = ms.max(0.0);
        self.telemetry.last_order_send_ms = clamped;
        self.order_send_count = self.order_send_count.saturating_add(1);
        let n = self.order_send_count as f64;
        self.telemetry.avg_order_send_ms += (clamped - self.telemetry.avg_order_send_ms) / n;
    }

    pub fn record_order_cancel_ms(&mut self, ms: f64) {
        let clamped = ms.max(0.0);
        self.telemetry.last_order_cancel_ms = clamped;
        self.order_cancel_count = self.order_cancel_count.saturating_add(1);
        let n = self.order_cancel_count as f64;
        self.telemetry.avg_order_cancel_ms += (clamped - self.telemetry.avg_order_cancel_ms) / n;
    }

    pub fn refresh_dynamic_tp(&mut self) {
        let inv_ratio = self.current_inventory_ratio();
        let cur_sp = self.spacing.current_spacing_pct(inv_ratio);
        self.telemetry.spacing_pct = cur_sp;
        self.telemetry.effective_tp_pct = match self.config.tp_mode {
            TpMode::NetDyn => self.tp_policy.target_net_pct(cur_sp, inv_ratio, 0.0),
            TpMode::Fixed => self.config.tp_net_pct.to_f64().unwrap_or(1.5),
        };
    }

    pub fn format_tp_client_id(&self, lot_id: i64, tp_px: Decimal) -> String {
        let norm = tp_px.normalize().to_string().replace('.', "p");
        let tag = LedgerStore::model_tag(&self.config.signal_spec);
        let cid = format!("{}_{}_X{norm}_TP{lot_id}", self.config.client_prefix, tag);
        if cid.len() <= 36 {
            cid
        } else {
            format!("{}_TP{lot_id}", self.config.client_prefix)
                .chars()
                .take(36)
                .collect()
        }
    }

    #[must_use]
    pub fn build_risk_policy(&self) -> RiskPolicy {
        let eff_cap = self.config.effective_max_open_qty();
        RiskPolicy {
            symbol: self.config.symbol.clone(),
            client_prefix: self.config.client_prefix.clone(),
            zone_low: self.config.zone_low,
            zone_high: self.config.zone_high,
            max_open_qty: eff_cap,
            max_order_qty: eff_cap.max(Decimal::new(20, 2)),
            max_portfolio_loss_usd: self.config.max_portfolio_loss_usd,
            max_carry_wing_loss_usd: Decimal::from(100),
            min_unimmr: Decimal::new(25, 1), // 2.50
            min_available_usd: Decimal::from(50),
            max_feed_stale_ms: self.config.max_feed_stale_ms,
            max_spread_bps: self.config.max_spread_bps,
            enforce_long_put_markup: self.config.enforce_long_put_markup,
            require_armed_signal_for_buy: true,
        }
    }

    pub fn set_kill_switch(&mut self, state: KillSwitchState, reason: &str) {
        self.telemetry.kill_switch = state;
        let _ = self.ledger.append_audit_event(
            self.config.mode.as_str(),
            "KILL_SWITCH",
            "",
            &self.config.symbol,
            &format!("{state:?}"),
            reason,
            "{}",
        );
        let _ = self.ledger.log_event(
            "WARN",
            "KILL_SWITCH",
            &format!("Kill switch -> {state:?}: {reason}"),
        );
    }

    /// Feed a strictly closed 1-minute bar into causal `Hooke 5m` + `ATR spacing`.
    pub fn on_closed_bar(&mut self, bar: &Bar) -> SignalValue {
        let started = Instant::now();
        if self
            .candles_1m
            .back()
            .is_some_and(|last| last.open_time_ms == bar.open_time_ms)
        {
            self.candles_1m.pop_back();
        }
        self.candles_1m.push_back(*bar);
        while self.candles_1m.len() > 500 {
            self.candles_1m.pop_front();
        }
        if self
            .forming_bar_1m
            .as_ref()
            .is_some_and(|f| f.open_time_ms <= bar.open_time_ms)
        {
            self.forming_bar_1m = None;
        }
        let sig = self.signal.on_closed_bar(bar);
        self.spacing.on_closed_bar(bar);
        self.telemetry.last_bar_open_ms = bar.open_time_ms;
        self.telemetry.last_bar_open_utc = DateTime::from_timestamp_millis(bar.open_time_ms)
            .map(|dt| dt.to_rfc3339_opts(SecondsFormat::Secs, true))
            .unwrap_or_default();
        self.telemetry.last_price = bar.close;
        if self.telemetry.mark_price <= 0.0 {
            self.telemetry.mark_price = bar.close;
        }
        self.telemetry.signal_value = sig.as_i8();
        self.telemetry.signal_label = match sig {
            SignalValue::Armed => "ARMED (+1)".into(),
            SignalValue::Paused => "PAUSED (-1)".into(),
            SignalValue::Neutral => "NEUTRAL (0)".into(),
        };
        let inv_ratio = self.current_inventory_ratio();
        let cur_sp = self.spacing.current_spacing_pct(inv_ratio);
        self.telemetry.spacing_pct = cur_sp;
        self.telemetry.effective_tp_pct = match self.config.tp_mode {
            TpMode::NetDyn => self.tp_policy.target_net_pct(cur_sp, inv_ratio, 0.0),
            TpMode::Fixed => self.config.tp_net_pct.to_f64().unwrap_or(1.5),
        };
        self.telemetry.warmed_up = true;
        self.record_processing_latency_ms(started.elapsed().as_secs_f64() * 1000.0);
        sig
    }

    fn record_processing_latency_ms(&mut self, elapsed_ms: f64) {
        let clamped = elapsed_ms.max(0.0);
        self.telemetry.last_loop_ms = clamped;
        self.telemetry.fast_poll_ms = if self.telemetry.fast_poll_ms <= 0.0 {
            clamped
        } else {
            0.85 * self.telemetry.fast_poll_ms + 0.15 * clamped
        };
    }

    fn current_inventory_ratio(&self) -> f64 {
        let open_qty = self
            .ledger
            .summary(self.telemetry.mark_price)
            .map(|s| s.bot_open_qty)
            .unwrap_or(0.0);
        let cap = self
            .config
            .effective_max_open_qty()
            .to_f64()
            .unwrap_or(1.0)
            .max(1e-9);
        (open_qty / cap).clamp(0.0, 1.0)
    }

    fn current_signal_value(&self) -> SignalValue {
        match self.telemetry.signal_value {
            1 => SignalValue::Armed,
            -1 => SignalValue::Paused,
            _ => SignalValue::Neutral,
        }
    }

    /// Watchdog Dead-Man's Switch: engages `SoftKillCarry` automatically if market feed stalls.
    pub fn check_watchdog(&mut self, now_ms: i64) -> bool {
        if !self.telemetry.running || self.telemetry.last_tick_ms <= 0 {
            return false;
        }
        let age = now_ms.saturating_sub(self.telemetry.last_tick_ms);
        if age > self.config.max_feed_stale_ms
            && self.telemetry.kill_switch == KillSwitchState::Normal
        {
            self.set_kill_switch(
                KillSwitchState::SoftKillCarry,
                &format!(
                    "WATCHDOG_STALE_FEED: tick age {age}ms > {}ms",
                    self.config.max_feed_stale_ms
                ),
            );
            self.telemetry.entry_gate_reason = "STALE_FEED_SOFT_KILL".into();
            return true;
        }
        false
    }

    /// Process a real-time WebSocket `BookTicker` frame through `trading-core` + `risk-gate`.
    pub fn on_book_ticker(&mut self, bt: &BookTicker, now_ms: i64) -> EngineDecision {
        let started = Instant::now();
        let decision = self.evaluate_book_ticker(bt, now_ms);
        self.record_processing_latency_ms(started.elapsed().as_secs_f64() * 1000.0);
        decision
    }

    fn evaluate_book_ticker(&mut self, bt: &BookTicker, now_ms: i64) -> EngineDecision {
        self.telemetry.ws_events_total = self.telemetry.ws_events_total.saturating_add(1);
        self.telemetry.last_tick_ms = now_ms;
        self.telemetry.last_tick_utc = Utc::now().to_rfc3339_opts(SecondsFormat::Secs, true);
        self.telemetry.best_bid = bt.bid.to_f64().unwrap_or(0.0);
        self.telemetry.best_ask = bt.ask.to_f64().unwrap_or(0.0);
        let mid = (bt.bid + bt.ask) / Decimal::from(2);
        self.telemetry.mark_price = mid.to_f64().unwrap_or(0.0);
        self.telemetry.last_price = self.telemetry.mark_price;
        self.update_forming_bar(self.telemetry.mark_price, now_ms);

        // Always compute live projected target BUY price so the Market Chart HUD displays
        // the exact pending/projected limit vector even when PAUSED (-1) or read-only.
        let held_lots_preview = self
            .ledger
            .list_lots(Some(&[LotStatus::Holding, LotStatus::OpenTp]))
            .unwrap_or_default();
        let held_entries_preview: Vec<Decimal> = held_lots_preview
            .iter()
            .filter_map(|l| Decimal::from_str(&format!("{:.2}", l.avg_entry_price)).ok())
            .filter(|p| *p > Decimal::ZERO)
            .collect();
        let sp_preview = Decimal::from_str(&format!("{:.4}", self.telemetry.spacing_pct))
            .unwrap_or(Decimal::new(35, 2));
        if let Ok(proj_px) = resolve_target_buy_price(
            &self.filters,
            bt.bid,
            bt.ask,
            sp_preview,
            &held_entries_preview,
        ) {
            self.telemetry.next_target_buy_price = proj_px.to_f64().unwrap_or(0.0);
        }

        if !self.telemetry.running {
            self.telemetry.entry_gate_reason = "STOPPED".into();
            return EngineDecision::NoAction("STOPPED".into());
        }

        // Periodic equity snapshot (every >= 30s or >= 0.25% move) for lifetime Equity vs ETH charts.
        let _ = self.ledger.record_equity_snapshot(
            now_ms,
            self.telemetry.mark_price,
            self.config
                .effective_max_open_qty()
                .to_f64()
                .unwrap_or(0.20),
            self.config.zone_low.to_f64().unwrap_or(1000.0),
            self.config.zone_high.to_f64().unwrap_or(2000.0),
            30_000,
            false,
        );

        if self.config.mode == ExecutionMode::Paper {
            return self.process_paper_tick(bt, mid, now_ms);
        }

        let summary = match self.ledger.summary(self.telemetry.mark_price) {
            Ok(s) => s,
            Err(e) => {
                self.telemetry.last_error = e.to_string();
                return EngineDecision::NoAction("LEDGER_ERROR".into());
            }
        };

        let qty = match compute_safe_order_qty(
            bt.bid,
            &self.filters,
            self.config.base_order_qty,
            self.config.min_notional_usdc,
            self.config.auto_min_notional,
        ) {
            Ok(q) => q,
            Err(e) => return EngineDecision::NoAction(e.to_string()),
        };
        self.telemetry.next_order_qty = qty.to_f64().unwrap_or(0.0);

        let held_lots = self
            .ledger
            .list_lots(Some(&[LotStatus::Holding, LotStatus::OpenTp]))
            .unwrap_or_default();
        let held_entries: Vec<Decimal> = held_lots
            .iter()
            .filter_map(|l| Decimal::from_str(&format!("{:.2}", l.avg_entry_price)).ok())
            .filter(|p| *p > Decimal::ZERO)
            .collect();

        let sp_dec = Decimal::from_str(&format!("{:.4}", self.telemetry.spacing_pct))
            .unwrap_or(Decimal::new(35, 2));
        let target_px =
            match resolve_target_buy_price(&self.filters, bt.bid, bt.ask, sp_dec, &held_entries) {
                Ok(p) if p > Decimal::ZERO => p,
                _ => {
                    self.telemetry.entry_gate_reason = "NO_VALID_BUY_PRICE".into();
                    return EngineDecision::NoAction("NO_VALID_BUY_PRICE".into());
                }
            };

        let (lower_collar, upper_collar) = self
            .filters
            .percent_price_bounds(mid)
            .unwrap_or((Decimal::ZERO, Decimal::ZERO));

        let risk_gate = match RiskGate::new(self.build_risk_policy()) {
            Ok(g) => g,
            Err(e) => return EngineDecision::RejectedByRiskGate(e),
        };

        let portfolio = PortfolioState {
            bot_open_qty: Decimal::from_str(&format!("{:.6}", summary.bot_open_qty))
                .unwrap_or(Decimal::ZERO),
            bot_pending_buy_qty: Decimal::from_str(&format!("{:.6}", summary.bot_pending_buy_qty))
                .unwrap_or(Decimal::ZERO),
            held_spot_inventory_qty: Decimal::ZERO,
            available_cash_usd: self.portfolio_cash_usd,
            segregated_profit_reserve_usd: Decimal::from_str(&format!(
                "{:.4}",
                summary.bot_realized_cashflow.max(0.0)
            ))
            .unwrap_or(Decimal::ZERO),
            uni_mmr: self.portfolio_uni_mmr,
            current_worst_case_loss_usd: Decimal::ZERO,
            long_put_coverage_qty: self.long_put_coverage_qty,
            long_put_markup_strike: self.long_put_markup_strike,
            kill_switch: self.telemetry.kill_switch,
        };

        let market = MarketHealth {
            now_ms,
            last_tick_ms: bt.event_time_ms.max(now_ms),
            bid: bt.bid,
            ask: bt.ask,
            mark_price: mid,
            lower_collar_price: lower_collar,
            upper_collar_price: upper_collar,
            signal: self.current_signal_value(),
            surface_sanity_ok: self.surface_sanity_ok,
        };

        let preview_cid = format!(
            "{}_B206_E{}_SIM_BUY",
            self.config.client_prefix,
            target_px.normalize().to_string().replace('.', "p")
        );
        let worst_case_inc = (target_px - self.config.zone_low).max(Decimal::ZERO) * qty;
        let candidate = CandidateOrder {
            client_order_id: preview_cid.chars().take(36).collect(),
            symbol: self.config.symbol.clone(),
            instrument: OrderInstrument::FuturesLinear,
            side: OrderSide::Buy,
            price: target_px,
            qty,
            time_in_force: TimeInForce::Gtx,
            reduce_only: false,
            incremental_worst_case_loss_usd: worst_case_inc,
        };

        match risk_gate.evaluate_order(candidate, &portfolio, &market) {
            Err(rej) => {
                self.telemetry.risk_rejections_count =
                    self.telemetry.risk_rejections_count.saturating_add(1);
                self.telemetry.entry_gate_reason = format!("{rej:?}");
                EngineDecision::RejectedByRiskGate(rej)
            }
            Ok(approved) => {
                self.telemetry.entry_gate_reason = "RISK_GATE_APPROVED".into();
                match self.config.mode {
                    ExecutionMode::Shadow => {
                        let sig_key = (target_px, qty);
                        if self.last_shadow_buy_sig != Some(sig_key) {
                            self.last_shadow_buy_sig = Some(sig_key);
                            self.telemetry.shadow_would_buy_count =
                                self.telemetry.shadow_would_buy_count.saturating_add(1);
                            let _ = self.ledger.append_audit_event(
                                "SHADOW",
                                "SHADOW_WOULD_BUY",
                                &approved.order().client_order_id,
                                &self.config.symbol,
                                "APPROVED_SHADOW_ONLY",
                                "RiskGate passed; zero live order sent in SHADOW mode",
                                &format!(r#"{{"price":"{target_px}","qty":"{qty}"}}"#),
                            );
                        }
                        EngineDecision::ShadowWouldBuy {
                            client_order_id: approved.order().client_order_id.clone(),
                            price: target_px,
                            qty,
                        }
                    }
                    ExecutionMode::Paper | ExecutionMode::Canary | ExecutionMode::Live => {
                        EngineDecision::SubmitApprovedOrder(Box::new(approved))
                    }
                }
            }
        }
    }

    /// Paper Mode full simulation cycle on live WebSocket ticks (ZERO real orders sent):
    /// passive maker BUY fill -> auto TP posting -> passive maker TP fill -> Realized CF & Analytics.
    fn process_paper_tick(&mut self, bt: &BookTicker, mid: Decimal, now_ms: i64) -> EngineDecision {
        let ask_f = bt.ask.to_f64().unwrap_or(0.0);
        let bid_f = bt.bid.to_f64().unwrap_or(0.0);
        let maker_fee_rate = 0.0002_f64; // conservative 2 bps simulated maker fee
        let mut inventory_changed = false;

        // 1. Check resting simulated OPEN_BUY lots for passive maker fill (ask <= target_buy_price)
        let open_buys = self
            .ledger
            .list_lots(Some(&[LotStatus::OpenBuy]))
            .unwrap_or_default();
        for lot in &open_buys {
            if ask_f > 0.0 && ask_f <= lot.target_buy_price + 1e-9 {
                let qty = lot.target_qty;
                let fill_px = lot.target_buy_price;
                let fee = (qty * fill_px * maker_fee_rate * 10_000.0).round() / 10_000.0;
                let trade = SeenTradeInput {
                    trade_id: format!("PAPER-BUY-{}", lot.lot_id),
                    order_id: lot.buy_order_id.clone(),
                    client_order_id: lot.client_buy_id.clone(),
                    lot_id: lot.lot_id,
                    side: "BUY".into(),
                    qty,
                    price: fill_px,
                    quote_qty: qty * fill_px,
                    commission: fee,
                    realized_pnl: 0.0,
                    is_maker: true,
                    trade_time_ms: now_ms,
                };
                if self.ledger.record_seen_trade(&trade).unwrap_or(false)
                    && self
                        .ledger
                        .mark_buy_filled(lot.lot_id, qty, fill_px, fee)
                        .is_ok()
                {
                    inventory_changed = true;
                    self.refresh_dynamic_tp();
                    let _ = self.ledger.log_event(
                        "INFO",
                        "PAPER_BUY_FILLED",
                        &format!(
                            "Paper Lot #{} BUY filled {:.4} ETH @ {:.2} (fee={:.4})",
                            lot.lot_id, qty, fill_px, fee
                        ),
                    );
                    let _ = self.ledger.append_audit_event(
                        "PAPER",
                        "PAPER_BUY_FILLED",
                        &lot.client_buy_id,
                        &self.config.symbol,
                        "FILLED_PAPER",
                        "Simulated passive maker BUY filled on ask <= limit",
                        &format!(
                            r#"{{"lot_id":{},"price":{fill_px},"qty":{qty}}}"#,
                            lot.lot_id
                        ),
                    );
                }
            }
        }

        // 2. Attach simulated OPEN_TP for any HOLDING lots through RiskGate
        for (lot_id, approved_tp) in self.plan_holding_tp_orders(now_ms) {
            let ord = approved_tp.order();
            let tp_px_f = ord.price.to_f64().unwrap_or(0.0);
            let sim_oid = format!("PAPER-TP-ORD-{lot_id}");
            if self
                .ledger
                .attach_tp_order(lot_id, &ord.client_order_id, &sim_oid, tp_px_f)
                .is_ok()
            {
                let _ = self.ledger.log_event(
                    "INFO",
                    "PAPER_TP_PLACED",
                    &format!(
                        "Paper Lot #{lot_id} TP posted {} @ {:.2}",
                        ord.client_order_id, tp_px_f
                    ),
                );
            }
        }

        // 3. Check resting simulated OPEN_TP lots for passive maker fill (bid >= tp_price)
        let open_tps = self
            .ledger
            .list_lots(Some(&[LotStatus::OpenTp]))
            .unwrap_or_default();
        for lot in &open_tps {
            if bid_f > 0.0 && lot.tp_price > 0.0 && bid_f >= lot.tp_price - 1e-9 {
                let rem = (lot.filled_buy_qty - lot.filled_sell_qty).max(0.0);
                if rem <= 1e-9 {
                    continue;
                }
                let exit_px = lot.tp_price;
                let fee = (rem * exit_px * maker_fee_rate * 10_000.0).round() / 10_000.0;
                let trade = SeenTradeInput {
                    trade_id: format!("PAPER-TP-{}", lot.lot_id),
                    order_id: lot.sell_order_id.clone(),
                    client_order_id: lot.client_sell_id.clone(),
                    lot_id: lot.lot_id,
                    side: "SELL".into(),
                    qty: rem,
                    price: exit_px,
                    quote_qty: rem * exit_px,
                    commission: fee,
                    realized_pnl: (exit_px - lot.avg_entry_price) * rem,
                    is_maker: true,
                    trade_time_ms: now_ms,
                };
                if self.ledger.record_seen_trade(&trade).unwrap_or(false) {
                    if let Ok(realized) = self.ledger.mark_tp_filled(lot.lot_id, rem, exit_px, fee)
                    {
                        inventory_changed = true;
                        self.telemetry.shadow_would_tp_count =
                            self.telemetry.shadow_would_tp_count.saturating_add(1);
                        self.refresh_dynamic_tp();
                        let _ = self.ledger.log_event(
                            "INFO",
                            "PAPER_TP_FILLED",
                            &format!(
                                "Paper Lot #{} TP CLOSED {:.4} ETH @ {:.2} -> Net CF {:+.4} USDC",
                                lot.lot_id, rem, exit_px, realized
                            ),
                        );
                        let _ = self.ledger.append_audit_event(
                            "PAPER",
                            "PAPER_TP_FILLED",
                            &lot.client_sell_id,
                            &self.config.symbol,
                            "CLOSED_PAPER",
                            "Simulated passive maker TP filled on bid >= tp_price",
                            &format!(
                                r#"{{"lot_id":{},"exit_price":{exit_px},"realized_pnl":{realized:.4}}}"#,
                                lot.lot_id
                            ),
                        );
                    }
                }
            }
        }

        if inventory_changed {
            let _ = self.ledger.record_equity_snapshot(
                now_ms,
                self.telemetry.mark_price,
                self.config
                    .effective_max_open_qty()
                    .to_f64()
                    .unwrap_or(0.20),
                self.config.zone_low.to_f64().unwrap_or(1000.0),
                self.config.zone_high.to_f64().unwrap_or(2000.0),
                0,
                true,
            );
        }

        // 4. Plan resting BUY order management using the exact same live risk planner
        match self.plan_live_buy_action(bt, mid, now_ms) {
            LiveBuyAction::NoOp(reason) => EngineDecision::NoAction(reason),
            LiveBuyAction::CancelOrder {
                lot_id,
                client_order_id,
                reason,
            } => {
                let _ = self.ledger.mark_buy_canceled(lot_id);
                let _ = self.ledger.log_event(
                    "INFO",
                    "PAPER_BUY_CANCELED",
                    &format!("Canceled paper BUY {client_order_id}: {reason}"),
                );
                EngineDecision::NoAction(reason)
            }
            LiveBuyAction::ReplaceOrder {
                cancel_lot_id,
                cancel_client_order_id,
                approved,
            } => {
                let _ = self.ledger.mark_buy_canceled(cancel_lot_id);
                let ord = approved.order();
                let px_f = ord.price.to_f64().unwrap_or(0.0);
                let qty_f = ord.qty.to_f64().unwrap_or(0.0);
                let _ = self.ledger.create_open_buy(
                    &ord.client_order_id,
                    &format!("PAPER-BUY-ORD-{now_ms}"),
                    px_f,
                    qty_f,
                    &self.config.signal_spec,
                );
                self.telemetry.shadow_would_buy_count =
                    self.telemetry.shadow_would_buy_count.saturating_add(1);
                let _ = self.ledger.append_audit_event(
                    "PAPER",
                    "PAPER_BUY_REPLACED",
                    &ord.client_order_id,
                    &self.config.symbol,
                    "PLACED_PAPER",
                    &format!("Replaced stale {cancel_client_order_id}"),
                    &format!(r#"{{"price":"{}","qty":"{}"}}"#, ord.price, ord.qty),
                );
                EngineDecision::SubmitApprovedOrder(approved)
            }
            LiveBuyAction::PlaceOrder(approved) => {
                let ord = approved.order();
                let px_f = ord.price.to_f64().unwrap_or(0.0);
                let qty_f = ord.qty.to_f64().unwrap_or(0.0);
                let _ = self.ledger.create_open_buy(
                    &ord.client_order_id,
                    &format!("PAPER-BUY-ORD-{now_ms}"),
                    px_f,
                    qty_f,
                    &self.config.signal_spec,
                );
                self.telemetry.shadow_would_buy_count =
                    self.telemetry.shadow_would_buy_count.saturating_add(1);
                let _ = self.ledger.log_event(
                    "INFO",
                    "PAPER_BUY_PLACED",
                    &format!(
                        "Paper BUY placed {} ({qty_f:.4} ETH @ {px_f:.2})",
                        ord.client_order_id
                    ),
                );
                let _ = self.ledger.append_audit_event(
                    "PAPER",
                    "PAPER_BUY_PLACED",
                    &ord.client_order_id,
                    &self.config.symbol,
                    "PLACED_PAPER",
                    "Simulated maker BUY posted after RiskGate approval",
                    &format!(r#"{{"price":"{}","qty":"{}"}}"#, ord.price, ord.qty),
                );
                EngineDecision::SubmitApprovedOrder(approved)
            }
        }
    }

    /// Compute the exact BUY order action (keep, cancel, replace, or place) gated by `RiskGate`.
    pub fn plan_live_buy_action(
        &mut self,
        bt: &BookTicker,
        mid: Decimal,
        now_ms: i64,
    ) -> LiveBuyAction {
        let open_buys = self
            .ledger
            .list_lots(Some(&[LotStatus::OpenBuy]))
            .unwrap_or_default();

        if !self.telemetry.running {
            self.telemetry.entry_gate_reason = "STOPPED".into();
            return LiveBuyAction::NoOp("STOPPED".into());
        }

        if self.telemetry.kill_switch != KillSwitchState::Normal
            || self.current_signal_value() != SignalValue::Armed
        {
            let reason = if self.telemetry.kill_switch != KillSwitchState::Normal {
                format!("KILL_SWITCH_{:?}", self.telemetry.kill_switch)
            } else {
                format!("SIGNAL_{}", self.telemetry.signal_label)
            };
            self.telemetry.entry_gate_reason = reason.clone();
            if let Some(existing) = open_buys.first() {
                return LiveBuyAction::CancelOrder {
                    lot_id: existing.lot_id,
                    client_order_id: existing.client_buy_id.clone(),
                    reason,
                };
            }
            return LiveBuyAction::NoOp(reason);
        }

        let summary = match self.ledger.summary(self.telemetry.mark_price) {
            Ok(s) => s,
            Err(e) => {
                self.telemetry.last_error = e.to_string();
                return LiveBuyAction::NoOp("LEDGER_ERROR".into());
            }
        };

        let qty = match compute_safe_order_qty(
            bt.bid,
            &self.filters,
            self.config.base_order_qty,
            self.config.min_notional_usdc,
            self.config.auto_min_notional,
        ) {
            Ok(q) => q,
            Err(e) => return LiveBuyAction::NoOp(e.to_string()),
        };
        self.telemetry.next_order_qty = qty.to_f64().unwrap_or(0.0);

        let held_lots = self
            .ledger
            .list_lots(Some(&[LotStatus::Holding, LotStatus::OpenTp]))
            .unwrap_or_default();
        let held_entries: Vec<Decimal> = held_lots
            .iter()
            .filter_map(|l| Decimal::from_str(&format!("{:.2}", l.avg_entry_price)).ok())
            .filter(|p| *p > Decimal::ZERO)
            .collect();

        let sp_dec = Decimal::from_str(&format!("{:.4}", self.telemetry.spacing_pct))
            .unwrap_or(Decimal::new(35, 2));
        let target_px =
            match resolve_target_buy_price(&self.filters, bt.bid, bt.ask, sp_dec, &held_entries) {
                Ok(p) if p > Decimal::ZERO => p,
                _ => {
                    self.telemetry.entry_gate_reason = "NO_VALID_BUY_PRICE".into();
                    if let Some(existing) = open_buys.first() {
                        return LiveBuyAction::CancelOrder {
                            lot_id: existing.lot_id,
                            client_order_id: existing.client_buy_id.clone(),
                            reason: "NO_VALID_BUY_PRICE".into(),
                        };
                    }
                    return LiveBuyAction::NoOp("NO_VALID_BUY_PRICE".into());
                }
            };

        let reprice_threshold = self.filters.tick_size * Decimal::from(2);
        let mut cancel_existing: Option<(i64, String, Decimal)> = None;
        if let Some(existing) = open_buys.first() {
            let ex_px = Decimal::from_str(&format!("{:.4}", existing.target_buy_price))
                .unwrap_or(Decimal::ZERO);
            let ex_qty =
                Decimal::from_str(&format!("{:.6}", existing.target_qty)).unwrap_or(Decimal::ZERO);
            if (target_px - ex_px).abs() < reprice_threshold
                && (qty - ex_qty).abs() < self.filters.step_size
            {
                self.telemetry.entry_gate_reason = format!(
                    "RESTING_BUY ({} @ {:.2})",
                    existing.client_buy_id, existing.target_buy_price
                );
                return LiveBuyAction::NoOp(self.telemetry.entry_gate_reason.clone());
            }
            cancel_existing = Some((existing.lot_id, existing.client_buy_id.clone(), ex_qty));
        }

        let (lower_collar, upper_collar) = self
            .filters
            .percent_price_bounds(mid)
            .unwrap_or((Decimal::ZERO, Decimal::ZERO));

        let risk_gate = match RiskGate::new(self.build_risk_policy()) {
            Ok(g) => g,
            Err(e) => {
                self.telemetry.entry_gate_reason = format!("{e:?}");
                return LiveBuyAction::NoOp(format!("{e:?}"));
            }
        };

        // When replacing an existing OPEN_BUY, subtract its pending qty from committed capacity.
        let replaced_qty = cancel_existing
            .as_ref()
            .map(|(_, _, q)| *q)
            .unwrap_or(Decimal::ZERO);
        let pending_dec = (Decimal::from_str(&format!("{:.6}", summary.bot_pending_buy_qty))
            .unwrap_or(Decimal::ZERO)
            - replaced_qty)
            .max(Decimal::ZERO);

        let portfolio = PortfolioState {
            bot_open_qty: Decimal::from_str(&format!("{:.6}", summary.bot_open_qty))
                .unwrap_or(Decimal::ZERO),
            bot_pending_buy_qty: pending_dec,
            held_spot_inventory_qty: Decimal::ZERO,
            available_cash_usd: self.portfolio_cash_usd,
            segregated_profit_reserve_usd: Decimal::from_str(&format!(
                "{:.4}",
                summary.bot_realized_cashflow.max(0.0)
            ))
            .unwrap_or(Decimal::ZERO),
            uni_mmr: self.portfolio_uni_mmr,
            current_worst_case_loss_usd: Decimal::ZERO,
            long_put_coverage_qty: self.long_put_coverage_qty,
            long_put_markup_strike: self.long_put_markup_strike,
            kill_switch: self.telemetry.kill_switch,
        };

        let market = MarketHealth {
            now_ms,
            last_tick_ms: bt.event_time_ms.max(now_ms),
            bid: bt.bid,
            ask: bt.ask,
            mark_price: mid,
            lower_collar_price: lower_collar,
            upper_collar_price: upper_collar,
            signal: self.current_signal_value(),
            surface_sanity_ok: self.surface_sanity_ok,
        };

        let cid = match self
            .ledger
            .next_client_id("BUY", &self.config.signal_spec, Some(target_px))
        {
            Ok(c) => c,
            Err(e) => {
                self.telemetry.last_error = e.to_string();
                return LiveBuyAction::NoOp("CID_GEN_ERROR".into());
            }
        };
        let worst_case_inc = (target_px - self.config.zone_low).max(Decimal::ZERO) * qty;
        let candidate = CandidateOrder {
            client_order_id: cid,
            symbol: self.config.symbol.clone(),
            instrument: OrderInstrument::FuturesLinear,
            side: OrderSide::Buy,
            price: target_px,
            qty,
            time_in_force: TimeInForce::Gtx,
            reduce_only: false,
            incremental_worst_case_loss_usd: worst_case_inc,
        };

        match risk_gate.evaluate_order(candidate, &portfolio, &market) {
            Err(rej) => {
                self.telemetry.risk_rejections_count =
                    self.telemetry.risk_rejections_count.saturating_add(1);
                self.telemetry.entry_gate_reason = format!("{rej:?}");
                if let Some((lot_id, ex_cid, _)) = cancel_existing {
                    return LiveBuyAction::CancelOrder {
                        lot_id,
                        client_order_id: ex_cid,
                        reason: format!("{rej:?}"),
                    };
                }
                LiveBuyAction::NoOp(format!("{rej:?}"))
            }
            Ok(approved) => {
                self.telemetry.entry_gate_reason = "RISK_GATE_APPROVED".into();
                if let Some((lot_id, ex_cid, _)) = cancel_existing {
                    LiveBuyAction::ReplaceOrder {
                        cancel_lot_id: lot_id,
                        cancel_client_order_id: ex_cid,
                        approved: Box::new(approved),
                    }
                } else {
                    LiveBuyAction::PlaceOrder(Box::new(approved))
                }
            }
        }
    }

    /// Build compile-time sealed `ApprovedOrder` TP sells for all `HOLDING` lots missing an active TP.
    pub fn plan_holding_tp_orders(&mut self, now_ms: i64) -> Vec<(i64, ApprovedOrder)> {
        let holding = self
            .ledger
            .list_lots(Some(&[LotStatus::Holding]))
            .unwrap_or_default();
        if holding.is_empty() {
            return Vec::new();
        }
        let Ok(gate) = RiskGate::new(self.build_risk_policy()) else {
            return Vec::new();
        };
        let mut planned = Vec::new();
        let bid_fallback =
            Decimal::from_str(&format!("{:.2}", self.telemetry.best_bid)).unwrap_or(Decimal::ZERO);

        for lot in holding {
            let rem_f = (lot.filled_buy_qty - lot.filled_sell_qty).max(0.0);
            if rem_f <= 1e-9 || lot.avg_entry_price <= 0.0 {
                continue;
            }
            let Ok(avg_entry) = Decimal::from_str(&format!("{:.4}", lot.avg_entry_price)) else {
                continue;
            };
            let Ok(rem_qty) = Decimal::from_str(&format!("{:.6}", rem_f)) else {
                continue;
            };
            let Ok(filled_buy) = Decimal::from_str(&format!("{:.6}", lot.filled_buy_qty)) else {
                continue;
            };
            let buy_fee =
                Decimal::from_str(&format!("{:.6}", lot.buy_fee_usd)).unwrap_or(Decimal::ZERO);
            let bid = if bid_fallback > Decimal::ZERO {
                bid_fallback
            } else {
                avg_entry
            };
            let Ok(tp_px) = compute_tp_price(
                &self.filters,
                self.config.tp_mode,
                &self.tp_policy,
                avg_entry,
                rem_qty,
                filled_buy,
                buy_fee,
                self.telemetry.effective_tp_pct,
                self.config.tp_net_pct,
                self.config.tp_fee_buffer_pct,
                bid,
            ) else {
                continue;
            };
            let cid = self.format_tp_client_id(lot.lot_id, tp_px);
            let portfolio = PortfolioState {
                bot_open_qty: rem_qty,
                bot_pending_buy_qty: Decimal::ZERO,
                held_spot_inventory_qty: Decimal::ZERO,
                available_cash_usd: self.portfolio_cash_usd,
                segregated_profit_reserve_usd: Decimal::ZERO,
                uni_mmr: self.portfolio_uni_mmr,
                current_worst_case_loss_usd: Decimal::ZERO,
                long_put_coverage_qty: self.long_put_coverage_qty,
                long_put_markup_strike: self.long_put_markup_strike,
                kill_switch: self.telemetry.kill_switch,
            };
            let market = MarketHealth {
                now_ms,
                last_tick_ms: now_ms,
                bid,
                ask: bid + self.filters.tick_size,
                mark_price: bid,
                lower_collar_price: Decimal::ZERO,
                upper_collar_price: Decimal::ZERO,
                signal: self.current_signal_value(),
                surface_sanity_ok: true,
            };
            let candidate = CandidateOrder {
                client_order_id: cid,
                symbol: self.config.symbol.clone(),
                instrument: OrderInstrument::FuturesLinear,
                side: OrderSide::Sell,
                price: tp_px,
                qty: rem_qty,
                time_in_force: TimeInForce::Gtx,
                reduce_only: true,
                incremental_worst_case_loss_usd: Decimal::ZERO,
            };
            if let Ok(approved) = gate.evaluate_order(candidate, &portfolio, &market) {
                planned.push((lot.lot_id, approved));
            }
        }
        planned
    }

    /// Real-time WebSocket fill handler: idempotently records fill, updates SQLite lot state,
    /// and computes exact TP sell intent on BUY fills.
    pub fn on_user_trade_update(
        &mut self,
        upd: &OrderTradeUpdate,
        now_ms: i64,
    ) -> Option<EngineDecision> {
        if !upd.client_order_id.starts_with(&self.config.client_prefix) {
            return None;
        }

        // Handle clean CANCELED / EXPIRED notifications with zero fill
        if matches!(upd.order_status.as_str(), "CANCELED" | "EXPIRED")
            && upd.cumulative_filled_qty <= Decimal::ZERO
        {
            if upd.side.eq_ignore_ascii_case("BUY") {
                if let Ok(Some(lot)) = self.ledger.find_lot_by_client_buy_id(&upd.client_order_id) {
                    if lot.status == "OPEN_BUY" {
                        let _ = self.ledger.mark_buy_canceled(lot.lot_id);
                    }
                }
            } else if upd.side.eq_ignore_ascii_case("SELL") {
                if let Ok(Some(lot)) = self.ledger.find_lot_by_client_sell_id(&upd.client_order_id)
                {
                    if lot.status == "OPEN_TP" {
                        let _ = self.ledger.clear_tp_order(lot.lot_id);
                    }
                }
            }
            return Some(EngineDecision::NoAction(format!(
                "WS_ORDER_{}",
                upd.order_status
            )));
        }

        if upd.order_status != "FILLED" || upd.cumulative_filled_qty <= Decimal::ZERO {
            return None;
        }

        let matched_lot_id = if upd.side.eq_ignore_ascii_case("BUY") {
            self.ledger
                .find_lot_by_client_buy_id(&upd.client_order_id)
                .ok()
                .flatten()
                .map(|l| l.lot_id)
                .unwrap_or(0)
        } else {
            self.ledger
                .find_lot_by_client_sell_id(&upd.client_order_id)
                .ok()
                .flatten()
                .map(|l| l.lot_id)
                .unwrap_or(0)
        };

        let trade = SeenTradeInput {
            trade_id: if upd.trade_id.is_empty() {
                format!("WS-{}-{}", upd.order_id, upd.event_time_ms)
            } else {
                upd.trade_id.clone()
            },
            order_id: upd.order_id.clone(),
            client_order_id: upd.client_order_id.clone(),
            lot_id: matched_lot_id,
            side: upd.side.clone(),
            qty: upd.cumulative_filled_qty.to_f64().unwrap_or(0.0),
            price: upd.avg_price.to_f64().unwrap_or(0.0),
            quote_qty: (upd.avg_price * upd.cumulative_filled_qty)
                .to_f64()
                .unwrap_or(0.0),
            commission: upd.commission.to_f64().unwrap_or(0.0),
            realized_pnl: upd.realized_profit.to_f64().unwrap_or(0.0),
            is_maker: upd.is_maker,
            trade_time_ms: upd.event_time_ms,
        };
        // Strict trade_id idempotency prevents duplicate lot updates on WS reconnect replays.
        match self.ledger.record_seen_trade(&trade) {
            Ok(false) => return Some(EngineDecision::NoAction("DUPLICATE_TRADE_IGNORED".into())),
            Err(e) => {
                self.telemetry.last_error = e.to_string();
                return None;
            }
            Ok(true) => {}
        }

        if upd.side.eq_ignore_ascii_case("BUY") {
            let fill_qty_f = upd.cumulative_filled_qty.to_f64().unwrap_or(0.0);
            let avg_px_f = upd.avg_price.to_f64().unwrap_or(0.0);
            let fee_f = upd.commission.to_f64().unwrap_or(0.0);
            let lot_id = if matched_lot_id > 0 {
                let _ = self
                    .ledger
                    .mark_buy_filled(matched_lot_id, fill_qty_f, avg_px_f, fee_f);
                matched_lot_id
            } else {
                // Adopt & immediately transition to HOLDING if fill arrived ahead of REST receipt
                match self.ledger.create_open_buy(
                    &upd.client_order_id,
                    &upd.order_id,
                    avg_px_f,
                    fill_qty_f,
                    &self.config.signal_spec,
                ) {
                    Ok(new_id) => {
                        let _ = self
                            .ledger
                            .mark_buy_filled(new_id, fill_qty_f, avg_px_f, fee_f);
                        new_id
                    }
                    Err(_) => 0,
                }
            };
            self.refresh_dynamic_tp();
            let _ = self.ledger.log_event(
                "INFO",
                "BUY_FILLED_WS",
                &format!(
                    "Lot #{lot_id} BUY filled via WS {:.4} ETH @ {:.2} (fee={:.4})",
                    fill_qty_f, avg_px_f, fee_f
                ),
            );
            let _ = self.ledger.record_equity_snapshot(
                now_ms,
                avg_px_f,
                self.config
                    .effective_max_open_qty()
                    .to_f64()
                    .unwrap_or(0.20),
                self.config.zone_low.to_f64().unwrap_or(1000.0),
                self.config.zone_high.to_f64().unwrap_or(2000.0),
                0,
                true,
            );

            let bid = Decimal::from_str(&format!("{:.2}", self.telemetry.best_bid))
                .ok()
                .filter(|b| *b > Decimal::ZERO)
                .unwrap_or(upd.avg_price);
            let tp_px = compute_tp_price(
                &self.filters,
                self.config.tp_mode,
                &self.tp_policy,
                upd.avg_price,
                upd.cumulative_filled_qty,
                upd.cumulative_filled_qty,
                upd.commission,
                self.telemetry.effective_tp_pct,
                self.config.tp_net_pct,
                self.config.tp_fee_buffer_pct,
                bid,
            )
            .ok()?;

            let cid = if lot_id > 0 {
                self.format_tp_client_id(lot_id, tp_px)
            } else {
                self.ledger
                    .next_client_id("TP", &self.config.signal_spec, Some(tp_px))
                    .ok()?
            };
            let gate = RiskGate::new(self.build_risk_policy()).ok()?;
            let portfolio = PortfolioState {
                bot_open_qty: upd.cumulative_filled_qty,
                bot_pending_buy_qty: Decimal::ZERO,
                held_spot_inventory_qty: Decimal::ZERO,
                available_cash_usd: self.portfolio_cash_usd,
                segregated_profit_reserve_usd: Decimal::ZERO,
                uni_mmr: self.portfolio_uni_mmr,
                current_worst_case_loss_usd: Decimal::ZERO,
                long_put_coverage_qty: self.long_put_coverage_qty,
                long_put_markup_strike: self.long_put_markup_strike,
                kill_switch: self.telemetry.kill_switch,
            };
            let market = MarketHealth {
                now_ms,
                last_tick_ms: now_ms,
                bid,
                ask: bid + self.filters.tick_size,
                mark_price: bid,
                lower_collar_price: Decimal::ZERO,
                upper_collar_price: Decimal::ZERO,
                signal: self.current_signal_value(),
                surface_sanity_ok: true,
            };
            let tp_candidate = CandidateOrder {
                client_order_id: cid,
                symbol: self.config.symbol.clone(),
                instrument: OrderInstrument::FuturesLinear,
                side: OrderSide::Sell,
                price: tp_px,
                qty: upd.cumulative_filled_qty,
                time_in_force: TimeInForce::Gtx,
                reduce_only: true,
                incremental_worst_case_loss_usd: Decimal::ZERO,
            };
            return Some(
                match gate.evaluate_order(tp_candidate, &portfolio, &market) {
                    Ok(approved) => {
                        self.telemetry.shadow_would_tp_count =
                            self.telemetry.shadow_would_tp_count.saturating_add(1);
                        EngineDecision::SubmitApprovedOrder(Box::new(approved))
                    }
                    Err(rej) => EngineDecision::RejectedByRiskGate(rej),
                },
            );
        }

        if upd.side.eq_ignore_ascii_case("SELL") && matched_lot_id > 0 {
            let sell_qty_f = upd.cumulative_filled_qty.to_f64().unwrap_or(0.0);
            let exit_px_f = upd.avg_price.to_f64().unwrap_or(0.0);
            let fee_f = upd.commission.to_f64().unwrap_or(0.0);
            if let Ok(realized) =
                self.ledger
                    .mark_tp_filled(matched_lot_id, sell_qty_f, exit_px_f, fee_f)
            {
                self.refresh_dynamic_tp();
                let _ = self.ledger.log_event(
                    "INFO",
                    "TP_FILLED_WS",
                    &format!(
                        "Lot #{matched_lot_id} TP CLOSED via WS {:.4} ETH @ {:.2} -> Net CF {:+.4} USDC",
                        sell_qty_f, exit_px_f, realized
                    ),
                );
                let _ = self.ledger.record_equity_snapshot(
                    now_ms,
                    exit_px_f,
                    self.config
                        .effective_max_open_qty()
                        .to_f64()
                        .unwrap_or(0.20),
                    self.config.zone_low.to_f64().unwrap_or(1000.0),
                    self.config.zone_high.to_f64().unwrap_or(2000.0),
                    0,
                    true,
                );
                return Some(EngineDecision::NoAction(format!(
                    "TP_CLOSED_LOT_{matched_lot_id}"
                )));
            }
        }

        None
    }
}
