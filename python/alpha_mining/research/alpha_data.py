"""Asset registry + multi-timeframe data loading for the Daily Alpha Mining Factory.

Assets
------
* ``ETHUSDT`` — Binance USD-M perpetual klines (Binance Vision ``um``).
* ``XAUUSD``  — spot gold. GitHub Actions runners have no MT5 terminal, so the default public feed is
  the gold-backed ``PAXGUSDT`` spot market (Binance Vision ``spot``) which tracks LBMA gold. It trades
  24/7 (no weekend gaps) and so is a PROXY for broker XAUUSD; every run records this in the loader
  metadata. A local MT5/CSV export (``--local-dir``) overrides the proxy for exact broker data.

Timeframes
----------
Native Binance Vision intervals (``5m``..``1d``) are downloaded directly. ``1m`` data or any local 1m
CSV can be causally resampled with :func:`resample_bars` (bucket = UTC epoch-aligned, only the bars
that actually exist inside a bucket are aggregated, bar time = bucket open).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
from typing import Any, Sequence
from urllib.parse import quote
import urllib.request

from ..strategy.lgb154 import Bar
from .alpha_signals import TIMEFRAME_MS, Series
from .kline_loader import HttpGetTransport, fetch_binance_vision_klines, load_local_klines


@dataclass(frozen=True)
class AssetConfig:
    symbol: str
    vision_symbol: str
    market: str
    cost_bps_per_side: float
    is_proxy: bool
    description: str
    source: str = "binance_vision"


ASSETS: dict[str, AssetConfig] = {
    "XAUUSD": AssetConfig(
        symbol="XAUUSD",
        vision_symbol="PAXGUSDT",
        market="spot",
        cost_bps_per_side=2.0,
        is_proxy=True,
        description="Gold. Public feed = PAXGUSDT (gold-backed token, 24/7) as XAUUSD proxy; ~2 bps/side spread+slippage.",
    ),
    "ETHUSDT": AssetConfig(
        symbol="ETHUSDT",
        vision_symbol="ETHUSDT",
        market="um",
        cost_bps_per_side=5.0,
        is_proxy=False,
        description="Binance USD-M ETHUSDT perpetual; 5 bps/side (taker fee + slippage).",
    ),
    "NASDAQ": AssetConfig(
        symbol="NASDAQ",
        vision_symbol="NQ=F",
        market="yahoo",
        cost_bps_per_side=2.0,
        is_proxy=True,
        source="yahoo_chart",
        description="NASDAQ-100. Public feed = NQ=F (E-mini Nasdaq-100 futures, ~23h/day) via Yahoo Finance; ~2 bps/side spread+slippage.",
    ),
}

# Lookback window (days) per timeframe: long enough for >=100 trades on slow models, short enough for CI.
DEFAULT_DAYS_BY_TIMEFRAME: dict[str, int] = {
    "1m": 90,
    "5m": 540,
    "15m": 900,
    "30m": 1100,
    "1h": 1460,
    "4h": 1825,
    "1d": 2190,
}


def resample_bars(bars: Sequence[Bar], tf_ms: int) -> list[Bar]:
    """Causally aggregate ascending lower-timeframe bars into UTC epoch-aligned ``tf_ms`` buckets."""
    if tf_ms <= 0:
        raise ValueError("tf_ms must be positive")
    out: list[Bar] = []
    cur_bucket: int | None = None
    o = h = l = c = v = 0.0
    for b in bars:
        bucket = (int(b.open_time_ms) // tf_ms) * tf_ms
        if bucket != cur_bucket:
            if cur_bucket is not None:
                out.append(Bar(open_time_ms=cur_bucket, open=o, high=h, low=l, close=c, volume=v, close_time_ms=cur_bucket + tf_ms - 1))
            cur_bucket = bucket
            o, h, l, c, v = float(b.open), float(b.high), float(b.low), float(b.close), float(b.volume)
        else:
            h = max(h, float(b.high))
            l = min(l, float(b.low))
            c = float(b.close)
            v += float(b.volume)
    if cur_bucket is not None:
        out.append(Bar(open_time_ms=cur_bucket, open=o, high=h, low=l, close=c, volume=v, close_time_ms=cur_bucket + tf_ms - 1))
    return out


def _clean(bars: Sequence[Bar]) -> list[Bar]:
    return [b for b in bars if b.open > 0 and b.high > 0 and b.low > 0 and b.close > 0 and b.high >= b.low]


def _fetch_yahoo_chart_klines(
    *,
    ticker: str,
    timeframe: str,
    start_date: date,
    end_date: date,
    cache_dir: Path,
    transport: HttpGetTransport | None = None,
) -> tuple[list[Bar], dict[str, int]]:
    """Fetch OHLCV bars from Yahoo Finance chart API with disk cache and 4h resampling from 1h."""
    tf_ms = TIMEFRAME_MS[timeframe]
    fetch_iv = "1h" if timeframe == "4h" else timeframe
    max_window_days = {"1m": 6, "5m": 58, "15m": 58, "30m": 58, "1h": 720, "4h": 720, "1d": 2190}.get(timeframe, 365)
    eff_start = max(start_date, end_date - timedelta(days=max_window_days - 1))
    p1 = int(datetime.combine(eff_start, datetime.min.time(), tzinfo=timezone.utc).timestamp())
    p2 = int(datetime.combine(end_date + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc).timestamp())

    safe_tk = ticker.replace("=", "_").replace("^", "_")
    cache_file = cache_dir / "yahoo" / f"{safe_tk}_{fetch_iv}_{eff_start.isoformat()}_{end_date.isoformat()}.json"
    cache_hits = 0
    downloaded = 0
    if cache_file.is_file():
        raw_bytes = cache_file.read_bytes()
        cache_hits = 1
    else:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(ticker)}?interval={fetch_iv}&period1={p1}&period2={p2}"
        if transport is not None:
            raw_bytes = transport(url)
        else:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw_bytes = resp.read()
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        cache_file.write_bytes(raw_bytes)
        downloaded = 1

    payload = json.loads(raw_bytes.decode("utf-8"))
    result = ((payload.get("chart") or {}).get("result") or [None])[0]
    if not isinstance(result, dict):
        raise RuntimeError(f"Yahoo chart missing result for {ticker} {fetch_iv}")
    timestamps = result.get("timestamp") or []
    quote_obj = ((result.get("indicators") or {}).get("quote") or [{}])[0]
    opens = quote_obj.get("open") or []
    highs = quote_obj.get("high") or []
    lows = quote_obj.get("low") or []
    closes = quote_obj.get("close") or []
    volumes = quote_obj.get("volume") or []

    fetch_ms = TIMEFRAME_MS[fetch_iv]
    by_ts: dict[int, Bar] = {}
    for i, ts_sec in enumerate(timestamps):
        if ts_sec is None or i >= len(opens) or i >= len(highs) or i >= len(lows) or i >= len(closes):
            continue
        o, h, l, c = opens[i], highs[i], lows[i], closes[i]
        if o is None or h is None or l is None or c is None:
            continue
        v = volumes[i] if (i < len(volumes) and volumes[i] is not None) else 0.0
        ot = int(ts_sec) * 1000
        by_ts[ot] = Bar(
            open_time_ms=ot,
            open=float(o),
            high=float(h),
            low=float(l),
            close=float(c),
            volume=max(0.0, float(v)),
            close_time_ms=ot + fetch_ms - 1,
        )
    bars = [by_ts[k] for k in sorted(by_ts)]
    if timeframe == "4h":
        bars = resample_bars(bars, tf_ms)
    return bars, {"cache_hits": cache_hits, "downloaded": downloaded}


def load_asset_series(
    asset: str,
    timeframe: str,
    *,
    days: int | None = None,
    end_date: date | None = None,
    cache_dir: Path,
    local_dir: Path | None = None,
    transport: HttpGetTransport | None = None,
    max_workers: int = 8,
) -> tuple[Series, dict[str, Any]]:
    """Load bars for ``asset`` at ``timeframe`` and return ``(Series, loader_meta)``."""
    cfg = ASSETS.get(asset)
    if cfg is None:
        raise ValueError(f"unknown asset {asset!r}; known: {sorted(ASSETS)}")
    tf_ms = TIMEFRAME_MS.get(timeframe)
    if tf_ms is None:
        raise ValueError(f"unknown timeframe {timeframe!r}; known: {sorted(TIMEFRAME_MS)}")
    n_days = int(days or DEFAULT_DAYS_BY_TIMEFRAME[timeframe])
    end_d = end_date or (datetime.now(timezone.utc).date() - timedelta(days=1))
    start_d = end_d - timedelta(days=max(2, n_days) - 1)

    meta: dict[str, Any] = {
        "asset": asset,
        "timeframe": timeframe,
        "requested_days": n_days,
        "is_proxy": cfg.is_proxy,
        "cost_bps_per_side": cfg.cost_bps_per_side,
    }

    bars: list[Bar] | None = None
    if local_dir is not None:
        native = local_dir / f"{asset}_{timeframe}.csv"
        base_1m = local_dir / f"{asset}_1m.csv"
        if native.is_file():
            bars = load_local_klines(native)
            meta.update({"source": "local", "path": str(native)})
        elif base_1m.is_file():
            bars = resample_bars(load_local_klines(base_1m), tf_ms)
            meta.update({"source": "local_resampled_1m", "path": str(base_1m)})
    if bars is None and cfg.source == "yahoo_chart":
        bars, stats = _fetch_yahoo_chart_klines(
            ticker=cfg.vision_symbol,
            timeframe=timeframe,
            start_date=start_d,
            end_date=end_d,
            cache_dir=cache_dir,
            transport=transport,
        )
        meta.update({"source": f"yahoo_chart:{cfg.vision_symbol}"})
        meta.update({k: int(v) for k, v in stats.items()})
    if bars is None:
        bars, stats = fetch_binance_vision_klines(
            symbol=cfg.vision_symbol,
            interval=timeframe,
            market=cfg.market,
            start_date=start_d,
            end_date=end_d,
            cache_dir=cache_dir,
            max_workers=max_workers,
            transport=transport,
        )
        meta.update({"source": f"binance_vision:{cfg.market}:{cfg.vision_symbol}"})
        meta.update({k: int(v) for k, v in stats.items()})

    bars = _clean(bars)
    if len(bars) < 200:
        raise RuntimeError(f"insufficient {asset} {timeframe} bars loaded ({len(bars)}); meta={meta}")
    series = Series.from_bars(bars, tf_ms)
    meta["bars"] = len(series)
    meta["first_bar_utc"] = datetime.fromtimestamp(series.t[0] / 1000, tz=timezone.utc).isoformat().replace("+00:00", "Z")
    meta["last_bar_utc"] = datetime.fromtimestamp(series.t[-1] / 1000, tz=timezone.utc).isoformat().replace("+00:00", "Z")
    return series, meta
