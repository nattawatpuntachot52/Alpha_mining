"""Self-contained Financial Battlefield Command UI & Sector Heatmap Dashboard for Plan Z1."""

from __future__ import annotations

import json


def render_dashboard_html(csrf_token: str = "") -> str:
    """Return 100% self-contained single-page Tactical Command Deck HTML (zero external CDN)."""
    csrf_literal = json.dumps(str(csrf_token))
    html = """<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='5' fill='%230f141b' stroke='%23e5a93c' stroke-width='2'/%3E%3Ctext x='16' y='21' text-anchor='middle' font-family='monospace' font-weight='bold' font-size='15' fill='%23e5a93c'%3EZ1%3C/text%3E%3C/svg%3E">
<title>Plan Z1 · B-206 signal · Hooke spring 5m</title>
<style>
  :root {
    --void: #080b0f;
    --hull: #0f141b;
    --console: #151c26;
    --console-hover: #1b2431;
    --recess: #0a0e14;
    --seam: rgba(214, 224, 238, 0.09);
    --seam-strong: rgba(214, 224, 238, 0.18);
    --ink: #eef2f7;
    --ink-2: #a9b6c9;
    --ink-3: #7f8fa6;
    --brass: #e5a93c;
    --brass-ink: #120d04;
    --brass-tint: rgba(229, 169, 60, 0.14);
    --brass-seam: rgba(229, 169, 60, 0.45);
    --ally: #2ec27e;
    --ally-tint: rgba(46, 194, 126, 0.13);
    --ally-seam: rgba(46, 194, 126, 0.42);
    --hostile: #e05252;
    --hostile-tint: rgba(224, 82, 82, 0.14);
    --hostile-seam: rgba(224, 82, 82, 0.45);
    --radar: #3abff8;
    --radar-tint: rgba(58, 191, 248, 0.13);
    --radar-seam: rgba(58, 191, 248, 0.42);
    --font-ui: "Segoe UI", "Noto Sans Thai", -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    --font-mono: "Cascadia Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    --r-panel: 6px;
    --r-ctrl: 4px;
    --z-sticky: 20;
    --z-tooltip: 50;
  }

  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body {
    background: var(--void);
    color: var(--ink);
    font-family: var(--font-ui);
    font-size: 13px;
    line-height: 1.45;
    min-height: 100vh;
    -webkit-font-smoothing: antialiased;
  }

  .num, .mono { font-family: var(--font-mono); font-variant-numeric: tabular-nums; }
  .hidden { display: none !important; }
  .pos { color: var(--ally); }
  .neg { color: var(--hostile); }
  .brass-txt { color: var(--brass); }
  .radar-txt { color: var(--radar); }
  .muted { color: var(--ink-2); }
  .dim { color: var(--ink-3); }

  /* Focus ring */
  button:focus-visible, input:focus-visible, select:focus-visible {
    outline: 2px solid var(--brass);
    outline-offset: 1px;
  }

  /* Layout Shell */
  .shell { max-width: 1480px; margin: 0 auto; padding: 14px 16px 28px; }
  .panel {
    background: var(--hull);
    border: 1px solid var(--seam);
    border-radius: var(--r-panel);
    padding: 14px 16px;
  }
  .panel-tight { padding: 10px 14px; }
  .inset-box {
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    padding: 10px 12px;
  }

  /* Grid Helpers */
  .g2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
  .g3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
  .g4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
  .g5 { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; }
  .g-asymmetric { display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr); gap: 12px; }
  .g-sector { display: grid; grid-template-columns: minmax(0, 1.08fr) minmax(0, 1.24fr); gap: 12px; align-items: start; }
  @media (max-width: 1200px) {
    .g5 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .g4, .g3, .g-asymmetric, .g-sector { grid-template-columns: 1fr; }
  }
  @media (max-width: 780px) {
    .g5, .g2 { grid-template-columns: 1fr; }
    .shell { padding: 10px; }
  }

  /* Command Header */
  .cmd-bar {
    position: sticky;
    top: 0;
    z-index: var(--z-sticky);
    background: var(--hull);
    border-bottom: 1px solid var(--seam-strong);
    padding: 8px 16px;
  }
  .cmd-bar-inner {
    max-width: 1480px;
    margin: 0 auto;
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    justify-content: space-between;
  }
  .brand-cluster { display: flex; align-items: center; gap: 9px; flex-wrap: nowrap; min-width: 0; }
  .brand-mark {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 auto;
    width: 28px;
    height: 28px;
    border-radius: var(--r-ctrl);
    background: var(--brass-tint);
    border: 1px solid var(--brass-seam);
    color: var(--brass);
    font-family: var(--font-mono);
    font-weight: 800;
    font-size: 12px;
    letter-spacing: 0.03em;
  }
  .cmd-title { font-size: 14px; font-weight: 700; margin: 0; letter-spacing: -0.01em; white-space: nowrap; }
  .cmd-sub { font-size: 11px; color: var(--ink-2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

  /* Primary View Switcher (2 Dashboards) */
  .view-switch {
    display: inline-flex;
    background: var(--recess);
    border: 1px solid var(--seam-strong);
    border-radius: var(--r-ctrl);
    padding: 2px;
    gap: 2px;
    flex: 0 0 auto;
  }
  .view-btn {
    border: 1px solid transparent;
    background: transparent;
    color: var(--ink-2);
    padding: 5px 10px;
    border-radius: 3px;
    font-family: var(--font-ui);
    font-size: 11.5px;
    font-weight: 700;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
    transition: background 150ms ease, color 150ms ease, border-color 150ms ease;
  }
  .view-btn:hover { color: var(--ink); background: var(--console); }
  .view-btn.active {
    background: var(--brass-tint);
    color: var(--brass);
    border-color: var(--brass-seam);
  }
  .view-pill-cnt {
    font-family: var(--font-mono);
    font-size: 10px;
    padding: 1px 5px;
    border-radius: 999px;
    background: var(--console);
    color: var(--ink-2);
  }
  .view-btn.active .view-pill-cnt { background: rgba(229, 169, 60, 0.22); color: var(--brass); }

  /* Badges */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 3px 9px;
    border-radius: 999px;
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 700;
    border: 1px solid var(--seam-strong);
    background: var(--console);
    color: var(--ink-2);
    white-space: nowrap;
  }
  .badge .dot { width: 6px; height: 6px; border-radius: 999px; background: currentColor; }
  .badge.run { border-color: var(--ally-seam); color: var(--ally); background: var(--ally-tint); }
  .badge.stop { border-color: var(--brass-seam); color: var(--brass); background: var(--brass-tint); }
  .badge.iso { border-color: var(--radar-seam); color: var(--radar); background: var(--radar-tint); }
  .badge.danger { border-color: var(--hostile-seam); color: var(--hostile); background: var(--hostile-tint); }
  .badge.fast { border-color: var(--brass-seam); color: var(--brass); background: var(--brass-tint); }

  @keyframes pulseBeacon {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.35; }
  }
  .badge.run .dot { animation: pulseBeacon 1.6s ease-in-out infinite; }
  @media (prefers-reduced-motion: reduce) {
    .badge.run .dot { animation: none; }
    * { transition: none !important; }
  }

  /* Buttons */
  .btn-row { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .btn {
    border: 1px solid var(--seam-strong);
    background: var(--console);
    color: var(--ink);
    padding: 6px 10px;
    border-radius: var(--r-ctrl);
    font-family: var(--font-ui);
    font-weight: 600;
    font-size: 11.5px;
    cursor: pointer;
    transition: border-color 140ms ease, background 140ms ease, color 140ms ease;
    white-space: nowrap;
  }
  .btn:hover:not(:disabled) { border-color: var(--brass-seam); background: var(--console-hover); }
  .btn:active:not(:disabled) { transform: translateY(1px); }
  .btn:disabled { opacity: 0.42; cursor: not-allowed; }
  .btn-brass {
    background: var(--brass);
    border-color: var(--brass);
    color: var(--brass-ink);
    font-weight: 700;
  }
  .btn-brass:hover:not(:disabled) { background: #f0b954; border-color: #f0b954; color: var(--brass-ink); }
  .btn-start {
    background: var(--ally-tint);
    border-color: var(--ally-seam);
    color: var(--ally);
  }
  .btn-start:hover:not(:disabled) { background: rgba(46, 194, 126, 0.22); border-color: var(--ally); }
  .btn-stop {
    background: var(--brass-tint);
    border-color: var(--brass-seam);
    color: var(--brass);
  }
  .btn-stop:hover:not(:disabled) { background: rgba(229, 169, 60, 0.22); border-color: var(--brass); }
  .btn-danger {
    background: var(--hostile-tint);
    border-color: var(--hostile-seam);
    color: #fca5a5;
  }
  .btn-danger:hover:not(:disabled) { background: rgba(224, 82, 82, 0.24); border-color: var(--hostile); }
  .btn-sm { padding: 4px 9px; font-size: 11px; }
  .chip-btn {
    border: 1px solid var(--seam-strong);
    background: var(--recess);
    color: var(--ink-2);
    padding: 4px 9px;
    border-radius: var(--r-ctrl);
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    transition: border-color 140ms ease, color 140ms ease, background 140ms ease;
  }
  .chip-btn:hover { border-color: var(--brass-seam); color: var(--brass); background: var(--brass-tint); }
  .chip-btn.active { border-color: var(--brass); color: var(--brass); background: var(--brass-tint); }

  /* Inputs */
  .field { margin-bottom: 10px; }
  .field label {
    display: block;
    font-size: 11px;
    color: var(--ink-2);
    margin-bottom: 4px;
    font-weight: 600;
  }
  .field input, .field select, .ctrl-input, .ctrl-sel {
    width: 100%;
    padding: 7px 9px;
    border-radius: var(--r-ctrl);
    border: 1px solid var(--seam-strong);
    background: var(--recess);
    color: var(--ink);
    font-size: 12px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
  }
  .field input::placeholder, .ctrl-input::placeholder { color: var(--ink-3); opacity: 1; }
  .ctrl-sel { width: auto; padding: 5px 8px; }
  .ctrl-input { width: 88px; padding: 5px 8px; }

  /* Alerts */
  .alert {
    padding: 9px 12px;
    border-radius: var(--r-ctrl);
    font-size: 12px;
    margin-bottom: 12px;
    border: 1px solid var(--hostile-seam);
    background: var(--hostile-tint);
    color: #fecaca;
  }
  .toast-ok {
    padding: 8px 12px;
    border-radius: var(--r-ctrl);
    font-size: 12px;
    margin-bottom: 12px;
    border: 1px solid var(--ally-seam);
    background: var(--ally-tint);
    color: #bbf7d0;
  }

  /* Battlefield Corridor Strip (Signature #1) */
  .corridor-panel { margin-bottom: 12px; }
  .corridor-head {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
  }
  .corridor-price-block { display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; }
  .mark-hero {
    font-family: var(--font-mono);
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--ink);
    font-variant-numeric: tabular-nums;
  }
  .corridor-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--ink-2);
  }
  .corridor-track-wrap {
    position: relative;
    height: 44px;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    overflow: hidden;
  }
  .corridor-track-wrap canvas { width: 100%; height: 100%; display: block; }
  .corridor-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 6px;
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--ink-3);
  }

  /* KPI Strip */
  .kpi-strip {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 10px;
    margin-bottom: 12px;
  }
  @media (max-width: 1200px) { .kpi-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  @media (max-width: 700px) { .kpi-strip { grid-template-columns: 1fr; } }
  .kpi-card {
    background: var(--hull);
    border: 1px solid var(--seam);
    border-radius: var(--r-panel);
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 4px;
  }
  .kpi-card.emphasis { border-color: var(--brass-seam); background: #12171f; }
  .kpi-label {
    font-size: 11px;
    color: var(--ink-2);
    font-weight: 600;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
  }
  .kpi-label > span:first-child { overflow: hidden; text-overflow: ellipsis; }
  .kpi-label > span:last-child { flex: 0 0 auto; white-space: nowrap; }
  .kpi-val {
    font-family: var(--font-mono);
    font-size: 19px;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.01em;
  }
  .kpi-sub {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--ink-3);
    font-variant-numeric: tabular-nums;
  }
  .meter-track {
    width: 100%;
    height: 6px;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: 999px;
    overflow: hidden;
    margin: 4px 0 2px;
  }
  .meter-fill {
    height: 100%;
    width: 0%;
    background: var(--brass);
    transition: width 220ms ease;
  }
  .meter-fill.hot { background: var(--hostile); }

  /* Slim Single-Row Fire Control & Telemetry Ribbon */
  .fire-ribbon {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 12px;
    padding: 9px 14px;
  }
  .tel-inline {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 12px;
    font-family: var(--font-mono);
    font-size: 11.5px;
    color: var(--ink-2);
  }
  .tel-inline b { color: var(--ink); font-weight: 700; }
  .fire-inline {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
  }
  .cap-jump-btn {
    border: 1px solid var(--brass-seam);
    background: var(--brass-tint);
    color: var(--brass);
    padding: 1px 7px;
    border-radius: 3px;
    font-family: var(--font-mono);
    font-size: 10.5px;
    font-weight: 700;
    cursor: pointer;
    transition: background 140ms ease, border-color 140ms ease;
  }
  .cap-jump-btn:hover { background: rgba(229, 169, 60, 0.24); border-color: var(--brass); }
  .cap-log-settings {
    max-height: 220px;
    overflow-y: auto;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    padding: 8px 10px;
    font-family: var(--font-mono);
    font-size: 11.5px;
    color: var(--ink-2);
  }
  .sec-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 10px;
  }
  .sec-title { font-size: 13px; font-weight: 700; color: var(--ink); margin: 0; }
  .sec-sub { font-size: 11px; color: var(--ink-3); font-family: var(--font-mono); }

  .cap-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    margin-top: 8px;
  }
  .cap-log {
    margin-top: 10px;
    max-height: 76px;
    overflow-y: auto;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    padding: 6px 8px;
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--ink-2);
  }
  .cap-log-row {
    display: flex;
    justify-content: space-between;
    gap: 10px;
    padding: 2px 0;
    border-bottom: 1px dashed var(--seam);
  }
  .cap-log-row:last-child { border-bottom: none; }

  .telemetry-pills {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
    margin-bottom: 10px;
  }
  @media (max-width: 780px) { .telemetry-pills { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  .tel-cell {
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    padding: 7px 9px;
  }
  .tel-k { font-size: 10px; color: var(--ink-3); text-transform: uppercase; letter-spacing: 0.04em; }
  .tel-v { font-family: var(--font-mono); font-size: 13px; font-weight: 700; color: var(--ink); margin-top: 2px; }

  .fire-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    padding-top: 8px;
    border-top: 1px solid var(--seam);
  }
  .fire-grp { display: inline-flex; align-items: center; gap: 5px; font-size: 11px; color: var(--ink-2); }

  /* Charts */
  .chart-panel {
    background: var(--hull);
    border: 1px solid var(--seam);
    border-radius: var(--r-panel);
    padding: 12px 14px;
  }
  .canvas-box { width: 100%; height: 185px; position: relative; }
  .canvas-box canvas { width: 100%; height: 100%; display: block; }
  .canvas-sector { width: 100%; height: 520px; position: relative; }
  .canvas-sector canvas { width: 100%; height: 100%; display: block; cursor: crosshair; }

  /* Sector Tooltip */
  .sector-tip {
    position: absolute;
    z-index: var(--z-tooltip);
    pointer-events: none;
    background: var(--console);
    border: 1px solid var(--brass-seam);
    border-radius: var(--r-ctrl);
    padding: 9px 11px;
    min-width: 210px;
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--ink);
    line-height: 1.55;
  }

  /* Tables & Tabs */
  .tab-strip { display: flex; gap: 6px; flex-wrap: wrap; }
  .tab-btn {
    border: 1px solid var(--seam);
    background: var(--recess);
    color: var(--ink-2);
    padding: 6px 12px;
    border-radius: var(--r-ctrl);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: border-color 140ms ease, color 140ms ease, background 140ms ease;
  }
  .tab-btn:hover { color: var(--ink); border-color: var(--seam-strong); }
  .tab-btn.active {
    background: var(--brass-tint);
    color: var(--brass);
    border-color: var(--brass-seam);
  }

  .tbl-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 12px; }
  th, td {
    padding: 7px 9px;
    border-bottom: 1px solid var(--seam);
    text-align: left;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  th {
    color: var(--ink-3);
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    background: var(--recess);
  }
  tbody tr:hover { background: var(--console); }

  .log-list {
    max-height: 270px;
    overflow-y: auto;
    font-family: var(--font-mono);
    font-size: 11.5px;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: var(--r-ctrl);
    padding: 8px 10px;
  }
  .log-item {
    display: flex;
    gap: 10px;
    align-items: baseline;
    padding: 5px 2px;
    border-bottom: 1px dashed var(--seam);
    line-height: 1.45;
  }
  .log-item:last-child { border-bottom: none; }

  /* Sector Table Intensity Mini Bar */
  .zone-bar-bg {
    width: 48px;
    height: 7px;
    background: var(--recess);
    border: 1px solid var(--seam);
    border-radius: 2px;
    overflow: hidden;
    display: inline-block;
    vertical-align: middle;
  }
  .sector-tbl th, .sector-tbl td { padding: 6px 7px; font-size: 11.5px; }
  .zone-bar-fill { height: 100%; display: block; }
  .tier-tag {
    display: inline-block;
    padding: 1px 6px;
    border-radius: 3px;
    font-size: 10px;
    font-weight: 700;
    font-family: var(--font-mono);
  }
  .tier-HOT { background: var(--brass-tint); color: var(--brass); border: 1px solid var(--brass-seam); }
  .tier-HIGH { background: var(--ally-tint); color: var(--ally); border: 1px solid var(--ally-seam); }
  .tier-ACTIVE { background: var(--radar-tint); color: var(--radar); border: 1px solid var(--radar-seam); }
  .tier-PENDING { background: var(--console); color: var(--ink-3); border: 1px solid var(--seam); }

  /* Mini Sector Preview Strip on Command Deck */
  .mini-radar-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 12px;
    background: var(--console);
    border: 1px solid var(--seam-strong);
    border-radius: var(--r-panel);
    padding: 10px 14px;
  }

  /* Login View */
  .login-shell { max-width: 780px; margin: 28px auto; }
  .login-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    padding-bottom: 12px;
    margin-bottom: 14px;
    border-bottom: 1px solid var(--seam);
  }
</style>
</head>
<body>

<div id="loginWrap" class="shell">
  <div id="loginView" class="panel login-shell">
    <div class="login-head">
      <div class="brand-cluster">
        <span class="brand-mark">Z1</span>
        <div>
          <h1 class="cmd-title" style="font-size:17px;">Plan Z1 · B-206 signal · Hooke spring 5m</h1>
          <div class="cmd-sub">ETHUSDC Perpetual Command Deck · โซน 1,000–2,000 · Keep-Alive Limit Post-Only (GTX)</div>
        </div>
      </div>
      <span class="badge iso">MANAGED_ONLY</span>
    </div>
    <p class="muted" style="margin:0 0 14px 0;font-size:12.5px;max-width:70ch;">
      ศูนย์บัญชาการแยกอิสระ 100%: ไม่ยุ่งกับออเดอร์อื่นในบัญชี, เก็บ API Key เฉพาะใน RAM ของเซสชันนี้,
      พร้อมระบบจัดการต้นทุนบอทและแผนที่ความเข้มข้นโซนราคา (Sector Heatmap)
    </p>
    <div id="loginErr" class="alert hidden"></div>
    <form id="loginForm">
      <div class="g3">
        <div class="field">
          <label>Account Mode</label>
          <select id="accountType">
            <option value="PORTFOLIO_MARGIN">Binance Portfolio Margin (PAPI)</option>
            <option value="STANDARD">Binance Standard USD-M (FAPI)</option>
            <option value="TESTNET">Binance USD-M Testnet</option>
          </select>
        </div>
        <div class="field">
          <label>โหมดขนาดไม้ (Order Sizing Mode)</label>
          <select id="autoMinNotional">
            <option value="true">Min Notional (USDC)</option>
            <option value="false">Base Lot (ETH)</option>
          </select>
        </div>
        <div class="field">
          <label>ความเร็วส่ง / ถอดออเดอร์ (Fast Loop)</label>
          <select id="pollInterval">
            <option value="0.25">0.25s (Ultra Fast)</option>
            <option value="0.5" selected>0.50s (Fast · แนะนำ)</option>
            <option value="1.0">1.00s (Standard)</option>
            <option value="2.0">2.00s (Calm)</option>
          </select>
        </div>
      </div>
      <div class="g2">
        <div class="field"><label>Binance API Key</label><input id="apiKey" type="text" autocomplete="off" placeholder="กรอก Binance API Key"></div>
        <div class="field"><label>Binance API Secret</label><input id="apiSecret" type="password" autocomplete="off" placeholder="กรอก Binance API Secret"></div>
      </div>
      <div class="g5">
        <div class="field"><label>Symbol</label><input id="symbol" value="ETHUSDC"></div>
        <div class="field"><label>Zone Low</label><input id="zoneLow" type="number" step="1" value="1000"></div>
        <div class="field"><label>Zone High</label><input id="zoneHigh" type="number" step="1" value="2000"></div>
        <div class="field"><label>Max Bot Cap (ETH)</label><input id="maxOpenQty" type="number" step="0.01" value="0.20"></div>
        <div class="field"><label>ต้นทุนบอท (Capital USDC)</label><input id="loginCapitalUsdc" type="number" step="10" value="750"></div>
      </div>
      <div class="g5">
        <div class="field"><label>Base Lot (ETH)</label><input id="baseOrderQty" type="number" step="0.001" value="0.012"></div>
        <div class="field"><label>Min Notional (USDC)</label><input id="minNotional" type="number" step="0.5" value="20.5"></div>
        <div class="field">
          <label>โหมด TP (TP Policy)</label>
          <select id="tpMode">
            <option value="net_dyn" selected>Dynamic TP (B-206 net_dyn)</option>
            <option value="fixed">Fixed TP (%)</option>
          </select>
        </div>
        <div class="field"><label>Fixed TP Target (%)</label><input id="tpNetPct" type="number" step="0.1" value="1.5"></div>
        <div class="field"><label>Maker Buffer (%)</label><input id="tpBufferPct" type="number" step="0.01" value="0.05"></div>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:6px;">
        <button id="loginBtn" type="submit" class="btn btn-brass">เข้าสู่สมรภูมิ · เชื่อมต่อ API</button>
      </div>
    </form>
  </div>
</div>

<div id="dashView" class="hidden">
  <header class="cmd-bar">
    <div class="cmd-bar-inner">
      <div class="brand-cluster">
        <span class="brand-mark">Z1</span>
        <div>
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <h1 id="dashTitle" class="cmd-title">Plan Z1 · B-206 signal · ETHUSDC</h1>
            <span id="runBadge" class="badge stop"><span class="dot"></span>PAUSED</span>
            <span id="sigBadge" class="badge">SIGNAL: -</span>
            <span id="modeBadge" class="badge iso">PORTFOLIO_MARGIN</span>
          </div>
          <div id="marketLine" class="cmd-sub mono" style="margin-top:2px;">Mark: - | Bid / Ask: - | Gate: -</div>
        </div>
      </div>

      <nav class="view-switch" aria-label="Dashboard views">
        <button id="navCommand" class="view-btn active" type="button">
          สมรภูมิหลัก
        </button>
        <button id="navSectors" class="view-btn" type="button">
          โซนรบเข้มข้น
          <span id="navSectorCnt" class="view-pill-cnt">0</span>
        </button>
        <button id="navSettings" class="view-btn" type="button">
          ตั้งค่า (ทุน &amp; Margin)
        </button>
      </nav>

      <div class="btn-row">
        <button id="btnStart" class="btn btn-start" type="button">เริ่มรัน</button>
        <button id="btnStop" class="btn btn-stop" type="button">หยุด</button>
        <button id="btnCancelOwned" class="btn btn-danger" type="button">ถอดออเดอร์บอท</button>
        <button id="btnLogout" class="btn" type="button">ออกระบบ</button>
      </div>
    </div>
  </header>

  <main class="shell">
    <div id="dashErr" class="alert hidden"></div>
    <div id="dashNotice" class="toast-ok hidden"></div>

    <!-- ==================== VIEW 1: COMMAND DECK ==================== -->
    <section id="viewCommand">
      <!-- Tactical Battlefield Corridor Strip -->
      <div class="panel corridor-panel">
        <div class="corridor-head">
          <div class="corridor-price-block">
            <span id="heroMarkPx" class="mark-hero">0.00</span>
            <span class="badge iso" id="heroSpread">BID - / ASK -</span>
            <span class="badge" id="heroGate">GATE: -</span>
          </div>
          <div class="corridor-meta">
            <span id="heroSpacing">Spacing: -</span>
            <span id="heroTp">TP: -</span>
            <span id="heroNextQty">Next Shot: - ETH</span>
            <span id="heroTickTime">Tick: -</span>
          </div>
        </div>
        <div class="corridor-track-wrap">
          <canvas id="chartCorridor"></canvas>
        </div>
        <div class="corridor-foot">
          <span id="corridorLeft">แนวรับโซน: 1,000 USDC</span>
          <span>จุดทอง = ไม้เปิดถือครอง (Active Lots) · เส้นฟ้า = ราคาตลาดปัจจุบัน (Mark) · จุดเขียว = Bid รอรับ</span>
          <span id="corridorRight">แนวต้านโซน: 2,000 USDC</span>
        </div>
      </div>

      <!-- 5 Tactical Combat KPIs -->
      <div class="kpi-strip">
        <div class="kpi-card">
          <div class="kpi-label"><span>คลังบัญชี (Exchange Equity)</span><span class="dim mono" id="accModeTag">-</span></div>
          <div id="accEquity" class="kpi-val">-</div>
          <div id="accWalletLine" class="kpi-sub">-</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label"><span>กระสุนพร้อมยิง (Available)</span><span class="dim mono">EXCHANGE</span></div>
          <div id="accAvail" class="kpi-val">-</div>
          <div id="accPosLine" class="kpi-sub">-</div>
        </div>
        <div class="kpi-card emphasis">
          <div class="kpi-label">
            <span>กระสุนบอท · Bot Open / Cap</span>
            <button id="capBaseTag" class="cap-jump-btn" type="button" title="ไปที่หน้าตั้งค่าเพื่อเพิ่มต้นทุนบอท">ทุนบอท $750 ⚙</button>
          </div>
          <div id="botQty" class="kpi-val">0.000 / 0.200 ETH</div>
          <div class="meter-track"><div id="capFill" class="meter-fill"></div></div>
          <div id="botUtilLine" class="kpi-sub">-</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label"><span>แนวรบคงค้าง (Unrealized MTM)</span><span class="dim mono" id="holdTpTag">0H · 0TP</span></div>
          <div id="botUpnl" class="kpi-val">+0.00 USDC</div>
          <div id="botMtmLine" class="kpi-sub">Total MTM: +0.00 USDC</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label"><span>กระแสเงินสดเก็บเกี่ยว (Realized CF)</span><span class="pos mono" id="closedCntTag">0 closed</span></div>
          <div id="botRealized" class="kpi-val">+0.00 USDC</div>
          <div id="botBetaLine" class="kpi-sub">Beta: - | Signal: -</div>
        </div>
      </div>

      <!-- Compact Single-Row Fire Control & Latency Ribbon -->
      <div class="panel fire-ribbon">
        <div class="tel-inline">
          <span class="badge fast" id="speedModeBadge">0.50s LOOP</span>
          <span>Poll <b id="spdPoll">- ms</b></span>
          <span>Loop <b id="spdLoop">- ms</b></span>
          <span>Send <b id="spdSend">- ms</b></span>
          <span>Cancel <b id="spdCancel">- ms</b></span>
        </div>
        <div class="fire-inline">
          <div class="fire-grp">
            <span>ไม้:</span>
            <select id="liveSizeMode" class="ctrl-sel">
              <option value="true">Notional (USDC)</option>
              <option value="false">Base Lot (ETH)</option>
            </select>
            <input id="liveSizeVal" class="ctrl-input" type="number" step="0.001" style="width:68px;">
          </div>
          <div class="fire-grp">
            <span>TP:</span>
            <select id="liveTpMode" class="ctrl-sel">
              <option value="net_dyn">Dyn (net_dyn)</option>
              <option value="fixed">Fixed (%)</option>
            </select>
            <input id="liveTpPct" class="ctrl-input" type="number" step="0.1" style="width:54px;">
          </div>
          <button id="btnSaveSizing" class="btn btn-brass btn-sm" type="button">บันทึกค่า</button>
          <div class="fire-grp">
            <span>Loop:</span>
            <select id="liveSpeedSel" class="ctrl-sel">
              <option value="0.25">0.25s</option>
              <option value="0.5">0.50s</option>
              <option value="1">1.00s</option>
              <option value="2">2.00s</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Mini Sector Radar Banner -> 1-click jump to Dashboard #2 -->
      <div class="mini-radar-bar">
        <div style="display:flex;flex-wrap:wrap;align-items:center;gap:14px;">
          <span class="badge fast">SECTOR RADAR</span>
          <span class="mono" style="font-size:12px;">โซนรบเข้มข้นสุด (POC): <b id="miniPocLabel" class="brass-txt">-</b></span>
          <span class="mono" style="font-size:12px;">โซนทำเงินสูงสุด: <b id="miniTopCfLabel" class="pos">-</b></span>
          <span class="mono" style="font-size:12px;">คลังถือครองหนาสุด: <b id="miniHoldLabel" class="radar-txt">-</b></span>
        </div>
        <button id="btnJumpSectors" class="btn btn-sm" type="button">เปิดแผนที่โซนรบเต็มจอ →</button>
      </div>

      <!-- 6 Combat Performance Charts -->
      <div class="g3" style="margin-bottom:12px;">
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Weekly Realized Cashflow</span><span id="subWeekly" class="sec-sub">Mean: $0.00/wk</span></div>
          <div class="canvas-box"><canvas id="chartWeekly"></canvas></div>
        </div>
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Accumulated Realized CF</span><span id="subAccCf" class="sec-sub">Closed Profit Only</span></div>
          <div class="canvas-box"><canvas id="chartAccCf"></canvas></div>
        </div>
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Equity Returns vs ETH</span><span id="subEqEth" class="sec-sub">Bot (Cyan) vs ETH (Brass) · $750</span></div>
          <div class="canvas-box"><canvas id="chartEqEth"></canvas></div>
        </div>
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Capital Utilization</span><span id="subCapUtil" class="sec-sub">Inv Cost + Pending vs Base</span></div>
          <div class="canvas-box"><canvas id="chartCapUtil"></canvas></div>
        </div>
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Executed Trading Volume</span><span id="subVol" class="sec-sub">BUY / SELL Turnover</span></div>
          <div class="canvas-box"><canvas id="chartVolume"></canvas></div>
        </div>
        <div class="chart-panel">
          <div class="sec-head"><span class="sec-title">Beta &amp; Exposure Telemetry</span><span id="subBeta" class="sec-sub">vs ETH Benchmark</span></div>
          <div class="g2" style="gap:8px;margin-bottom:8px;">
            <div class="inset-box">
              <div class="kpi-label">Realized Beta</div>
              <div id="kpiRealBeta" class="kpi-val brass-txt" style="font-size:20px;margin-top:3px;">0.000</div>
              <div id="kpiSamples" class="kpi-sub">0 samples</div>
            </div>
            <div class="inset-box">
              <div class="kpi-label">Instant Exposure Beta</div>
              <div id="kpiInstBeta" class="kpi-val radar-txt" style="font-size:20px;margin-top:3px;">0.000</div>
              <div id="kpiCorr" class="kpi-sub">Corr: 0.000</div>
            </div>
          </div>
          <div id="kpiVolFees" class="kpi-sub" style="line-height:1.65;">-</div>
        </div>
      </div>

      <!-- Order & Execution Ledger -->
      <div class="panel">
        <div class="sec-head">
          <div class="tab-strip">
            <button id="tabActive" class="tab-btn active" type="button">Active Order</button>
            <button id="tabOrdering" class="tab-btn" type="button">Ordering</button>
            <button id="tabHistory" class="tab-btn" type="button">History</button>
            <button id="tabEvents" class="tab-btn" type="button">Event Log</button>
          </div>
          <span id="ledgerBadge" class="badge">0 Active · 0 Ordering · 0 History</span>
        </div>

        <div id="paneActive" class="tbl-wrap">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
            <span class="muted" style="font-size:12px;">ไม้ที่ถือครองอยู่จริงในพอร์ต (HOLDING / OPEN_TP) · คลิก "ปิด Limit (&gt;ทุน)" เพื่อตั้งขายชิด Ask เหนือทุน</span>
            <button id="btnEarlyExitRecovered" class="btn btn-sm" type="button">ปิด Limit ไม้เกิน/กู้คืน (&gt;ทุน)</button>
          </div>
          <table>
            <thead>
              <tr><th>Lot</th><th>Entry Time</th><th>Model</th><th>Entry Price</th><th>Qty (ETH)</th><th>TP (GTX)</th><th>Unrealized / Realized PnL</th><th>Buy / Sell Client Order ID</th><th>Action</th></tr>
            </thead>
            <tbody id="activeBody"></tbody>
          </table>
        </div>

        <div id="paneOrdering" class="hidden tbl-wrap">
          <table>
            <thead>
              <tr><th>Side</th><th>Order Price</th><th>Qty (ETH)</th><th>Notional (USDC)</th><th>Type / TIF</th><th>Status</th><th>Client Order ID</th></tr>
            </thead>
            <tbody id="orderingBody"></tbody>
          </table>
        </div>

        <div id="paneHistory" class="hidden tbl-wrap">
          <table>
            <thead>
              <tr><th>Lot</th><th>Entry Time</th><th>Exit Time</th><th>Model</th><th>Entry Price</th><th>Exit Price</th><th>Qty (ETH)</th><th>Fees</th><th>Realized Cashflow (USDC)</th><th>Buy / Sell Client Order ID</th></tr>
            </thead>
            <tbody id="historyBody"></tbody>
          </table>
        </div>

        <div id="paneEvents" class="hidden">
          <div id="eventLog" class="log-list"></div>
        </div>
      </div>
    </section>

    <!-- ==================== VIEW 2: PRICE-ZONE SECTOR HEATMAP DASHBOARD ==================== -->
    <section id="viewSectors" class="hidden">
      <div class="panel" style="margin-bottom:12px;">
        <div class="sec-head" style="margin-bottom:10px;">
          <div>
            <h2 class="sec-title" style="font-size:15px;">แผนที่ความเข้มข้นโซนราคา · Order Price-Zone Combat Heatmap</h2>
            <div class="sec-sub">จัดกลุ่มราคาเปิด (Entry BUY) และราคาปิด (Exit TP / Pending TP) ของทุกออเดอร์ เพื่อวัดว่าเราสู้เข้มข้นและเก็บเกี่ยวโซนไหนมากที่สุด</div>
          </div>
          <div class="btn-row">
            <span class="muted" style="font-size:11px;font-weight:600;">ขนาดกลุ่มราคา (Bin Step):</span>
            <button class="chip-btn" type="button" data-bin-step="5">$5</button>
            <button class="chip-btn" type="button" data-bin-step="10">$10</button>
            <button class="chip-btn active" type="button" data-bin-step="20">$20</button>
            <button class="chip-btn" type="button" data-bin-step="25">$25</button>
            <button class="chip-btn" type="button" data-bin-step="50">$50</button>
            <span style="width:1px;height:18px;background:var(--seam-strong);margin:0 2px;"></span>
            <select id="sectorMetricSel" class="ctrl-sel">
              <option value="orders">วัดความเข้มข้นตาม จำนวนไม้ (Orders)</option>
              <option value="volume">วัดความเข้มข้นตาม ปริมาณ ETH (Volume)</option>
              <option value="notional">วัดความเข้มข้นตาม มูลค่าเทรด (USDC)</option>
            </select>
          </div>
        </div>

        <div class="g4">
          <div class="inset-box">
            <div class="kpi-label"><span>โซนปะทะเข้มข้นสุด (POC)</span><span class="tier-tag tier-HOT">HOT ZONE</span></div>
            <div id="secPocVal" class="kpi-val brass-txt" style="margin-top:4px;">-</div>
            <div id="secPocSub" class="kpi-sub">-</div>
          </div>
          <div class="inset-box">
            <div class="kpi-label"><span>โซนเก็บเกี่ยวสูงสุด (Top CF)</span><span class="tier-tag tier-HIGH">HARVEST</span></div>
            <div id="secCfVal" class="kpi-val pos" style="margin-top:4px;">-</div>
            <div id="secCfSub" class="kpi-sub">-</div>
          </div>
          <div class="inset-box">
            <div class="kpi-label"><span>โซนถือครองค้างหนาสุด (Garrison)</span><span class="tier-tag tier-ACTIVE">HOLDING</span></div>
            <div id="secHoldVal" class="kpi-val radar-txt" style="margin-top:4px;">-</div>
            <div id="secHoldSub" class="kpi-sub">-</div>
          </div>
          <div class="inset-box">
            <div class="kpi-label"><span>ระยะสมรภูมิที่ปะทะจริง (Battle Span)</span><span class="dim mono" id="secSpanPct">-</span></div>
            <div id="secSpanVal" class="kpi-val" style="margin-top:4px;">-</div>
            <div id="secSpanSub" class="kpi-sub">-</div>
          </div>
        </div>
      </div>

      <div class="g-sector">
        <div class="panel">
          <div class="sec-head">
            <div>
              <h3 class="sec-title">กราฟความเข้มข้นตามโซนราคา (Entry BUY vs Exit SELL Profile)</h3>
              <div class="sec-sub">เขียว = ออเดอร์เปิด (Entry) · ทอง = ออเดอร์ปิดกำไร (Exit TP) · ขอบฟ้า = โซนที่ยังมีไม้ถือครอง · เส้นประฟ้า = ราคาตลาดปัจจุบัน</div>
            </div>
            <span id="secTotalBadge" class="badge">0 Entries · 0 Exits</span>
          </div>
          <div class="canvas-sector" id="sectorCanvasWrap">
            <canvas id="chartSectorMap"></canvas>
            <div id="sectorTooltip" class="sector-tip hidden"></div>
          </div>
        </div>

        <div class="panel">
          <div class="sec-head">
            <div>
              <h3 class="sec-title">ตารางสรุปรายโซนราคา (Sector Breakdown)</h3>
              <div class="sec-sub">เรียงจากราคาสูง → ต่ำ · เห็นครบทั้งไม้เปิด ไม้ปิด ไม้ค้าง และ Realized CF</div>
            </div>
            <select id="sectorFilterSel" class="ctrl-sel">
              <option value="all">ทุกโซนที่มีกิจกรรม</option>
              <option value="hot">เฉพาะโซนเข้มข้น (HOT / HIGH)</option>
              <option value="holding">เฉพาะโซนที่ยังมีไม้ถืออยู่</option>
            </select>
          </div>
          <div class="tbl-wrap" style="max-height:540px;overflow-y:auto;">
            <table class="sector-tbl">
              <thead>
                <tr>
                  <th>โซนราคา</th>
                  <th>ระดับ</th>
                  <th>สัดส่วน</th>
                  <th>เปิด (ETH)</th>
                  <th>ปิด (ETH)</th>
                  <th>ถืออยู่</th>
                  <th>CF ($)</th>
                </tr>
              </thead>
              <tbody id="sectorTableBody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== VIEW 3: SETTINGS (BOT CAPITAL & MARGIN GUARDIAN) ==================== -->
    <section id="viewSettings" class="hidden">
      <!-- Capital & Ammo Cap Management -->
      <div class="panel" style="margin-bottom:12px;">
        <div class="sec-head" style="margin-bottom:12px;">
          <div>
            <h2 class="sec-title" style="font-size:15px;">คลังต้นทุนบอท &amp; เพดานกระสุน (Bot Capital &amp; Ammo Cap)</h2>
            <div class="sec-sub" id="capSummaryLine">ต้นทุนบอทปัจจุบัน: $750.00 USDC · Cap: 0.200 ETH · บันทึกลง SQLite ถาวร</div>
          </div>
          <div class="btn-row">
            <span id="capCostUtilBadge" class="badge">Cost Util: 0.0%</span>
            <span id="capHistCountBadge" class="badge iso">ประวัติเพิ่มทุน: 0</span>
          </div>
        </div>

        <div class="g-asymmetric">
          <div class="inset-box" style="padding:14px;">
            <div class="g2" style="gap:10px;margin-bottom:12px;">
              <div class="panel panel-tight" style="background:var(--hull);">
                <div class="kpi-label"><span>ต้นทุนบอทปัจจุบัน (Capital Base)</span></div>
                <div id="setCapBaseVal" class="kpi-val brass-txt" style="margin-top:4px;">$750.00 USDC</div>
                <div class="kpi-sub">ใช้คำนวณ Equity %, Cost Util, Instant Beta</div>
              </div>
              <div class="panel panel-tight" style="background:var(--hull);">
                <div class="kpi-label"><span>เพดานกระสุน (Max Bot Cap)</span></div>
                <div id="setCapQtyVal" class="kpi-val radar-txt" style="margin-top:4px;">0.200 ETH</div>
                <div class="kpi-sub">ปรับได้ทันทีโดยไม่ต้องหยุดรันบอท</div>
              </div>
            </div>

            <div class="cap-controls" style="margin-top:0;">
              <span class="muted" style="font-size:11.5px;font-weight:600;">เติมด่วน (USDC):</span>
              <button class="chip-btn" type="button" data-quick-cap="100">+100</button>
              <button class="chip-btn" type="button" data-quick-cap="250">+250</button>
              <button class="chip-btn" type="button" data-quick-cap="500">+500</button>
              <button class="chip-btn" type="button" data-quick-cap="1000">+1,000</button>
            </div>
            <div class="cap-controls" style="margin-top:10px;">
              <input id="capAmtInput" class="ctrl-input" type="number" step="10" placeholder="จำนวน USDC" style="width:124px;">
              <input id="capNoteInput" class="ctrl-input" type="text" placeholder="หมายเหตุ (เช่น เติมทุนรอบ 2)" style="width:210px;font-family:var(--font-ui);">
              <button id="btnAddCapital" class="btn btn-brass" type="button">+ เพิ่มต้นทุนบอท</button>
              <button id="btnSetCapital" class="btn" type="button">ตั้งฐานใหม่</button>
            </div>

            <div class="cap-controls" style="margin-top:12px;padding-top:10px;border-top:1px solid var(--seam);">
              <span class="muted" style="font-size:11.5px;font-weight:600;">ปรับเพดานกระสุน Max Cap (ETH):</span>
              <input id="liveCapInput" class="ctrl-input" type="number" step="0.01" style="width:96px;">
              <button id="btnSaveCapQty" class="btn btn-sm" type="button">อัปเดต Cap ETH</button>
            </div>
          </div>

          <div class="inset-box" style="padding:14px;">
            <div class="sec-head" style="margin-bottom:8px;">
              <h3 class="sec-title">ประวัติการเพิ่ม/ปรับต้นทุน (Capital Ledger)</h3>
              <span class="sec-sub">เรียงล่าสุดไว้บนสุด</span>
            </div>
            <div id="capLogBox" class="cap-log-settings"></div>
          </div>
        </div>
      </div>

      <!-- Margin Guardian -->
      <div class="panel">
        <div class="sec-head" style="margin-bottom:12px;">
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <h2 class="sec-title" style="font-size:15px;">Margin Guardian · ระบบเสริมแนวรับอัตโนมัติ (Option → Future / PM)</h2>
            <span id="mgBadge" class="badge stop">DISABLED · DRY-RUN</span>
            <span id="mgRoute" class="badge iso">ROUTE: -</span>
          </div>
          <div id="mgStatusLine" class="sec-sub">Option Avail: - | uniMMR: - | Used Today: $0 / $500</div>
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:flex-end;margin-bottom:12px;">
          <div class="field" style="margin:0;width:110px;"><label>Auto Guardian</label><select id="mgEnabled"><option value="false">ปิด (OFF)</option><option value="true">เปิด (ON)</option></select></div>
          <div class="field" style="margin:0;width:140px;"><label>โหมดการทำงาน</label><select id="mgDryRun"><option value="true">DRY-RUN (จำลอง)</option><option value="false">LIVE (โอนเงินจริง)</option></select></div>
          <div class="field" style="margin:0;width:86px;"><label>Asset</label><select id="mgAsset"><option value="USDT">USDT</option><option value="USDC">USDC</option></select></div>
          <div class="field" style="margin:0;width:96px;"><label>Min uniMMR</label><input id="mgMinMmr" type="number" step="0.1" value="2.5"></div>
          <div class="field" style="margin:0;width:108px;"><label>Min Avail ($)</label><input id="mgMinAvail" type="number" step="10" value="100"></div>
          <div class="field" style="margin:0;width:102px;"><label>เติม/ครั้ง ($)</label><input id="mgAmt" type="number" step="10" value="100"></div>
          <div class="field" style="margin:0;width:108px;"><label>กันไว้ Option ($)</label><input id="mgReserve" type="number" step="10" value="50"></div>
          <div class="field" style="margin:0;width:108px;"><label>เพดาน/วัน ($)</label><input id="mgDailyCap" type="number" step="50" value="500"></div>
          <div class="field" style="margin:0;width:96px;"><label>Cooldown (s)</label><input id="mgCooldown" type="number" step="30" value="300"></div>
          <button id="btnMgSave" class="btn btn-brass" type="button">บันทึก Guardian</button>
          <button id="btnMgNow" class="btn btn-stop" type="button">เติมด่วนตอนนี้</button>
        </div>
        <div class="tbl-wrap" style="max-height:240px;">
          <table>
            <thead><tr><th>เวลา (UTC)</th><th>โหมด</th><th>เส้นทาง</th><th>จำนวน</th><th>เหตุผล</th><th>สถานะ</th></tr></thead>
            <tbody id="mgBody"></tbody>
          </table>
        </div>
      </div>
    </section>
  </main>
</div>

<script>
(function () {
  var CSRF_TOKEN = __Z1_CSRF_TOKEN__;
  var activeView = "command";
  var activeTab = "active";
  var sizingDirty = false;
  var capQtyDirty = false;
  var guardianDirty = false;
  var loginCapEdited = false;
  var sectorBinStep = 20;
  var sectorMetric = "orders";
  var sectorFilter = "all";
  var lastState = null;
  var sectorRowRects = [];

  function $(id) { return document.getElementById(id); }
  function esc(v) {
    return String(v == null ? "" : v)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function fmt(n, d) {
    var x = Number(n);
    if (!isFinite(x)) return "-";
    return x.toFixed(d == null ? 2 : d);
  }
  function fmtComma(n, d) {
    var x = Number(n);
    if (!isFinite(x)) return "-";
    var dec = d == null ? 2 : d;
    return x.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
  }
  function fmtTs(v) {
    var s = String(v == null ? "" : v).trim();
    if (!s) return "-";
    return s.replace(/\\.\\d+/, "").replace("T", " ").replace(/Z$/, "");
  }
  function showErr(elId, msg) {
    var el = $(elId);
    if (!el) return;
    if (!msg) { el.classList.add("hidden"); el.textContent = ""; return; }
    el.textContent = msg;
    el.classList.remove("hidden");
  }
  var noticeTimer = null;
  function showNotice(msg) {
    var el = $("dashNotice");
    if (!el) return;
    if (!msg) { el.classList.add("hidden"); el.textContent = ""; return; }
    el.textContent = msg;
    el.classList.remove("hidden");
    if (noticeTimer) window.clearTimeout(noticeTimer);
    noticeTimer = window.setTimeout(function () { el.classList.add("hidden"); }, 3500);
  }

  async function api(url, opts) {
    var reqOpts = Object.assign({}, opts || {});
    var method = String(reqOpts.method || "GET").toUpperCase();
    if (method !== "GET" && method !== "HEAD") {
      reqOpts.headers = Object.assign({}, reqOpts.headers || {}, { "X-Z1-CSRF": CSRF_TOKEN });
    }
    var res = await fetch(url, reqOpts);
    var data = {};
    try { data = await res.json(); } catch (e) {}
    if (!res.ok) { throw new Error(data.error || ("HTTP " + res.status)); }
    return data;
  }

  function prepCanvas(canvasId, minW, minH) {
    var c = $(canvasId);
    if (!c || !c.parentNode) return null;
    var rect = c.parentNode.getBoundingClientRect();
    var w = Math.max(minW || 240, Math.floor(rect.width || 320));
    var h = Math.max(minH || 40, Math.floor(rect.height || 180));
    var dpr = window.devicePixelRatio || 1;
    c.width = w * dpr;
    c.height = h * dpr;
    var ctx = c.getContext("2d");
    ctx.scale(dpr, dpr);
    ctx.clearRect(0, 0, w, h);
    return { ctx: ctx, w: w, h: h };
  }

  function drawEmpty(ctx, w, h, label) {
    ctx.fillStyle = "#7f8fa6";
    ctx.font = "12px ui-monospace, monospace";
    ctx.textAlign = "center";
    ctx.fillText(label, w / 2, h / 2);
  }

  function drawCorridorStrip(s) {
    var box = prepCanvas("chartCorridor", 300, 42);
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    var cfg = s.config || {};
    var tel = s.telemetry || {};
    var low = Number(cfg.zone_low || 1000);
    var high = Number(cfg.zone_high || 2000);
    var span = Math.max(1, high - low);
    var padX = 16;
    var plotW = w - padX * 2;
    function pxToX(p) {
      var ratio = Math.max(0, Math.min(1, (Number(p) - low) / span));
      return padX + ratio * plotW;
    }

    // Subtle scale ticks every 10%
    ctx.strokeStyle = "rgba(214,224,238,0.08)";
    ctx.lineWidth = 1;
    for (var t = 0; t <= 10; t++) {
      var tx = padX + (plotW * t / 10);
      ctx.beginPath();
      ctx.moveTo(tx, 6);
      ctx.lineTo(tx, h - 6);
      ctx.stroke();
    }

    // Base axis centerline
    ctx.strokeStyle = "rgba(214,224,238,0.18)";
    ctx.beginPath();
    ctx.moveTo(padX, h / 2);
    ctx.lineTo(w - padX, h / 2);
    ctx.stroke();

    // Executed combat span highlight from price_zone_profile
    var pzp = (s.analytics && s.analytics.price_zone_profile) || {};
    if (pzp.min_exec_price > 0 && pzp.max_exec_price >= pzp.min_exec_price) {
      var xMin = pxToX(pzp.min_exec_price);
      var xMax = pxToX(pzp.max_exec_price);
      ctx.fillStyle = "rgba(229,169,60,0.14)";
      ctx.fillRect(xMin, 9, Math.max(4, xMax - xMin), h - 18);
    }

    // Open BUY orders (green downward markers)
    var openOrders = s.owned_open_orders || [];
    for (var i = 0; i < openOrders.length; i++) {
      var oo = openOrders[i];
      if (String(oo.side || "").toUpperCase() === "BUY") {
        var bx = pxToX(oo.price);
        ctx.fillStyle = "#2ec27e";
        ctx.beginPath();
        ctx.arc(bx, h / 2, 4.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Active holding lots (brass vertical tactical ticks)
    var lots = s.lots || [];
    for (var j = 0; j < lots.length; j++) {
      var l = lots[j];
      if (l.status === "HOLDING" || l.status === "OPEN_TP") {
        var lx = pxToX(l.avg_entry_price);
        ctx.fillStyle = "#e5a93c";
        ctx.fillRect(lx - 1.5, 8, 3, h - 16);
        if (l.tp_price > 0) {
          var tpx = pxToX(l.tp_price);
          ctx.fillStyle = "rgba(58,191,248,0.55)";
          ctx.fillRect(tpx - 1, 13, 2, h - 26);
        }
      }
    }

    // Live Mark Price radar needle
    var mark = Number(tel.mark_price || tel.last_price || 0);
    if (mark > 0) {
      var mx = pxToX(mark);
      ctx.strokeStyle = "#3abff8";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(mx, 2);
      ctx.lineTo(mx, h - 2);
      ctx.stroke();
      ctx.fillStyle = "#3abff8";
      ctx.beginPath();
      ctx.moveTo(mx, 3);
      ctx.lineTo(mx - 5, 10);
      ctx.lineTo(mx + 5, 10);
      ctx.closePath();
      ctx.fill();
    }
  }

  function drawLineSeries(canvasId, seriesList, emptyText) {
    var box = prepCanvas(canvasId, 240, 150);
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    var padL = 52, padR = 12, padT = 14, padB = 22;
    var vals = [];
    for (var i = 0; i < seriesList.length; i++) {
      var pts = seriesList[i].points || [];
      for (var j = 0; j < pts.length; j++) {
        if (isFinite(pts[j].y)) vals.push(pts[j].y);
      }
    }
    if (vals.length === 0) { drawEmpty(ctx, w, h, emptyText); return; }
    var minY = Math.min.apply(null, vals);
    var maxY = Math.max.apply(null, vals);
    if (Math.abs(maxY - minY) < 1e-9) { minY -= 1; maxY += 1; }
    var spanY = maxY - minY;
    var plotW = w - padL - padR, plotH = h - padT - padB;

    ctx.strokeStyle = "rgba(214,224,238,0.08)";
    ctx.lineWidth = 1;
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH * g / 3);
      ctx.beginPath(); ctx.moveTo(padL, gy); ctx.lineTo(w - padR, gy); ctx.stroke();
      var lv = maxY - (spanY * g / 3);
      ctx.fillStyle = "#7f8fa6";
      ctx.font = "10px ui-monospace, monospace";
      ctx.textAlign = "right";
      ctx.fillText(lv.toFixed(2), padL - 6, gy + 3);
    }
    if (minY < 0 && maxY > 0) {
      var zy = padT + (maxY / spanY) * plotH;
      ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = "rgba(214,224,238,0.25)";
      ctx.beginPath(); ctx.moveTo(padL, zy); ctx.lineTo(w - padR, zy); ctx.stroke();
      ctx.restore();
    }

    for (var s = 0; s < seriesList.length; s++) {
      var ser = seriesList[s];
      var spts = ser.points || [];
      if (spts.length === 0) continue;
      ctx.save();
      ctx.strokeStyle = ser.color || "#3abff8";
      ctx.lineWidth = 2;
      if (ser.dashed) ctx.setLineDash([5, 4]);
      ctx.beginPath();
      for (var k = 0; k < spts.length; k++) {
        var px = padL + (spts.length === 1 ? plotW / 2 : (k / (spts.length - 1)) * plotW);
        var py = padT + ((maxY - spts[k].y) / spanY) * plotH;
        if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      if (ser.fill && spts.length > 1) {
        ctx.lineTo(padL + plotW, padT + plotH);
        ctx.lineTo(padL, padT + plotH);
        ctx.closePath();
        ctx.fillStyle = ser.fill;
        ctx.fill();
      }
      if (spts.length === 1) {
        ctx.fillStyle = ser.color || "#3abff8";
        ctx.beginPath();
        ctx.arc(padL + plotW / 2, padT + ((maxY - spts[0].y) / spanY) * plotH, 3.5, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }
  }

  function drawBars(canvasId, items, meanVal, emptyText) {
    var box = prepCanvas(canvasId, 240, 150);
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    if (!items || items.length === 0) { drawEmpty(ctx, w, h, emptyText); return; }
    var padL = 52, padR = 12, padT = 14, padB = 24;
    var vals = items.map(function (it) { return Number(it.val || 0); });
    vals.push(0);
    if (meanVal != null && isFinite(meanVal)) vals.push(Number(meanVal));
    var minY = Math.min.apply(null, vals);
    var maxY = Math.max.apply(null, vals);
    if (Math.abs(maxY - minY) < 1e-9) { minY = 0; maxY = 1; }
    var spanY = maxY - minY;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var zeroY = padT + (maxY / spanY) * plotH;

    ctx.strokeStyle = "rgba(214,224,238,0.16)"; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(padL, zeroY); ctx.lineTo(w - padR, zeroY); ctx.stroke();

    ctx.fillStyle = "#7f8fa6"; ctx.font = "10px ui-monospace, monospace"; ctx.textAlign = "right";
    ctx.fillText(maxY.toFixed(2), padL - 6, padT + 6);
    ctx.fillText("0.00", padL - 6, zeroY + 3);

    var step = plotW / items.length;
    var barW = Math.max(12, Math.min(46, step * 0.6));
    for (var i = 0; i < items.length; i++) {
      var v = Number(items[i].val || 0);
      var bx = padL + i * step + (step - barW) / 2;
      var by = padT + ((maxY - v) / spanY) * plotH;
      var bh = Math.max(2, Math.abs(zeroY - by));
      ctx.fillStyle = items[i].color || (v >= 0 ? "#2ec27e" : "#e05252");
      ctx.fillRect(bx, v >= 0 ? by : zeroY, barW, bh);
      ctx.fillStyle = "#a9b6c9"; ctx.font = "10px ui-monospace, monospace"; ctx.textAlign = "center";
      ctx.fillText(items[i].label, bx + barW / 2, h - 7);
    }
    if (meanVal != null && isFinite(meanVal) && items.length > 0) {
      var my = padT + ((maxY - Number(meanVal)) / spanY) * plotH;
      ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = "#e5a93c";
      ctx.beginPath(); ctx.moveTo(padL, my); ctx.lineTo(w - padR, my); ctx.stroke();
      ctx.restore();
    }
  }

  /* ==================== SECTOR HEATMAP COMPUTATION & RENDERING ==================== */
  function buildClientSectorProfile(state, step) {
    var ana = (state && state.analytics) || {};
    var serverPzp = ana.price_zone_profile || {};
    var pts = serverPzp.order_points || [];
    var tel = (state && state.telemetry) || {};
    var cfg = (state && state.config) || {};
    var markPx = Number(tel.mark_price || tel.last_price || serverPzp.current_price || 0);

    // If step matches server default and order_points absent (fallback), use server bins directly
    if (pts.length === 0) {
      return {
        bin_size: serverPzp.bin_size || step,
        bins: serverPzp.bins || [],
        poc_bin: serverPzp.poc_bin || null,
        top_cf_bin: serverPzp.top_cf_bin || null,
        heaviest_hold_bin: serverPzp.heaviest_hold_bin || null,
        total_entries: serverPzp.total_entries || 0,
        total_exits: serverPzp.total_exits || 0,
        min_exec_price: serverPzp.min_exec_price || 0,
        max_exec_price: serverPzp.max_exec_price || 0,
        active_span_usd: serverPzp.active_span_usd || 0,
        zone_low: Number(cfg.zone_low || serverPzp.zone_low || 1000),
        zone_high: Number(cfg.zone_high || serverPzp.zone_high || 2000),
        current_price: markPx
      };
    }

    var binsMap = {};
    var execPrices = [];
    var totalEntries = 0, totalExits = 0;

    function getBin(px) {
      var low = Math.floor(px / step) * step;
      low = Math.round(low * 10000) / 10000;
      var k = String(low);
      if (!binsMap[k]) {
        var high = Math.round((low + step) * 10000) / 10000;
        binsMap[k] = {
          bin_low: low,
          bin_high: high,
          label: fmtComma(low, 0) + "-" + fmtComma(high, 0),
          entry_count: 0,
          exit_count: 0,
          active_hold_count: 0,
          pending_tp_count: 0,
          entry_qty: 0,
          exit_qty: 0,
          active_hold_qty: 0,
          pending_tp_qty: 0,
          entry_notional_usd: 0,
          exit_notional_usd: 0,
          active_hold_cost_usd: 0,
          realized_cf_usd: 0
        };
      }
      return binsMap[k];
    }

    for (var i = 0; i < pts.length; i++) {
      var p = pts[i];
      var ep = Number(p.entry_price || 0);
      var bq = Number(p.buy_qty || 0);
      if (ep > 0 && bq > 0) {
        var eb = getBin(ep);
        eb.entry_count += 1;
        eb.entry_qty += bq;
        eb.entry_notional_usd += bq * ep;
        totalEntries += 1;
        execPrices.push(ep);
        var rq = Number(p.rem_qty || 0);
        if ((p.status === "HOLDING" || p.status === "OPEN_TP") && rq > 1e-9) {
          eb.active_hold_count += 1;
          eb.active_hold_qty += rq;
          eb.active_hold_cost_usd += rq * ep;
          if (p.status === "OPEN_TP" && Number(p.tp_price || 0) > 0) {
            var tb = getBin(Number(p.tp_price));
            tb.pending_tp_count += 1;
            tb.pending_tp_qty += rq;
          }
        }
      }
      var xp = Number(p.exit_price || 0);
      var sq = Number(p.sell_qty || 0);
      if (p.status === "CLOSED" && xp > 0 && sq > 0) {
        var xb = getBin(xp);
        xb.exit_count += 1;
        xb.exit_qty += sq;
        xb.exit_notional_usd += sq * xp;
        xb.realized_cf_usd += Number(p.realized_cf || 0);
        totalExits += 1;
        execPrices.push(xp);
      }
    }

    var keys = Object.keys(binsMap).map(Number).sort(function (a, b) { return b - a; });
    var totalLegs = totalEntries + totalExits;
    var maxMetric = 0;
    var rows = keys.map(function (k) {
      var b = binsMap[String(k)];
      b.total_orders = b.entry_count + b.exit_count;
      b.total_volume_eth = b.entry_qty + b.exit_qty;
      b.total_notional_usd = b.entry_notional_usd + b.exit_notional_usd;
      var mv = sectorMetric === "volume" ? b.total_volume_eth : (sectorMetric === "notional" ? b.total_notional_usd : b.total_orders);
      if (mv > maxMetric) maxMetric = mv;
      b.is_live_sector = markPx > 0 && b.bin_low <= markPx && markPx < b.bin_high;
      return b;
    });

    var poc = null, topCf = null, topHold = null;
    for (var r = 0; r < rows.length; r++) {
      var row = rows[r];
      var mv2 = sectorMetric === "volume" ? row.total_volume_eth : (sectorMetric === "notional" ? row.total_notional_usd : row.total_orders);
      row.intensity_pct = maxMetric > 0 ? (mv2 / maxMetric) * 100 : 0;
      row.share_pct = totalLegs > 0 ? (row.total_orders / totalLegs) * 100 : 0;
      if (row.total_orders === 0) row.tier = "PENDING";
      else if (row.intensity_pct >= 75 && row.total_orders >= 2) row.tier = "HOT";
      else if (row.intensity_pct >= 45) row.tier = "HIGH";
      else row.tier = "ACTIVE";

      if (row.total_orders > 0) {
        var pocVal = poc ? (sectorMetric === "volume" ? poc.total_volume_eth : (sectorMetric === "notional" ? poc.total_notional_usd : poc.total_orders)) : -1;
        if (!poc || mv2 > pocVal || (mv2 === pocVal && row.total_notional_usd > poc.total_notional_usd)) poc = row;
      }
      if (row.realized_cf_usd > 0 && (!topCf || row.realized_cf_usd > topCf.realized_cf_usd)) topCf = row;
      if (row.active_hold_qty > 1e-9 && (!topHold || row.active_hold_qty > topHold.active_hold_qty)) topHold = row;
    }

    var minP = execPrices.length ? Math.min.apply(null, execPrices) : 0;
    var maxP = execPrices.length ? Math.max.apply(null, execPrices) : 0;
    return {
      bin_size: step,
      bins: rows,
      poc_bin: poc,
      top_cf_bin: topCf,
      heaviest_hold_bin: topHold,
      total_entries: totalEntries,
      total_exits: totalExits,
      min_exec_price: minP,
      max_exec_price: maxP,
      active_span_usd: execPrices.length ? (maxP - minP) : 0,
      zone_low: Number(cfg.zone_low || 1000),
      zone_high: Number(cfg.zone_high || 2000),
      current_price: markPx
    };
  }

  function renderSectorDashboard(state) {
    if (!state) return;
    var prof = buildClientSectorProfile(state, sectorBinStep);
    var bins = prof.bins || [];

    // Update header badges & mini-radar on Command Deck too
    $("navSectorCnt").textContent = String(bins.length);
    $("miniPocLabel").textContent = prof.poc_bin
      ? ("$" + prof.poc_bin.label + " (" + prof.poc_bin.total_orders + " fills · " + fmt(prof.poc_bin.share_pct, 1) + "%)")
      : "รอข้อมูลออเดอร์";
    $("miniTopCfLabel").textContent = prof.top_cf_bin
      ? ("$" + prof.top_cf_bin.label + " (+$" + fmt(prof.top_cf_bin.realized_cf_usd, 2) + ")")
      : "-";
    $("miniHoldLabel").textContent = prof.heaviest_hold_bin
      ? ("$" + prof.heaviest_hold_bin.label + " (" + fmt(prof.heaviest_hold_bin.active_hold_qty, 3) + " ETH)")
      : "ไม่มีไม้ค้าง";

    if (activeView !== "sectors") return;

    // 4 Sector KPI Cards
    $("secPocVal").textContent = prof.poc_bin ? ("$" + prof.poc_bin.label) : "-";
    $("secPocSub").textContent = prof.poc_bin
      ? (prof.poc_bin.entry_count + " Entry / " + prof.poc_bin.exit_count + " Exit · " + fmt(prof.poc_bin.total_volume_eth, 3) + " ETH (" + fmt(prof.poc_bin.share_pct, 1) + "%)")
      : "ยังไม่มีออเดอร์ที่จับคู่";

    $("secCfVal").textContent = prof.top_cf_bin ? ("$" + prof.top_cf_bin.label) : "-";
    $("secCfSub").textContent = prof.top_cf_bin
      ? ("เก็บเกี่ยว +$" + fmt(prof.top_cf_bin.realized_cf_usd, 3) + " จาก " + prof.top_cf_bin.exit_count + " ไม้ปิด")
      : "รอไม้ปิดกำไร";

    $("secHoldVal").textContent = prof.heaviest_hold_bin ? ("$" + prof.heaviest_hold_bin.label) : "Clear";
    $("secHoldSub").textContent = prof.heaviest_hold_bin
      ? ("ถือครอง " + fmt(prof.heaviest_hold_bin.active_hold_qty, 4) + " ETH (" + prof.heaviest_hold_bin.active_hold_count + " ไม้ · $" + fmt(prof.heaviest_hold_bin.active_hold_cost_usd, 2) + ")")
      : "ไม่มีไม้ถือครองค้างอยู่";

    var totalZoneSpan = Math.max(1, prof.zone_high - prof.zone_low);
    $("secSpanVal").textContent = prof.min_exec_price > 0
      ? ("$" + fmtComma(prof.min_exec_price, 0) + " – $" + fmtComma(prof.max_exec_price, 0))
      : "-";
    $("secSpanPct").textContent = fmt((prof.active_span_usd / totalZoneSpan) * 100, 1) + "% of Zone";
    $("secSpanSub").textContent = "กว้าง $" + fmtComma(prof.active_span_usd, 2) + " จากโซน " + fmtComma(prof.zone_low, 0) + "–" + fmtComma(prof.zone_high, 0);
    $("secTotalBadge").textContent = prof.total_entries + " Entries · " + prof.total_exits + " Exits · " + bins.length + " Sectors";

    // Filter rows for table
    var filtered = bins.filter(function (b) {
      if (sectorFilter === "hot") return b.tier === "HOT" || b.tier === "HIGH";
      if (sectorFilter === "holding") return b.active_hold_qty > 1e-9;
      return true;
    });

    var tbHtml = "";
    for (var i = 0; i < filtered.length; i++) {
      var b = filtered[i];
      var barColor = b.tier === "HOT" ? "#e5a93c" : (b.tier === "HIGH" ? "#2ec27e" : "#3abff8");
      var liveMarkTag = b.is_live_sector ? ' <span class="radar-txt">◀ NOW</span>' : "";
      tbHtml += "<tr>" +
        "<td><b>$" + esc(b.label) + "</b>" + liveMarkTag + "</td>" +
        '<td><span class="tier-tag tier-' + esc(b.tier) + '">' + esc(b.tier) + "</span></td>" +
        '<td><span class="zone-bar-bg"><span class="zone-bar-fill" style="width:' + fmt(b.intensity_pct, 0) + '%;background:' + barColor + ';"></span></span> ' + fmt(b.share_pct, 1) + "%</td>" +
        '<td class="pos">' + b.entry_count + " (" + fmt(b.entry_qty, 3) + ")</td>" +
        '<td class="brass-txt">' + b.exit_count + " (" + fmt(b.exit_qty, 3) + ")</td>" +
        '<td class="' + (b.active_hold_qty > 0 ? "radar-txt" : "dim") + '">' + (b.active_hold_qty > 0 ? (fmt(b.active_hold_qty, 3) + " (" + b.active_hold_count + ")") : "-") + "</td>" +
        '<td class="' + (b.realized_cf_usd > 0 ? "pos" : "dim") + '">' + (b.realized_cf_usd > 0 ? ("+" + fmt(b.realized_cf_usd, 3)) : "-") + "</td>" +
        "</tr>";
    }
    $("sectorTableBody").innerHTML = tbHtml || '<tr><td colspan="7" class="dim">ไม่มีข้อมูลโซนราคาตามตัวกรองนี้</td></tr>';

    // Draw Horizontal Combat Intensity Profile Canvas
    drawSectorCanvas(prof, filtered);
  }

  function drawSectorCanvas(prof, bins) {
    var wrap = $("sectorCanvasWrap");
    if (wrap) {
      var desiredH = Math.max(380, Math.min(760, bins.length * 28 + 64));
      wrap.style.height = desiredH + "px";
    }
    var box = prepCanvas("chartSectorMap", 320, 320);
    sectorRowRects = [];
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    if (!bins || bins.length === 0) {
      drawEmpty(ctx, w, h, "ยังไม่มีประวัติออเดอร์เพื่อจัดกลุ่มโซนราคา");
      return;
    }

    var padL = 104, padR = 76, padT = 26, padB = 22;
    var plotW = Math.max(120, w - padL - padR);
    var plotH = Math.max(120, h - padT - padB);
    var rowH = plotH / bins.length;
    var barH = Math.max(8, Math.min(20, rowH * 0.68));

    var maxVal = 0;
    for (var i = 0; i < bins.length; i++) {
      var b = bins[i];
      var v = sectorMetric === "volume" ? b.total_volume_eth : (sectorMetric === "notional" ? b.total_notional_usd : b.total_orders);
      if (v > maxVal) maxVal = v;
    }
    if (maxVal <= 0) maxVal = 1;

    // Header legend inside canvas
    ctx.font = "10px ui-monospace, monospace";
    ctx.textAlign = "left";
    ctx.fillStyle = "#2ec27e";
    ctx.fillRect(padL, 7, 10, 8);
    ctx.fillStyle = "#a9b6c9";
    ctx.fillText("Entry (BUY)", padL + 14, 15);

    ctx.fillStyle = "#e5a93c";
    ctx.fillRect(padL + 92, 7, 10, 8);
    ctx.fillStyle = "#a9b6c9";
    ctx.fillText("Exit (TP Closed)", padL + 106, 15);

    ctx.fillStyle = "#3abff8";
    ctx.fillRect(padL + 218, 7, 10, 8);
    ctx.fillStyle = "#a9b6c9";
    ctx.fillText("Active Hold / Live Mark", padL + 232, 15);

    // Vertical guide lines
    ctx.strokeStyle = "rgba(214,224,238,0.07)";
    ctx.lineWidth = 1;
    for (var g = 0; g <= 4; g++) {
      var gx = padL + (plotW * g / 4);
      ctx.beginPath(); ctx.moveTo(gx, padT); ctx.lineTo(gx, h - padB); ctx.stroke();
    }

    var markPx = Number(prof.current_price || 0);
    var markDrawnY = null;

    for (var r = 0; r < bins.length; r++) {
      var row = bins[r];
      var ry = padT + r * rowH;
      var by = ry + (rowH - barH) / 2;

      sectorRowRects.push({ y1: ry, y2: ry + rowH, row: row });

      // Subtle highlight for HOT POC or Live Mark row
      if (row.is_live_sector) {
        ctx.fillStyle = "rgba(58,191,248,0.09)";
        ctx.fillRect(padL, ry, plotW, rowH);
        markDrawnY = ry + rowH / 2;
      } else if (row.tier === "HOT") {
        ctx.fillStyle = "rgba(229,169,60,0.06)";
        ctx.fillRect(padL, ry, plotW, rowH);
      }

      // Price sector label on Y-axis
      ctx.fillStyle = row.is_live_sector ? "#3abff8" : (row.tier === "HOT" ? "#e5a93c" : "#a9b6c9");
      ctx.font = (row.tier === "HOT" || row.is_live_sector ? "bold " : "") + "11px ui-monospace, monospace";
      ctx.textAlign = "right";
      ctx.fillText("$" + row.label, padL - 8, ry + rowH / 2 + 4);

      // Stacked Entry + Exit bar
      var eVal = sectorMetric === "volume" ? row.entry_qty : (sectorMetric === "notional" ? row.entry_notional_usd : row.entry_count);
      var xVal = sectorMetric === "volume" ? row.exit_qty : (sectorMetric === "notional" ? row.exit_notional_usd : row.exit_count);
      var eW = (eVal / maxVal) * plotW;
      var xW = (xVal / maxVal) * plotW;

      if (eW > 0) {
        ctx.fillStyle = "#2ec27e";
        ctx.fillRect(padL, by, Math.max(2, eW), barH);
      }
      if (xW > 0) {
        ctx.fillStyle = "#e5a93c";
        ctx.fillRect(padL + eW, by, Math.max(2, xW), barH);
      }

      // Active holding outline marker on top of bar
      if (row.active_hold_qty > 1e-9) {
        ctx.strokeStyle = "#3abff8";
        ctx.lineWidth = 1.5;
        ctx.strokeRect(padL + 0.5, by + 0.5, Math.max(8, eW + xW) - 1, barH - 1);
      }

      // Right-hand numeric readout
      ctx.fillStyle = row.tier === "HOT" ? "#e5a93c" : "#eef2f7";
      ctx.font = "11px ui-monospace, monospace";
      ctx.textAlign = "left";
      var labelVal = sectorMetric === "volume"
        ? (fmt(row.total_volume_eth, 3) + "E")
        : (sectorMetric === "notional" ? ("$" + fmt(row.total_notional_usd, 0)) : (row.entry_count + "B/" + row.exit_count + "S"));
      ctx.fillText(labelVal, padL + plotW + 8, ry + rowH / 2 + 4);
    }

    // Live Mark Price dashed beam with crisp pill readout
    if (markPx > 0 && markDrawnY != null) {
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = "#3abff8";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(padL, markDrawnY);
      ctx.lineTo(w - padR, markDrawnY);
      ctx.stroke();
      ctx.setLineDash([]);
      var mTxt = "MARK $" + fmt(markPx, 2);
      ctx.font = "bold 10px ui-monospace, monospace";
      var tw = ctx.measureText(mTxt).width + 10;
      var bx = Math.max(padL + 4, w - padR - tw - 4);
      ctx.fillStyle = "#0a0e14";
      ctx.fillRect(bx, markDrawnY - 9, tw, 17);
      ctx.strokeStyle = "#3abff8";
      ctx.lineWidth = 1;
      ctx.strokeRect(bx, markDrawnY - 9, tw, 17);
      ctx.fillStyle = "#3abff8";
      ctx.textAlign = "center";
      ctx.fillText(mTxt, bx + tw / 2, markDrawnY + 3);
      ctx.restore();
    }
  }

  function renderView(name) {
    activeView = name;
    $("navCommand").classList.toggle("active", name === "command");
    $("navSectors").classList.toggle("active", name === "sectors");
    $("navSettings").classList.toggle("active", name === "settings");
    $("viewCommand").classList.toggle("hidden", name !== "command");
    $("viewSectors").classList.toggle("hidden", name !== "sectors");
    $("viewSettings").classList.toggle("hidden", name !== "settings");
    if (lastState) {
      if (name === "sectors") renderSectorDashboard(lastState);
      else renderState(lastState);
    }
  }

  function renderTabs(name) {
    activeTab = name;
    $("tabActive").classList.toggle("active", name === "active");
    $("tabOrdering").classList.toggle("active", name === "ordering");
    $("tabHistory").classList.toggle("active", name === "history");
    $("tabEvents").classList.toggle("active", name === "events");
    $("paneActive").classList.toggle("hidden", name !== "active");
    $("paneOrdering").classList.toggle("hidden", name !== "ordering");
    $("paneHistory").classList.toggle("hidden", name !== "history");
    $("paneEvents").classList.toggle("hidden", name !== "events");
  }

  function renderState(s) {
    lastState = s;
    var ana0 = (s && s.analytics) || {};
    if (!s || !s.logged_in) {
      $("loginWrap").classList.remove("hidden");
      $("dashView").classList.add("hidden");
      if (!loginCapEdited && ana0.capital_base_usd > 0 && $("loginCapitalUsdc")) {
        $("loginCapitalUsdc").value = String(ana0.capital_base_usd);
      }
      return;
    }
    $("loginWrap").classList.add("hidden");
    $("dashView").classList.remove("hidden");

    var cfg = s.config || {};
    var tel = s.telemetry || {};
    var acc = s.account || {};
    var bot = s.bot_ledger || {};
    var ana = s.analytics || {};
    var running = !!tel.running;

    $("dashTitle").textContent = "Plan Z1 · B-206 signal · " + (cfg.symbol || "ETHUSDC");
    $("runBadge").innerHTML = '<span class="dot"></span>' + (running ? "COMBAT LIVE" : "PAUSED");
    $("runBadge").className = "badge " + (running ? "run" : "stop");

    var sigVal = Number(tel.signal_value || 0);
    $("sigBadge").textContent = "SIGNAL: " + (tel.signal_label || "WARMUP");
    $("sigBadge").className = "badge " + (sigVal > 0 ? "run" : (sigVal < 0 ? "stop" : ""));
    $("modeBadge").textContent = (s.account_type || "") + " · " + (cfg.time_in_force || "GTX");
    $("btnStart").disabled = running;
    $("btnStop").disabled = !running;
    showErr("dashErr", tel.last_error || "");

    if ($("liveSpeedSel") && cfg.poll_interval_sec != null) {
      var spdStr = String(cfg.poll_interval_sec);
      if (["0.25", "0.5", "1", "2"].indexOf(spdStr) >= 0) $("liveSpeedSel").value = spdStr;
      $("speedModeBadge").textContent = fmt(cfg.poll_interval_sec, 2) + "s LOOP";
    }
    if ($("liveSizeMode") && $("liveSizeVal") && !sizingDirty) {
      var useMin = !!cfg.auto_min_notional;
      $("liveSizeMode").value = useMin ? "true" : "false";
      $("liveSizeVal").step = useMin ? "0.5" : "0.001";
      $("liveSizeVal").value = useMin
        ? String(cfg.min_notional_usdc != null ? cfg.min_notional_usdc : 20.5)
        : String(cfg.base_order_qty != null ? cfg.base_order_qty : 0.012);
    }
    if ($("liveTpMode") && $("liveTpPct") && !sizingDirty) {
      var curTpMode = String(cfg.tp_mode || "net_dyn");
      $("liveTpMode").value = curTpMode;
      $("liveTpPct").value = String(cfg.tp_net_pct != null ? cfg.tp_net_pct : 1.5);
      $("liveTpPct").disabled = curTpMode === "net_dyn";
      $("liveTpPct").style.opacity = curTpMode === "net_dyn" ? "0.45" : "1";
    }
    if ($("liveCapInput") && !capQtyDirty && cfg.max_open_qty != null) {
      $("liveCapInput").value = String(cfg.max_open_qty);
    }

    $("spdPoll").textContent = fmt(tel.fast_poll_ms, 1) + " ms";
    $("spdLoop").textContent = fmt(tel.last_loop_ms, 1) + " ms";
    $("spdSend").textContent = fmt(tel.last_order_send_ms, 1) + " ms (avg " + fmt(tel.avg_order_send_ms, 1) + ")";
    $("spdCancel").textContent = fmt(tel.last_order_cancel_ms, 1) + " ms (avg " + fmt(tel.avg_order_cancel_ms, 1) + ")";

    var tpLabel = (cfg.tp_mode === "fixed" ? "Fixed " : "Dyn ") + fmt(tel.effective_tp_pct, 2) + "%";
    $("marketLine").textContent =
      "Zone " + fmt(cfg.zone_low, 0) + "–" + fmt(cfg.zone_high, 0) +
      " | Mark " + fmt(tel.mark_price, 2) +
      " | Bid/Ask " + fmt(tel.best_bid, 2) + "/" + fmt(tel.best_ask, 2) +
      " | Gate: " + (tel.entry_gate_reason || "-");

    $("heroMarkPx").textContent = "$" + fmtComma(tel.mark_price || tel.last_price, 2);
    $("heroSpread").textContent = "BID " + fmt(tel.best_bid, 2) + " / ASK " + fmt(tel.best_ask, 2);
    $("heroGate").textContent = "GATE: " + (tel.entry_gate_reason || "-");
    $("heroSpacing").textContent = "Spacing: " + fmt(tel.spacing_pct, 2) + "%";
    $("heroTp").textContent = "TP: " + tpLabel;
    $("heroNextQty").textContent = "Next Shot: " + fmt(tel.next_order_qty, 3) + " ETH";
    $("heroTickTime").textContent = "Tick: " + fmtTs(tel.last_tick_utc);
    $("corridorLeft").textContent = "แนวรับโซน: $" + fmtComma(cfg.zone_low, 0);
    $("corridorRight").textContent = "แนวต้านโซน: $" + fmtComma(cfg.zone_high, 0);

    var unit = acc.asset_unit || "USDC";
    $("accModeTag").textContent = tel.position_mode || "-";
    $("accEquity").textContent = fmtComma(acc.equity, 2) + " " + unit;
    $("accWalletLine").textContent = "Wallet: " + fmtComma(acc.wallet_balance, 2) + " " + unit;
    $("accAvail").textContent = fmtComma(acc.available_balance, 2) + " " + unit;
    $("accPosLine").textContent = "Acct Pos: " + fmt(acc.exchange_pos_qty, 4) + " ETH · uPnL " + fmt(acc.exchange_unrealized_pnl, 2);

    var openQty = Number(bot.bot_open_qty || 0);
    var capQty = Number(cfg.max_open_qty || 0.20);
    var capBase = Number(ana.capital_base_usd || 750);
    var pct = capQty > 0 ? Math.min(100, (openQty / capQty) * 100) : 0;
    var capU = ana.capital_utilization || {};
    $("capBaseTag").textContent = "ทุนบอท $" + fmtComma(capBase, 0) + " ⚙";
    $("setCapBaseVal").textContent = "$" + fmtComma(capBase, 2) + " USDC";
    $("setCapQtyVal").textContent = fmt(capQty, 3) + " ETH";
    $("botQty").textContent = fmt(openQty, 3) + " / " + fmt(capQty, 2) + " ETH";
    $("capFill").style.width = pct.toFixed(1) + "%";
    $("capFill").className = "meter-fill" + (pct >= 85 ? " hot" : "");
    $("botUtilLine").textContent =
      "Inv $" + fmtComma(capU.inventory_cost_usd, 2) + " + Pend $" + fmtComma(capU.pending_buy_usd, 2) +
      " (" + fmt(capU.cost_util_pct, 1) + "%)";

    $("capSummaryLine").textContent =
      "ต้นทุนบอทปัจจุบัน: $" + fmtComma(capBase, 2) + " USDC · Max Cap: " + fmt(capQty, 3) + " ETH · บันทึกลง SQLite ถาวร";
    $("capCostUtilBadge").textContent = "Cost Util: " + fmt(capU.cost_util_pct, 1) + "%";
    $("subEqEth").textContent = "Bot (Cyan) vs ETH (Brass) · $" + fmtComma(capBase, 0) + " Base";

    var capEvs = ana.capital_events || [];
    $("capHistCountBadge").textContent = "ประวัติเพิ่มทุน: " + capEvs.length;
    $("capLogBox").innerHTML = capEvs.map(function (ce) {
      var d = Number(ce.delta_usdc || 0);
      var sign = d >= 0 ? "+" : "";
      return '<div class="cap-log-row">' +
        '<span>' + esc(fmtTs(ce.ts_utc)) + ' · <b>' + esc(ce.mode) + '</b> ' + esc(ce.note || "") + '</span>' +
        '<span class="' + (d >= 0 ? "pos" : "neg") + '">' + sign + fmtComma(d, 2) + ' → $' + fmtComma(ce.capital_after_usdc, 2) + '</span>' +
        '</div>';
    }).join("") || '<div class="dim">ยังไม่มีประวัติการเพิ่ม/ปรับต้นทุนบอท (ใช้ฐานเริ่มต้น $750.00)</div>';

    var rcf = Number(bot.bot_realized_cashflow || 0);
    var upnl = Number(bot.bot_unrealized_pnl || 0);
    var totalMtm = rcf + upnl;
    $("holdTpTag").textContent = (bot.holding_lots || 0) + "H · " + (bot.open_tp_orders || 0) + "TP";
    $("botUpnl").textContent = (upnl >= 0 ? "+" : "") + fmt(upnl, 2) + " USDC";
    $("botUpnl").className = "kpi-val " + (upnl >= 0 ? "pos" : "neg");
    $("botMtmLine").textContent = "Total MTM: " + (totalMtm >= 0 ? "+" : "") + fmt(totalMtm, 2) + " USDC";

    var betaInfo = ana.beta || {};
    $("closedCntTag").textContent = (bot.closed_trades || 0) + " closed";
    $("botRealized").textContent = (rcf >= 0 ? "+" : "") + fmt(rcf, 2) + " USDC";
    $("botRealized").className = "kpi-val " + (rcf >= 0 ? "pos" : "neg");
    $("botBetaLine").textContent = "Beta: " + fmt(betaInfo.realized_beta_vs_eth, 3) + " | Signal: " + (tel.signal_label || "-");

    // Always update sector radar counters & active sector view
    renderSectorDashboard(s);

    if (activeView === "command") {
      drawCorridorStrip(s);

      var wList = ana.weekly_realized_cf || [];
      $("subWeekly").textContent = "Mean: $" + fmt(ana.weekly_mean_cf, 2) + "/wk";
      drawBars(
        "chartWeekly",
        wList.map(function (w) { return { label: w.week.slice(5), val: w.net_cf }; }),
        ana.weekly_mean_cf,
        "รอปิดไม้เพื่อสร้าง Weekly CF"
      );

      var accSeries = ana.accumulated_cf_series || [];
      drawLineSeries(
        "chartAccCf",
        [{ color: "#2ec27e", fill: "rgba(46,194,126,0.10)", points: accSeries.map(function (p, i) { return { x: i, y: Number(p.cum_cf || 0) }; }) }],
        "รอจับคู่ปิดกำไร"
      );

      var eqSeries = ana.equity_vs_eth_series || [];
      drawLineSeries(
        "chartEqEth",
        [
          { color: "#3abff8", points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.bot_ret_pct || 0) }; }) },
          { color: "#e5a93c", dashed: true, points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.eth_ret_pct || 0) }; }) }
        ],
        "กำลังเก็บ Snapshot Equity vs ETH..."
      );

      $("subCapUtil").textContent = "Base $" + fmtComma(capBase, 0) + " · Util " + fmt(capU.cost_util_pct, 1) + "%";
      drawLineSeries(
        "chartCapUtil",
        [
          { color: "#3abff8", points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.inventory_cost_usd || 0) }; }) },
          { color: "#e5a93c", dashed: true, points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.inventory_cost_usd || 0) + Number(p.pending_buy_usd || 0) }; }) }
        ],
        "Capital Base: $" + fmt(capBase, 0)
      );

      var vol = ana.executed_volume || {};
      $("subVol").textContent = fmt(vol.total_volume_eth, 3) + " ETH ($" + fmtComma(vol.total_turnover_usdc, 2) + ")";
      drawBars(
        "chartVolume",
        [
          { label: "BUY ETH", val: Number(vol.buy_volume_eth || 0), color: "#2ec27e" },
          { label: "SELL ETH", val: Number(vol.sell_volume_eth || 0), color: "#e5a93c" }
        ],
        null,
        "ยังไม่มี Match Volume"
      );

      $("kpiRealBeta").textContent = fmt(betaInfo.realized_beta_vs_eth, 3);
      $("kpiSamples").textContent = betaInfo.inception_date
        ? ("Since " + betaInfo.inception_date + " (" + (betaInfo.day_count || 0) + "d · " + (betaInfo.sample_count || 0) + " pts)")
        : ((betaInfo.sample_count || 0) + " snapshots");
      $("kpiInstBeta").textContent = fmt(betaInfo.instant_exposure_beta, 3);
      $("kpiCorr").textContent = "Corr vs ETH: " + fmt(betaInfo.corr_vs_eth, 3);
      $("kpiVolFees").textContent =
        "BUY $" + fmtComma(vol.buy_turnover_usdc, 2) + " | SELL $" + fmtComma(vol.sell_turnover_usdc, 2) +
        " | Fees $" + fmt(vol.total_fees_usdc, 4) +
        " | Maker " + (vol.maker_trade_count || 0) + "/" + (vol.matched_trade_count || 0);
    }

    var lots = s.lots || [];
    var earlySet = {};
    (s.early_exit_lots || []).forEach(function (lid) { earlySet[String(lid)] = true; });
    var markPx = Number(tel.mark_price || tel.last_price || 0);
    var activeLots = lots.filter(function (l) { return l.status === "HOLDING" || l.status === "OPEN_TP"; });
    var closedLots = lots.filter(function (l) { return l.status === "CLOSED"; });
    var openOrders = s.owned_open_orders || [];
    $("ledgerBadge").textContent = activeLots.length + " Active · " + openOrders.length + " Ordering · " + closedLots.length + " History";

    var activeHtml = "";
    for (var a = 0; a < activeLots.length; a++) {
      var al = activeLots[a];
      var avgE = Number(al.avg_entry_price || 0);
      var fillQ = Number(al.filled_buy_qty || 0);
      var remQ = Math.max(0, fillQ - Number(al.filled_sell_qty || 0));
      var tp = al.tp_price ? fmt(al.tp_price, 2) : "-";
      var up = (markPx > 0 && avgE > 0) ? (markPx - avgE) * remQ : 0;
      var actCell = earlySet[String(al.lot_id)]
        ? '<td><span class="badge fast">LIMIT EXIT (&gt;ทุน)</span></td>'
        : '<td><button class="btn btn-sm" data-early-lot="' + esc(al.lot_id) + '">ปิด Limit (&gt;ทุน)</button></td>';
      activeHtml += "<tr>" +
        "<td>#" + esc(al.lot_id) + "</td>" +
        "<td>" + esc(fmtTs(al.created_utc)) + "</td>" +
        "<td>" + esc(al.model_spec || "B-206") + "</td>" +
        "<td>" + fmt(avgE, 2) + "</td>" +
        "<td>" + fmt(remQ, 3) + "</td>" +
        "<td>" + esc(tp) + "</td>" +
        '<td class="' + (up >= 0 ? "pos" : "neg") + '">' + (up >= 0 ? "+" : "") + fmt(up, 4) + "</td>" +
        "<td>" + esc(al.client_buy_id) + (al.client_sell_id ? (" / " + esc(al.client_sell_id)) : "") + "</td>" +
        actCell +
        "</tr>";
    }
    $("activeBody").innerHTML = activeHtml || '<tr><td colspan="9" class="dim">ยังไม่มีสถานะถือครองอยู่ (Active Order)</td></tr>';

    var ordSorted = openOrders.slice().sort(function (x, y) {
      if (x.side !== y.side) return x.side === "BUY" ? -1 : 1;
      return Number(x.price || 0) - Number(y.price || 0);
    });
    var ordHtml = "";
    for (var o = 0; o < ordSorted.length; o++) {
      var ord = ordSorted[o];
      var side = String(ord.side || "").toUpperCase();
      var opx = Number(ord.price || 0);
      var oq = Number(ord.origQty || 0);
      ordHtml += "<tr>" +
        '<td class="' + (side === "BUY" ? "pos" : "brass-txt") + '"><b>' + esc(side) + "</b></td>" +
        "<td>" + fmt(opx, 2) + "</td>" +
        "<td>" + fmt(oq, 3) + "</td>" +
        "<td>$" + fmt(opx * oq, 2) + "</td>" +
        "<td>" + esc((ord.type || "LIMIT") + " " + (ord.timeInForce || "GTX")) + "</td>" +
        "<td>" + esc(ord.status || "NEW") + "</td>" +
        "<td>" + esc(ord.clientOrderId || ord.orderId) + "</td>" +
        "</tr>";
    }
    $("orderingBody").innerHTML = ordHtml || '<tr><td colspan="7" class="dim">ไม่มีคำสั่งรอ Match บนกระดาน</td></tr>';

    var histHtml = "";
    for (var h = 0; h < closedLots.length; h++) {
      var cl = closedLots[h];
      var rcfLot = Number(cl.realized_pnl_usd || 0);
      var feesLot = Number(cl.buy_fee_usd || 0) + Number(cl.sell_fee_usd || 0);
      var qLot = Number(cl.filled_sell_qty || cl.filled_buy_qty || 0);
      histHtml += "<tr>" +
        "<td>#" + esc(cl.lot_id) + "</td>" +
        "<td>" + esc(fmtTs(cl.created_utc)) + "</td>" +
        "<td>" + esc(fmtTs(cl.updated_utc)) + "</td>" +
        "<td>" + esc(cl.model_spec || "B-206") + "</td>" +
        "<td>" + fmt(cl.avg_entry_price, 2) + "</td>" +
        "<td>" + fmt(cl.avg_exit_price, 2) + "</td>" +
        "<td>" + fmt(qLot, 3) + "</td>" +
        "<td>" + fmt(feesLot, 5) + "</td>" +
        '<td class="' + (rcfLot >= 0 ? "pos" : "neg") + '"><b>' + (rcfLot >= 0 ? "+" : "") + fmt(rcfLot, 4) + "</b></td>" +
        "<td>" + esc(cl.client_buy_id) + (cl.client_sell_id ? (" / " + esc(cl.client_sell_id)) : "") + "</td>" +
        "</tr>";
    }
    $("historyBody").innerHTML = histHtml || '<tr><td colspan="10" class="dim">ยังไม่มีรายการที่ปิดกำไรแล้ว (History)</td></tr>';

    var evs = s.events || [];
    var evHtml = "";
    for (var j = 0; j < evs.length; j++) {
      var ev = evs[j];
      var lvl = String(ev.level || "INFO").toUpperCase();
      var lvlColor = lvl === "ERROR" ? "#e05252" : (lvl === "WARN" ? "#e5a93c" : "#3abff8");
      evHtml += '<div class="log-item">' +
        '<span class="dim" style="flex:0 0 auto;">' + esc(fmtTs(ev.ts_utc)) + "</span>" +
        '<span style="color:' + lvlColor + ';font-weight:700;min-width:44px;flex:0 0 auto;">' + esc(lvl) + "</span>" +
        '<span style="color:#eef2f7;font-weight:700;min-width:145px;flex:0 0 auto;">' + esc(ev.code) + "</span>" +
        '<span class="muted" style="white-space:normal;">' + esc(ev.message) + "</span>" +
        "</div>";
    }
    $("eventLog").innerHTML = evHtml || '<div class="dim">ยังไม่มีบันทึกเหตุการณ์</div>';

    var mg = s.margin_guardian || {};
    var mgCfg = mg.config || {};
    var opt = mg.option_balance || {};
    var mgEn = !!mgCfg.enabled, mgDry = mgCfg.dry_run !== false;
    $("mgBadge").textContent = (mgEn ? "ACTIVE" : "DISABLED") + " · " + (mgDry ? "DRY-RUN" : "LIVE");
    $("mgBadge").className = "badge " + (mgEn ? (mgDry ? "stop" : "run") : "stop");
    $("mgRoute").textContent = (s.account_type === "PORTFOLIO_MARGIN") ? "OPTION → SPOT → PM" : "OPTION → UM FUTURES";
    var optStr = (opt.available != null)
      ? ("$" + fmt(opt.available, 2) + " " + (opt.asset || "USDT"))
      : (opt.error ? ("ERR: " + opt.error.slice(0, 40)) : "-");
    $("mgStatusLine").textContent =
      "Option Avail: " + optStr +
      " | uniMMR: " + (acc.uni_mmr ? fmt(acc.uni_mmr, 2) : "-") +
      " | Used Today: $" + fmt(mg.used_today_usd || 0, 2) + " / $" + fmt(mgCfg.max_daily_transfer_usd || 500, 0) +
      " | State: " + (mg.last_status || "IDLE");
    if (!guardianDirty) {
      $("mgEnabled").value = mgEn ? "true" : "false";
      $("mgDryRun").value = mgDry ? "true" : "false";
      $("mgAsset").value = mgCfg.asset || "USDT";
      $("mgMinMmr").value = mgCfg.min_unimmr != null ? mgCfg.min_unimmr : 2.5;
      $("mgMinAvail").value = mgCfg.min_available_usd != null ? mgCfg.min_available_usd : 100;
      $("mgAmt").value = mgCfg.transfer_amount_usd != null ? mgCfg.transfer_amount_usd : 100;
      $("mgReserve").value = mgCfg.option_reserve_usd != null ? mgCfg.option_reserve_usd : 50;
      $("mgDailyCap").value = mgCfg.max_daily_transfer_usd != null ? mgCfg.max_daily_transfer_usd : 500;
      $("mgCooldown").value = mgCfg.cooldown_sec != null ? mgCfg.cooldown_sec : 300;
    }
    var mtrs = mg.transfers || [];
    $("mgBody").innerHTML = mtrs.map(function (t) {
      var stCls = (t.status === "OK" || t.status === "SIMULATED") ? "pos" : "neg";
      return "<tr><td>" + esc(fmtTs(t.ts_utc)) + "</td><td><b>" + esc(t.mode) + "</b></td><td>" + esc(t.route) + "</td><td>$" + fmt(t.amount, 2) + " " + esc(t.asset) + "</td><td>" + esc(t.trigger_reason) + "</td><td class='" + stCls + "'>" + esc(t.status) + "</td></tr>";
    }).join("") || '<tr><td colspan="6" class="dim">ยังไม่มีประวัติการโอนจาก Margin Guardian (ต้องเปิดสิทธิ์ Permits Universal Transfer บน API Key)</td></tr>';
  }

  async function refreshState() {
    try { renderState(await api("/api/state")); } catch (e) { showErr("dashErr", e.message); }
  }

  /* ==================== EVENT BINDINGS ==================== */
  $("navCommand").addEventListener("click", function () { renderView("command"); });
  $("navSectors").addEventListener("click", function () { renderView("sectors"); });
  $("navSettings").addEventListener("click", function () { renderView("settings"); });
  $("btnJumpSectors").addEventListener("click", function () { renderView("sectors"); });
  $("capBaseTag").addEventListener("click", function () { renderView("settings"); });

  $("loginCapitalUsdc").addEventListener("input", function () { loginCapEdited = true; });
  $("loginForm").addEventListener("submit", async function (ev) {
    ev.preventDefault();
    showErr("loginErr", "");
    $("loginBtn").disabled = true;
    try {
      var payload = {
        account_type: $("accountType").value,
        auto_min_notional: $("autoMinNotional").value === "true",
        poll_interval_sec: Number($("pollInterval").value),
        api_key: $("apiKey").value,
        api_secret: $("apiSecret").value,
        symbol: $("symbol").value,
        zone_low: Number($("zoneLow").value),
        zone_high: Number($("zoneHigh").value),
        max_open_qty: Number($("maxOpenQty").value),
        initial_capital_usdc: Number($("loginCapitalUsdc").value),
        base_order_qty: Number($("baseOrderQty").value),
        min_notional_usdc: Number($("minNotional").value),
        tp_mode: $("tpMode").value,
        tp_net_pct: Number($("tpNetPct").value),
        tp_fee_buffer_pct: Number($("tpBufferPct").value)
      };
      var state = await api("/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      $("apiSecret").value = "";
      renderState(state);
    } catch (e) {
      showErr("loginErr", e.message);
    } finally {
      $("loginBtn").disabled = false;
    }
  });

  $("btnStart").addEventListener("click", async function () {
    try { renderState(await api("/api/start", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnStop").addEventListener("click", async function () {
    try { renderState(await api("/api/stop", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnCancelOwned").addEventListener("click", async function () {
    if (!window.confirm("ยืนยันถอดเฉพาะออเดอร์ของบอท (ขึ้นต้นด้วย Z1B218)? ออเดอร์อื่นในบัญชีจะไม่ถูกแตะต้อง")) return;
    try { renderState((await api("/api/cancel-owned", { method: "POST" })).state); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnEarlyExitRecovered").addEventListener("click", async function () {
    try {
      renderState((await api("/api/early-exit-lots", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ min_profit_pct: 0.05 })
      })).state);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("activeBody").addEventListener("click", async function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest("button[data-early-lot]") : null;
    if (!btn) return;
    var lid = Number(btn.getAttribute("data-early-lot"));
    if (!lid) return;
    try {
      renderState((await api("/api/early-exit-lots", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lot_ids: [lid], min_profit_pct: 0.05 })
      })).state);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnLogout").addEventListener("click", async function () {
    try { renderState(await api("/api/logout", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });

  // Bot Capital & Cap controls
  document.querySelectorAll("button[data-quick-cap]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      $("capAmtInput").value = btn.getAttribute("data-quick-cap");
      $("capAmtInput").focus();
    });
  });
  async function submitCapital(mode) {
    var amt = Number($("capAmtInput").value);
    if (!isFinite(amt) || amt <= 0) {
      showErr("dashErr", "กรุณากรอกจำนวนต้นทุนบอท (USDC) มากกว่า 0 ค่ะ");
      return;
    }
    var note = $("capNoteInput").value.trim();
    var confirmMsg = mode === "add"
      ? ("ยืนยันเพิ่มต้นทุนบอทอีก +$" + fmtComma(amt, 2) + " USDC?")
      : ("ยืนยันตั้งฐานต้นทุนบอทใหม่เป็น $" + fmtComma(amt, 2) + " USDC?");
    if (!window.confirm(confirmMsg)) return;
    try {
      showErr("dashErr", "");
      var res = await api("/api/capital", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mode: mode, amount_usdc: amt, note: note })
      });
      $("capAmtInput").value = "";
      $("capNoteInput").value = "";
      renderState(res.state);
      var after = res.capital_result && res.capital_result.capital_after_usdc;
      showNotice("อัปเดตต้นทุนบอทเรียบร้อย → $" + fmtComma(after, 2) + " USDC");
    } catch (e) { showErr("dashErr", e.message); }
  }
  $("btnAddCapital").addEventListener("click", function () { submitCapital("add"); });
  $("btnSetCapital").addEventListener("click", function () { submitCapital("set"); });

  $("liveCapInput").addEventListener("input", function () {
    capQtyDirty = true;
    $("btnSaveCapQty").textContent = "อัปเดต Cap ETH *";
  });
  $("btnSaveCapQty").addEventListener("click", async function () {
    var capVal = Number($("liveCapInput").value);
    if (!isFinite(capVal) || capVal <= 0) {
      showErr("dashErr", "กรุณากรอก Max Cap (ETH) มากกว่า 0 ค่ะ");
      return;
    }
    try {
      showErr("dashErr", "");
      var res = await api("/api/capital", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ max_open_qty: capVal })
      });
      capQtyDirty = false;
      renderState(res.state);
      $("btnSaveCapQty").textContent = "บันทึกแล้ว ✓";
      showNotice("อัปเดตเพดานกระสุน Max Cap → " + fmt(capVal, 3) + " ETH");
      window.setTimeout(function () { if (!capQtyDirty) $("btnSaveCapQty").textContent = "อัปเดต Cap ETH"; }, 2200);
    } catch (e) { showErr("dashErr", e.message); }
  });

  // Sector Heatmap controls & hover tooltip
  document.querySelectorAll("button[data-bin-step]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      sectorBinStep = Number(btn.getAttribute("data-bin-step")) || 20;
      document.querySelectorAll("button[data-bin-step]").forEach(function (b) {
        b.classList.toggle("active", b === btn);
      });
      if (lastState) renderSectorDashboard(lastState);
    });
  });
  $("sectorMetricSel").addEventListener("change", function () {
    sectorMetric = $("sectorMetricSel").value;
    if (lastState) renderSectorDashboard(lastState);
  });
  $("sectorFilterSel").addEventListener("change", function () {
    sectorFilter = $("sectorFilterSel").value;
    if (lastState) renderSectorDashboard(lastState);
  });
  $("chartSectorMap").addEventListener("mousemove", function (ev) {
    var tip = $("sectorTooltip");
    if (!tip || sectorRowRects.length === 0) return;
    var rect = $("chartSectorMap").getBoundingClientRect();
    var my = ev.clientY - rect.top;
    var mx = ev.clientX - rect.left;
    var hit = null;
    for (var i = 0; i < sectorRowRects.length; i++) {
      if (my >= sectorRowRects[i].y1 && my <= sectorRowRects[i].y2) { hit = sectorRowRects[i].row; break; }
    }
    if (!hit) { tip.classList.add("hidden"); return; }
    tip.innerHTML =
      '<div style="font-weight:700;color:#e5a93c;margin-bottom:4px;">โซน $' + esc(hit.label) + ' · ' + esc(hit.tier) + '</div>' +
      '<div>Entry (เปิด): <b class="pos">' + hit.entry_count + ' ไม้</b> (' + fmt(hit.entry_qty, 4) + ' ETH · $' + fmtComma(hit.entry_notional_usd, 2) + ')</div>' +
      '<div>Exit (ปิด TP): <b class="brass-txt">' + hit.exit_count + ' ไม้</b> (' + fmt(hit.exit_qty, 4) + ' ETH · $' + fmtComma(hit.exit_notional_usd, 2) + ')</div>' +
      '<div>Active Hold: <b class="radar-txt">' + fmt(hit.active_hold_qty, 4) + ' ETH</b> (' + hit.active_hold_count + ' ไม้) · Pending TP: ' + hit.pending_tp_count + '</div>' +
      '<div>Realized CF: <b class="' + (hit.realized_cf_usd >= 0 ? "pos" : "neg") + '">+$' + fmt(hit.realized_cf_usd, 4) + '</b> · Share ' + fmt(hit.share_pct, 1) + '%</div>';
    tip.classList.remove("hidden");
    var leftPos = Math.min(rect.width - 235, Math.max(8, mx + 14));
    var topPos = Math.min(rect.height - 125, Math.max(8, my - 12));
    tip.style.left = leftPos + "px";
    tip.style.top = topPos + "px";
  });
  $("chartSectorMap").addEventListener("mouseleave", function () {
    $("sectorTooltip").classList.add("hidden");
  });

  // Login sizing sync
  function syncLoginSizingFields() {
    var useMin = $("autoMinNotional").value === "true";
    $("minNotional").disabled = !useMin;
    $("baseOrderQty").disabled = useMin;
    $("minNotional").style.opacity = useMin ? "1" : "0.45";
    $("baseOrderQty").style.opacity = useMin ? "0.45" : "1";
    var dynTp = $("tpMode").value === "net_dyn";
    $("tpNetPct").disabled = dynTp;
    $("tpNetPct").style.opacity = dynTp ? "0.45" : "1";
  }
  $("autoMinNotional").addEventListener("change", syncLoginSizingFields);
  $("tpMode").addEventListener("change", syncLoginSizingFields);
  syncLoginSizingFields();

  // Live sizing & TP controls
  $("liveSizeMode").addEventListener("change", function () {
    sizingDirty = true;
    var useMin = $("liveSizeMode").value === "true";
    $("liveSizeVal").step = useMin ? "0.5" : "0.001";
    $("liveSizeVal").value = useMin ? "20.5" : "0.012";
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveSizeVal").addEventListener("input", function () {
    sizingDirty = true;
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveTpMode").addEventListener("change", function () {
    sizingDirty = true;
    var dynTp = $("liveTpMode").value === "net_dyn";
    $("liveTpPct").disabled = dynTp;
    $("liveTpPct").style.opacity = dynTp ? "0.45" : "1";
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveTpPct").addEventListener("input", function () {
    sizingDirty = true;
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("btnSaveSizing").addEventListener("click", async function () {
    try {
      var useMin = $("liveSizeMode").value === "true";
      var val = Number($("liveSizeVal").value);
      var tpMode = $("liveTpMode").value;
      var tpPct = Number($("liveTpPct").value);
      var body = useMin
        ? { auto_min_notional: true, min_notional_usdc: val, tp_mode: tpMode, tp_net_pct: tpPct }
        : { auto_min_notional: false, base_order_qty: val, tp_mode: tpMode, tp_net_pct: tpPct };
      var st = await api("/api/sizing", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      sizingDirty = false;
      renderState(st);
      $("btnSaveSizing").textContent = "บันทึกแล้ว ✓";
      window.setTimeout(function () { if (!sizingDirty) $("btnSaveSizing").textContent = "บันทึกค่า"; }, 2200);
    } catch (e) { showErr("dashErr", e.message); }
  });

  $("liveSpeedSel").addEventListener("change", async function () {
    try {
      renderState(await api("/api/speed", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ poll_interval_sec: Number($("liveSpeedSel").value) })
      }));
    } catch (e) { showErr("dashErr", e.message); }
  });

  $("tabActive").addEventListener("click", function () { renderTabs("active"); });
  $("tabOrdering").addEventListener("click", function () { renderTabs("ordering"); });
  $("tabHistory").addEventListener("click", function () { renderTabs("history"); });
  $("tabEvents").addEventListener("click", function () { renderTabs("events"); });

  ["mgEnabled","mgDryRun","mgAsset","mgMinMmr","mgMinAvail","mgAmt","mgReserve","mgDailyCap","mgCooldown"].forEach(function (id) {
    $(id).addEventListener("change", function () { guardianDirty = true; $("btnMgSave").textContent = "บันทึก Guardian *"; });
    $(id).addEventListener("input", function () { guardianDirty = true; $("btnMgSave").textContent = "บันทึก Guardian *"; });
  });
  $("btnMgSave").addEventListener("click", async function () {
    try {
      var body = {
        enabled: $("mgEnabled").value === "true",
        dry_run: $("mgDryRun").value === "true",
        asset: $("mgAsset").value,
        min_unimmr: Number($("mgMinMmr").value),
        min_available_usd: Number($("mgMinAvail").value),
        transfer_amount_usd: Number($("mgAmt").value),
        option_reserve_usd: Number($("mgReserve").value),
        max_daily_transfer_usd: Number($("mgDailyCap").value),
        cooldown_sec: Number($("mgCooldown").value)
      };
      var st = await api("/api/guardian/config", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      guardianDirty = false;
      renderState(st);
      $("btnMgSave").textContent = "บันทึกแล้ว ✓";
      window.setTimeout(function () { if (!guardianDirty) $("btnMgSave").textContent = "บันทึก Guardian"; }, 2200);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnMgNow").addEventListener("click", async function () {
    var amt = Number($("mgAmt").value);
    var dry = $("mgDryRun").value === "true";
    var msg = dry
      ? ("ทดสอบโอนจำลอง (DRY-RUN) จำนวน $" + amt + " จาก Options → Futures?")
      : ("ยืนยันโอนเงินจริง (LIVE) จำนวน $" + amt + " จาก Options → Futures?");
    if (!window.confirm(msg)) return;
    try {
      var res = await api("/api/guardian/transfer-now", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ amount: amt })
      });
      renderState(res.state);
    } catch (e) { showErr("dashErr", e.message); }
  });

  window.addEventListener("resize", function () {
    if (lastState && lastState.logged_in) {
      if (activeView === "sectors") renderSectorDashboard(lastState);
      else renderState(lastState);
    }
  });

  refreshState();
  window.setInterval(refreshState, 1000);
})();
</script>
</body>
</html>"""
    return html.replace("__Z1_CSRF_TOKEN__", csrf_literal, 1)
