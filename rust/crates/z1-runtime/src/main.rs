use std::path::PathBuf;

use clap::Parser;
use exchange_binance::AccountType;
use z1_runtime::{start_runtime_server, ExecutionMode, RuntimeLaunchConfig};

#[derive(Debug, Parser)]
#[command(
    name = "z1-engine",
    about = "Standalone Rust Core Execution Runtime for Plan Z1 (WebSocket + RiskGate + Paper/Canary/Live Dispatcher + Sci-Fi Orbital War Room UI)"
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

    /// Optional read-only source SQLite DB to seed/mirror history from (auto-detects data/live_z1/state.db in shadow/paper)
    #[arg(long)]
    seed_from_db: Option<PathBuf>,

    /// Periodic read-only mirror sync interval in seconds (Shadow mode only; 0 disables periodic sync)
    #[arg(long, default_value_t = 10)]
    mirror_sync_sec: u64,

    /// Optional path to `ovca-brain-mcp` binary for read-only VSA recall and opt-in memory admission
    #[arg(long)]
    brain_mcp_bin: Option<PathBuf>,
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    tracing_subscriber::fmt()
        .with_env_filter(
            tracing_subscriber::EnvFilter::try_from_default_env()
                .unwrap_or_else(|_| tracing_subscriber::EnvFilter::new("info")),
        )
        .init();

    let cli = Cli::parse();
    let resolved_brain =
        z1_runtime::ovca_brain::OvcaBrainBridge::resolve_for_cli(cli.brain_mcp_bin);
    let resolved_brain_path = resolved_brain.status().binary_path.map(PathBuf::from);
    let running = start_runtime_server(RuntimeLaunchConfig {
        mode: cli.mode,
        account_type: AccountType::parse(&cli.account_type)?,
        host: cli.host,
        port: cli.port,
        data_dir: cli.data_dir,
        symbol: cli.symbol,
        canary_max_qty: cli.canary_max_qty,
        offline: cli.offline,
        seed_from_db: cli.seed_from_db,
        live_mirror_sync_sec: cli.mirror_sync_sec,
        brain_mcp_bin: resolved_brain_path,
    })
    .await?;

    running.wait_for_ctrl_c().await;
    Ok(())
}
