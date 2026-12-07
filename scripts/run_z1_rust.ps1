param(
    [ValidateSet("shadow", "paper", "canary", "live")]
    [string]$Mode = "shadow",
    [ValidateSet("PORTFOLIO_MARGIN", "STANDARD", "TESTNET")]
    [string]$AccountType = "PORTFOLIO_MARGIN",
    [string]$BindHost = "127.0.0.1",
    [int]$Port = 8789,
    [string]$DataDir = "",
    [string]$Symbol = "ETHUSDC",
    [string]$CanaryMaxQty = "0.10",
    [switch]$Rebuild
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

if ([string]::IsNullOrWhiteSpace($DataDir)) {
    switch ($Mode) {
        "shadow" { $DataDir = "data/live_z1_rust_shadow" }
        "paper"  { $DataDir = "data/live_z1_rust_paper" }
        "canary" { $DataDir = "data/live_z1_rust_canary" }
        "live"   { $DataDir = "data/live_z1" }
    }
}

$ExePath = Join-Path $RepoRoot "rust\target\release\z1-engine.exe"
if ($Rebuild -or -not (Test-Path $ExePath)) {
    Write-Host "[z1-rust] Building release binary z1-engine.exe (--locked)..." -ForegroundColor Cyan
    cargo build --manifest-path rust/Cargo.toml --release --bin z1-engine --locked
    if ($LASTEXITCODE -ne 0) {
        throw "cargo build --release failed with exit code $LASTEXITCODE"
    }
}

Write-Host "[z1-rust] Launching $ExePath (mode=$Mode, acct=$AccountType, http://${BindHost}:${Port}, data=$DataDir)" -ForegroundColor Green
& $ExePath --mode $Mode --account-type $AccountType --host $BindHost --port $Port --data-dir $DataDir --symbol $Symbol --canary-max-qty $CanaryMaxQty
