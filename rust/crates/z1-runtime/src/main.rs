use std::net::SocketAddr;
use std::path::PathBuf;
use std::str::FromStr;
use std::sync::Arc;
use std::time::{Duration, Instant};

use chrono::Utc;
use clap::Parser;
use exchange_binance::{
    spawn_public_market_stream, AccountType, BinanceClient, BookTicker, ExchangeVenue,
    MarketWsEvent,
};
use ledger_store::LedgerStore;
use rust_decimal::Decimal;
use tokio::sync::mpsc;
use tracing::{info, warn};
use trading_core::SymbolFilters;
use z1_runtime::{
    build_router, execute_live_buy_tick, reconcile_with_venue, AppState, ExecutionMode,
    RuntimeConfig, Z1RuntimeEngine,
};

#[derive(Debug, Parser)]
#[command(
    name = "z1-engine",
    about = "Standalone Rust Core Execution Runtime for Plan Z1 (WebSocket + RiskGate + Paper/Canary/Live Dispatcher + Embedded War Room UI)"
)]
struct Cli {
    #[arg(long, value_enum, default_value_t = ExecutionMode::Shadow)]
    mode: ExecutionMode,

    #[arg(long, default_value = "PORTFOLIO_MARGIN")]
    account_type: String,

    #[arg(long, default_value = "127.0.0.1")]
    host: String,

    #[arg(long, default_value_t = 8789)]
    port: u16,

    #[arg(long, default_value = "data/live_z1")]
    data_dir: PathBuf,

    #[arg(long, default_value = "ETHUSDC")]
    symbol: String,

    #[arg(long, default_value = "0.10")]
    canary_max_qty: String,

    #[arg(long, default_value_t = false)]
    offline: bool,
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

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    tracing_subscriber::fmt()
        .with_env_filter(
            tracing_subscriber::EnvFilter::try_from_default_env()
                .unwrap_or_else(|_| tracing_subscriber::EnvFilter::new("info")),
        )
        .init();

    let cli = Cli::parse();
    let acct_type = AccountType::parse(&cli.account_type)?;
    let mut cfg = RuntimeConfig {
        mode: cli.mode,
        symbol: cli.symbol.trim().to_ascii_uppercase(),
        ..RuntimeConfig::default()
    };
    if let Ok(cap) = Decimal::from_str(&cli.canary_max_qty) {
        if cap > Decimal::ZERO {
            cfg.canary_max_open_qty = cap;
        }
    }

    let db_path = cli.data_dir.join("state.db");
    let ledger = Arc::new(LedgerStore::open(&db_path, &cfg.client_prefix)?);
    let pub_client = BinanceClient::new_public(acct_type, &cfg.client_prefix)?;

    let filters = if cli.offline {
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

    if !cli.offline {
        match pub_client.fetch_klines_1m(&cfg.symbol, 300).await {
            Ok(bars) if bars.len() > 1 => {
                // Feed strictly closed historical bars (drop any currently forming bar)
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
                    "Warmed up Hooke 5m + ATR spacing from Binance 1m klines"
                );
            }
            Ok(_) => warn!("Warmup returned fewer than 2 bars"),
            Err(e) => warn!("Warmup klines fetch failed: {e}"),
        }
    }

    let state = AppState::new_with_account_type(engine, acct_type);

    if !cli.offline {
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
                        } else {
                            eng.telemetry.ws_connected = true;
                        }
                        info!(%url, "Market WS connected");
                    }
                    MarketWsEvent::Disconnected { reason } => {
                        if reason.contains("kline_1m") {
                            eng.telemetry.ws_kline_connected = false;
                        } else {
                            eng.telemetry.ws_connected = false;
                        }
                        warn!(%reason, "Market WS disconnected");
                    }
                    MarketWsEvent::BookTicker(bt) => {
                        *latest_bt_ws.lock().expect("bt mutex") = Some(bt.clone());
                        let _ = eng.on_book_ticker(&bt, now_ms);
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

        // Serialized Canary/Live async order dispatcher & periodic reconcile loop.
        // Never sends orders unless `mode.sends_live_orders()` AND user logged in with RAM keys.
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

    let app = build_router(Arc::clone(&state));
    let addr: SocketAddr = format!("{}:{}", cli.host, cli.port).parse()?;
    info!(
        %addr,
        mode = cfg.mode.as_str(),
        account_type = acct_type.as_str(),
        symbol = %cfg.symbol,
        db = %db_path.display(),
        "Starting Rust z1-engine standalone server"
    );

    let listener = tokio::net::TcpListener::bind(addr).await?;
    axum::serve(listener, app)
        .with_graceful_shutdown(async {
            let _ = tokio::signal::ctrl_c().await;
            info!("Shutdown signal received; zeroizing RAM credentials & flushing WAL...");
        })
        .await?;

    Ok(())
}
