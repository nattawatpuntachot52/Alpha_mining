use std::str::FromStr;
use std::sync::Arc;
use std::time::Instant;

use chrono::{DateTime, SecondsFormat, Utc};
use exchange_binance::{BookTicker, OrderTradeUpdate};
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
    pub entry_gate_reason: String,
    pub fast_poll_ms: f64,
    pub last_loop_ms: f64,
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
            entry_gate_reason: "INIT".into(),
            fast_poll_ms: 0.0,
            last_loop_ms: 0.0,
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
        })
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

        if !self.telemetry.running {
            self.telemetry.entry_gate_reason = "STOPPED".into();
            return EngineDecision::NoAction("STOPPED".into());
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

    /// Real-time WebSocket fill handler: idempotently records fill & computes exact TP sell intent.
    pub fn on_user_trade_update(
        &mut self,
        upd: &OrderTradeUpdate,
        now_ms: i64,
    ) -> Option<EngineDecision> {
        if !upd.client_order_id.starts_with(&self.config.client_prefix) {
            return None;
        }
        if upd.order_status != "FILLED" || upd.cumulative_filled_qty <= Decimal::ZERO {
            return None;
        }

        let trade = SeenTradeInput {
            trade_id: if upd.trade_id.is_empty() {
                format!("WS-{}-{}", upd.order_id, upd.event_time_ms)
            } else {
                upd.trade_id.clone()
            },
            order_id: upd.order_id.clone(),
            client_order_id: upd.client_order_id.clone(),
            lot_id: 0,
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
            let bid = Decimal::from_str(&format!("{:.2}", self.telemetry.best_bid))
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

            let cid = self
                .ledger
                .next_client_id("TP", &self.config.signal_spec, Some(tp_px))
                .ok()?;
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

        None
    }
}
