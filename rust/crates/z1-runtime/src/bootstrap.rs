use std::net::SocketAddr;
use std::path::PathBuf;
use std::str::FromStr;
use std::sync::Arc;
use std::time::{Duration, Instant};

use chrono::{SecondsFormat, Utc};
use exchange_binance::{
    spawn_public_market_stream, AccountType, BinanceClient, BookTicker, ExchangeVenue,
    MarketWsEvent,
};
use ledger_store::LedgerStore;
use rust_decimal::Decimal;
use tokio::sync::{mpsc, oneshot};
use tracing::{info, warn};
use trading_core::SymbolFilters;

use crate::config::{ExecutionMode, RuntimeConfig};
use crate::dispatcher::{execute_live_buy_tick, reconcile_with_venue};
use crate::engine::Z1RuntimeEngine;
use crate::ovca_brain::OvcaBrainBridge;
use crate::server::{build_router, AppState};

#[derive(Debug, Clone)]
pub struct RuntimeLaunchConfig {
    pub mode: ExecutionMode,
    pub account_type: AccountType,
    pub host: String,
    pub port: u16,
    pub data_dir: PathBuf,
    pub symbol: String,
    pub canary_max_qty: String,
    pub offline: bool,
    pub seed_from_db: Option<PathBuf>,
    pub live_mirror_sync_sec: u64,
    pub brain_mcp_bin: Option<PathBuf>,
}

impl Default for RuntimeLaunchConfig {
    fn default() -> Self {
        Self {
            mode: ExecutionMode::Shadow,
            account_type: AccountType::PortfolioMargin,
            host: "127.0.0.1".into(),
            port: 8789,
            data_dir: PathBuf::from("data/live_z1_rust_shadow"),
            symbol: "ETHUSDC".into(),
            canary_max_qty: "0.10".into(),
            offline: false,
            seed_from_db: None,
            live_mirror_sync_sec: 10,
            brain_mcp_bin: None,
        }
    }
}

pub struct RunningServer {
    pub addr: SocketAddr,
    pub state: Arc<AppState>,
    shutdown_tx: Option<oneshot::Sender<()>>,
    server_task: tokio::task::JoinHandle<()>,
}

impl RunningServer {
    pub async fn wait_for_ctrl_c(mut self) {
        let _ = tokio::signal::ctrl_c().await;
        info!("Shutdown signal received; zeroizing RAM credentials & flushing WAL...");
        self.shutdown().await;
    }

    pub async fn shutdown(&mut self) {
        if let Some(tx) = self.shutdown_tx.take() {
            let _ = tx.send(());
        }
        let _ = (&mut self.server_task).await;
    }

    pub fn trigger_shutdown(&mut self) {
        if let Some(tx) = self.shutdown_tx.take() {
            let _ = tx.send(());
        }
    }
}

fn default_ethusdc_filters(symbol: &str) -> SymbolFilters {
    SymbolFilters {
        symbol: symbol.to_string(),
        tick_size: Decimal::new(1, 2),
        step_size: Decimal::new(1, 3),
        min_qty: Decimal::new(1, 3),
        min_notional: Decimal::from(20),
        pct_up: Decimal::new(105, 2),
        pct_down: Decimal::new(95, 2),
        quote_asset: "USDC".into(),
    }
}

