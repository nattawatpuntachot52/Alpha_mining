param(
    [ValidateSet("shadow", "paper", "canary", "live")]
    [string]$Mode = "shadow",
    [ValidateSet("PORTFOLIO_MARGIN", "STANDARD", "TESTNET")]
    [string]$AccountType = "PORTFOLIO_MARGIN",
    [string]$BindHost = "127.0.0.1",
    [int]$Port = 8789,
    [string]$DataDir = "",
    [string]$SeedFromDb = "",
    [int]$MirrorSyncSec = 10,
    [string]$Symbol = "ETHUSDC",
    [string]$CanaryMaxQty = "0.10",
    [switch]$Rebuild,
    [switch]$Detached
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

$ExePath = Join-Path $RepoRoot "rust\desktop\target\release\z1-desktop.exe"
if ($Rebuild -or -not (Test-Path $ExePath)) {
    Write-Host "[z1-desktop] Building native Rust Tauri v2 app (z1-desktop.exe)..." -ForegroundColor Cyan
    cargo build --manifest-path rust/desktop/Cargo.toml --release
    if ($LASTEXITCODE -ne 0) {
        throw "cargo build --manifest-path rust/desktop/Cargo.toml --release failed with exit code $LASTEXITCODE"
    }
}

if ([string]::IsNullOrWhiteSpace($SeedFromDb) -and ($Mode -eq "shadow" -or $Mode -eq "paper")) {
    $DefaultLiveDb = Join-Path $RepoRoot "data\live_z1\state.db"
    if (Test-Path $DefaultLiveDb) {
        $SeedFromDb = $DefaultLiveDb
    }
}

Write-Host "[z1-desktop] Launching Plan Z1 Orbital Command ($ExePath) [mode=$Mode, acct=$AccountType, http://${BindHost}:${Port}, data=$DataDir, seed=$SeedFromDb]" -ForegroundColor Green
$ArgsList = @(
    "--mode", $Mode,
    "--account-type", $AccountType,
    "--host", $BindHost,
    "--port", $Port.ToString(),
    "--data-dir", $DataDir,
    "--symbol", $Symbol,
    "--canary-max-qty", $CanaryMaxQty,
    "--mirror-sync-sec", $MirrorSyncSec.ToString()
)
if (-not [string]::IsNullOrWhiteSpace($SeedFromDb)) {
    $ArgsList += @("--seed-from-db", $SeedFromDb)
}
if ($Detached) {
    Start-Process -FilePath $ExePath -ArgumentList $ArgsList -WorkingDirectory $RepoRoot
} else {
    Start-Process -FilePath $ExePath -ArgumentList $ArgsList -WorkingDirectory $RepoRoot -Wait
}