/// Start the full standalone Plan Z1 Rust engine, Binance WebSocket streams,
/// serialized Live Dispatcher, Watchdog, and Axum War Room server.
/// Shared by both `z1-engine` CLI binary and `z1-desktop` Tauri v2 desktop app.
pub async fn start_runtime_server(
    launch: RuntimeLaunchConfig,
) -> Result<RunningServer, Box<dyn std::error::Error + Send + Sync>> {
    let mut cfg = RuntimeConfig {
        mode: launch.mode,
        symbol: launch.symbol.trim().to_ascii_uppercase(),
        ..RuntimeConfig::default()
    };
    if let Ok(cap) = Decimal::from_str(&launch.canary_max_qty) {
        if cap > Decimal::ZERO {
            cfg.canary_max_open_qty = cap;
        }
    }

    let db_path = launch.data_dir.join("state.db");
    let ledger = Arc::new(LedgerStore::open(&db_path, &cfg.client_prefix)?);

    // Safe read-only SQLite online backup sync from legacy live DB (`data/live_z1/state.db`)
    // so Shadow/Paper immediately reflect real closed lots, 14+ open TP ladder, equity history,
    // capital base, and sector heatmap without ever writing to Python's live state.db.
    let resolved_seed_db: Option<PathBuf> = launch.seed_from_db.clone().or_else(|| {
        if matches!(launch.mode, ExecutionMode::Shadow | ExecutionMode::Paper) {
            let candidate = PathBuf::from("data/live_z1/state.db");
            if candidate.exists() {
                return Some(candidate);
            }
        }
        None
    });
    let mut synced_source_label = String::new();
    let mut initial_sync_utc = String::new();
    if let Some(ref src_db) = resolved_seed_db {
        let should_seed = match launch.mode {
            ExecutionMode::Shadow => true,
            ExecutionMode::Paper => ledger.lot_count().unwrap_or(0) == 0,
            ExecutionMode::Canary | ExecutionMode::Live => false,
        };
        if should_seed {
            match ledger.sync_from_readonly_source(src_db) {
                Ok(true) => {
                    synced_source_label = src_db.display().to_string();
                    initial_sync_utc = Utc::now().to_rfc3339_opts(SecondsFormat::Secs, true);
                    info!(
                        src = %synced_source_label,
                        lots = ledger.lot_count().unwrap_or(0),
                        mode = launch.mode.as_str(),
                        "Synced historical ledger snapshot from legacy DB (read-only online backup)"
                    );
                }
                Ok(false) => {}
                Err(err) => warn!(
                    src = %src_db.display(),
                    "Legacy DB read-only sync skipped due to error: {err}"
                ),
            }
        } else if src_db.exists() {
            synced_source_label = src_db.display().to_string();
        }
    }

    let pub_client = BinanceClient::new_public(launch.account_type, &cfg.client_prefix)?;

    let filters = if launch.offline {
        default_ethusdc_filters(&cfg.symbol)
    } else {
        match pub_client.fetch_symbol_filters(&cfg.symbol).await {
            Ok(f) => f,
            Err(e) => {
                warn!("Using fallback filters (exchangeInfo fetch failed: {e})");
                default_ethusdc_filters(&cfg.symbol)
            }
        }
    };

    let mut engine = Z1RuntimeEngine::new(cfg.clone(), filters, ledger)?;
    engine.telemetry.seed_source_db = synced_source_label.clone();
    engine.telemetry.last_db_sync_utc = initial_sync_utc;

    if !launch.offline {
        match pub_client.fetch_order_book_depth(&cfg.symbol, 20).await {
            Ok(ob) => {
                info!(
                    bids = ob.bids.len(),
                    asks = ob.asks.len(),
                    "Warmed up live L2 order book snapshot from Binance Futures"
                );
                engine.on_order_book(ob);
            }
            Err(e) => warn!("Warmup L2 orderbook fetch failed: {e}"),
        }
        match pub_client.fetch_klines_1m(&cfg.symbol, 450).await {
            Ok(bars) if bars.len() > 1 => {
                let now_ms = Utc::now().timestamp_millis();
                let mut fed = 0usize;
                for (idx, bar) in bars.iter().enumerate() {
                    let is_last = idx + 1 == bars.len();
                    if is_last && (bar.close_time_ms <= 0 || bar.close_time_ms >= now_ms) {
                        continue;
                    }
                    engine.on_closed_bar(bar);
                    fed += 1;
                }
                info!(
                    bars = fed,
                    last_bar_open_utc = %engine.telemetry.last_bar_open_utc,
                    signal = %engine.telemetry.signal_label,
                    spacing_pct = engine.telemetry.spacing_pct,
                    "Warmed up Hooke 5m + ATR spacing + live OHLCV buffer from Binance 1m klines"
                );
            }
            Ok(_) => warn!("Warmup returned fewer than 2 bars"),
            Err(e) => warn!("Warmup klines fetch failed: {e}"),
        }
    }

    let brain = Arc::new(if launch.brain_mcp_bin.is_some() {
        OvcaBrainBridge::with_optional_binary(launch.brain_mcp_bin.clone())
    } else {
        OvcaBrainBridge::from_env()
    });
    let state = AppState::new_with_account_type_and_brain(engine, launch.account_type, brain);

    if !launch.offline && state.ovca_brain.status().available {
        let state_brain = Arc::clone(&state);
        tokio::spawn(async move {
            state_brain.ovca_brain.warm_up().await;
            if state_brain.ovca_brain.status().connected {
                info!("Warmed up read-only OVCA Core Brain MCP bridge (0 API quota)");
            }
        });
    }

    if !launch.offline {
        let (ws_tx, mut ws_rx) = mpsc::channel::<MarketWsEvent>(256);
        let _ws_handle = spawn_public_market_stream(pub_client.endpoints(), &cfg.symbol, ws_tx);
        let latest_bt = Arc::new(std::sync::Mutex::new(None::<BookTicker>));

        let state_ws = Arc::clone(&state);
        let latest_bt_ws = Arc::clone(&latest_bt);
        tokio::spawn(async move {
            while let Some(ev) = ws_rx.recv().await {
                let mut eng = state_ws.engine.lock().expect("engine mutex");
                let now_ms = Utc::now().timestamp_millis();
                match ev {
                    MarketWsEvent::Connected { url } => {
                        if url.contains("kline_1m") {
                            eng.telemetry.ws_kline_connected = true;
                        } else if url.contains("depth") {
                            eng.telemetry.ws_depth_connected = true;
                        } else {
                            eng.telemetry.ws_connected = true;
                        }
                        info!(%url, "Market WS connected");
                    }
                    MarketWsEvent::Disconnected { reason } => {
                        if reason.contains("kline_1m") {
                            eng.telemetry.ws_kline_connected = false;
                        } else if reason.contains("depth") {
                            eng.telemetry.ws_depth_connected = false;
                        } else {
                            eng.telemetry.ws_connected = false;
                        }
                        warn!(%reason, "Market WS disconnected");
                    }
                    MarketWsEvent::BookTicker(bt) => {
                        *latest_bt_ws.lock().expect("bt mutex") = Some(bt.clone());
                        let _ = eng.on_book_ticker(&bt, now_ms);
                    }
                    MarketWsEvent::DepthSnapshot(ob) => {
                        eng.on_order_book(ob);
                    }
                    MarketWsEvent::ClosedKline1m(bar) => {
                        let sig = eng.on_closed_bar(&bar);
                        eng.telemetry.closed_bars_ws =
                            eng.telemetry.closed_bars_ws.saturating_add(1);
                        let _ = eng.ledger.log_event(
                            "INFO",
                            "BAR_1M_CLOSED",
                            &format!(
                                "1m bar {} closed @ {:.2} | signal={} | spacing={:.4}%",
                                eng.telemetry.last_bar_open_utc,
                                bar.close,
                                eng.telemetry.signal_label,
                                eng.telemetry.spacing_pct
                            ),
                        );
                        info!(
                            bar_open_utc = %eng.telemetry.last_bar_open_utc,
                            close = bar.close,
                            signal = sig.as_i8(),
                            spacing = eng.telemetry.spacing_pct,
                            closed_bars_ws = eng.telemetry.closed_bars_ws,
                            "Closed 1m bar processed"
                        );
                    }
                }
            }
        });

        let state_exec = Arc::clone(&state);
        let latest_bt_exec = Arc::clone(&latest_bt);
        tokio::spawn(async move {
            let mut last_reconcile = Instant::now() - Duration::from_secs(60);
            loop {
                let (cadence_ms, refresh_sec, sends_live, is_running) = {
                    let eng = state_exec.engine.lock().expect("engine mutex");
                    (
                        (eng.config.poll_interval_sec * 1000.0).clamp(150.0, 5000.0) as u64,
                        eng.config.account_refresh_sec.clamp(2.0, 30.0),
                        eng.config.mode.sends_live_orders(),
                        eng.telemetry.running,
                    )
                };
                tokio::time::sleep(Duration::from_millis(cadence_ms)).await;

                if !sends_live {
                    continue;
                }
                let client_opt = state_exec
                    .signed_client
                    .lock()
                    .expect("client mutex")
                    .clone();
                let Some(cli) = client_opt else {
                    continue;
                };

                let now_ms = Utc::now().timestamp_millis();
                if last_reconcile.elapsed() >= Duration::from_secs_f64(refresh_sec) {
                    match reconcile_with_venue(&state_exec.engine, cli.as_ref(), now_ms).await {
                        Ok(rep) => {
                            state_exec.update_exchange_cache(rep.account, rep.owned_open_orders);
                        }
                        Err(err) => warn!("Periodic reconcile error: {err}"),
                    }
                    last_reconcile = Instant::now();
                }

                if is_running {
                    let bt_opt = latest_bt_exec.lock().expect("bt mutex").clone();
                    if let Some(bt) = bt_opt {
                        if let Err(err) =
                            execute_live_buy_tick(&state_exec.engine, cli.as_ref(), &bt, now_ms)
                                .await
                        {
                            warn!("Live execution tick warning: {err}");
                        }
                    }
                }
            }
        });

        let state_wd = Arc::clone(&state);
        tokio::spawn(async move {
            let mut ticker = tokio::time::interval(Duration::from_secs(1));
            loop {
                ticker.tick().await;
                let now_ms = Utc::now().timestamp_millis();
                let mut eng = state_wd.engine.lock().expect("engine mutex");
                eng.check_watchdog(now_ms);
            }
        });
    }

    // Periodic read-only mirror sync in Shadow mode so open orders, closed lots, and equity history
    // track the live Python state.db in near real-time without ever contending for a write lock.
    if launch.mode == ExecutionMode::Shadow && launch.live_mirror_sync_sec > 0 {
        if let Some(src_db) = resolved_seed_db {
            let state_sync = Arc::clone(&state);
            let interval_sec = launch.live_mirror_sync_sec.clamp(5, 120);
            tokio::spawn(async move {
                let mut ticker = tokio::time::interval(Duration::from_secs(interval_sec));
                ticker.tick().await; // skip immediate tick (already synced at boot)
                loop {
                    ticker.tick().await;
                    let ledger_ref = {
                        let eng = state_sync.engine.lock().expect("engine mutex");
                        Arc::clone(&eng.ledger)
                    };
                    let src_clone = src_db.clone();
                    let sync_res = tokio::task::spawn_blocking(move || {
                        ledger_ref.sync_from_readonly_source(&src_clone)
                    })
                    .await;
                    if let Ok(Ok(true)) = sync_res {
                        let mut eng = state_sync.engine.lock().expect("engine mutex");
                        eng.telemetry.last_db_sync_utc =
                            Utc::now().to_rfc3339_opts(SecondsFormat::Secs, true);
                    }
                }
            });
        }
    }

    let app = build_router(Arc::clone(&state));
    let bind_addr: SocketAddr = format!("{}:{}", launch.host, launch.port).parse()?;
    let listener = tokio::net::TcpListener::bind(bind_addr).await?;
    let local_addr = listener.local_addr()?;

    info!(
        addr = %local_addr,
        mode = cfg.mode.as_str(),
        account_type = launch.account_type.as_str(),
        symbol = %cfg.symbol,
        db = %db_path.display(),
        "Starting Rust z1-engine standalone server"
    );

    let (shutdown_tx, shutdown_rx) = oneshot::channel::<()>();
    let server_task = tokio::spawn(async move {
        let _ = axum::serve(listener, app)
            .with_graceful_shutdown(async move {
                let _ = shutdown_rx.await;
            })
            .await;
    });

    Ok(RunningServer {
        addr: local_addr,
        state,
        shutdown_tx: Some(shutdown_tx),
        server_task,
    })
}
