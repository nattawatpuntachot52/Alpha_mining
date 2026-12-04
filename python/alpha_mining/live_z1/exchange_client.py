"""Signed Binance REST client for ETHUSDC (Portfolio Margin, Standard USD-M, and Testnet).

Reuses the proven endpoint routing patterns from Binance_LGB154_V3:
- PORTFOLIO_MARGIN: trade endpoints on `https://papi.binance.com` (`/papi/v1/um/...`), market data on `fapi`.
- STANDARD USD-M: trade + market endpoints on `https://fapi.binance.com`.
- TESTNET: trade + market endpoints on `https://testnet.binancefuture.com`.

Never implements bulk `cancelAllOpenOrders`; single-order cancellation requires explicit
verification that `clientOrderId` begins with the bot's own prefix (`Z1B218`).
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING, ROUND_DOWN, ROUND_FLOOR
import hashlib
import hmac
import http.client
import json
import math
import ssl
import threading
import time
from typing import Any, Callable
import urllib.parse

from ..strategy.lgb154 import Bar


class BinanceApiError(RuntimeError):
    """Raised on Binance HTTP or API-level rejection (contains Binance code & msg)."""

    def __init__(self, status: int, code: int | None, msg: str, path: str = "") -> None:
        self.status = int(status)
        self.code = code
        self.msg = msg
        self.path = path
        super().__init__(f"Binance API {path} failed (HTTP {status}, code={code}): {msg}")


@dataclass(frozen=True)
class SymbolFilters:
    symbol: str
    tick_size: Decimal
    step_size: Decimal
    min_qty: Decimal
    min_notional: Decimal
    pct_up: Decimal
    pct_down: Decimal
    quote_asset: str = "USDC"

    def round_price_down(self, price: Decimal | float) -> Decimal:
        d = Decimal(str(price))
        return (d / self.tick_size).to_integral_value(rounding=ROUND_FLOOR) * self.tick_size

    def round_price_up(self, price: Decimal | float) -> Decimal:
        d = Decimal(str(price))
        return (d / self.tick_size).to_integral_value(rounding=ROUND_CEILING) * self.tick_size

    def round_qty_down(self, qty: Decimal | float) -> Decimal:
        d = Decimal(str(qty))
        return (d / self.step_size).to_integral_value(rounding=ROUND_DOWN) * self.step_size

    def round_qty_up(self, qty: Decimal | float) -> Decimal:
        d = Decimal(str(qty))
        return (d / self.step_size).to_integral_value(rounding=ROUND_CEILING) * self.step_size


HttpTransport = Callable[[str, str, dict[str, str], float], tuple[int, str]]


_TLS_POOL = threading.local()
_SSL_CONTEXT = ssl.create_default_context()


def _get_pooled_conn(
    scheme: str,
    netloc: str,
    timeout: float,
    *,
    max_idle_sec: float = 20.0,
) -> http.client.HTTPConnection:
    conns: dict[tuple[str, str], tuple[http.client.HTTPConnection, float]] | None = getattr(_TLS_POOL, "conns", None)
    if conns is None:
        conns = {}
        _TLS_POOL.conns = conns
    key = (scheme, netloc)
    now = time.monotonic()
    entry = conns.get(key)
    conn: http.client.HTTPConnection | None = None
    if entry is not None:
        cached_conn, last_used = entry
        if (now - last_used) <= max_idle_sec:
            conn = cached_conn
            conn.timeout = timeout
        else:
            try:
                cached_conn.close()
            except Exception:
                pass
            conns.pop(key, None)
    if conn is None:
        if scheme == "https":
            conn = http.client.HTTPSConnection(netloc, timeout=timeout, context=_SSL_CONTEXT)
        else:
            conn = http.client.HTTPConnection(netloc, timeout=timeout)
        conns[key] = (conn, now)
    return conn


def _touch_pooled_conn(scheme: str, netloc: str) -> None:
    conns: dict[tuple[str, str], tuple[http.client.HTTPConnection, float]] | None = getattr(_TLS_POOL, "conns", None)
    if not conns:
        return
    entry = conns.get((scheme, netloc))
    if entry is not None:
        conns[(scheme, netloc)] = (entry[0], time.monotonic())


def _drop_pooled_conn(scheme: str, netloc: str) -> None:
    conns: dict[tuple[str, str], tuple[http.client.HTTPConnection, float]] | None = getattr(_TLS_POOL, "conns", None)
    if not conns:
        return
    entry = conns.pop((scheme, netloc), None)
    if entry is not None:
        try:
            entry[0].close()
        except Exception:
            pass


def _default_transport(method: str, url: str, headers: dict[str, str], timeout: float) -> tuple[int, str]:
    """Thread-local HTTP/1.1 Keep-Alive transport avoiding per-call TLS handshakes."""
    parsed = urllib.parse.urlparse(url)
    target = parsed.path + (f"?{parsed.query}" if parsed.query else "")
    req_headers = {"Connection": "keep-alive", **headers}
    method_u = method.upper()
    # Retire idle pooled sockets aggressively before non-idempotent POST so Binance idle drops don't fail POSTs.
    max_idle_sec = 5.0 if method_u == "POST" else 20.0
    # Safe to retry stale keep-alive socket drop once for GET or idempotent clientOrderId DELETE.
    max_attempts = 2 if method_u in {"GET", "DELETE"} else 1
    last_exc: Exception | None = None
    for attempt in range(max_attempts):
        conn = _get_pooled_conn(parsed.scheme, parsed.netloc, timeout, max_idle_sec=max_idle_sec)
        try:
            conn.request(method_u, target, headers=req_headers)
            resp = conn.getresponse()
            raw = resp.read().decode("utf-8", errors="replace")
            if resp.getheader("Connection", "").lower() == "close":
                _drop_pooled_conn(parsed.scheme, parsed.netloc)
            else:
                _touch_pooled_conn(parsed.scheme, parsed.netloc)
            return int(resp.status), raw
        except (http.client.HTTPException, OSError) as exc:
            _drop_pooled_conn(parsed.scheme, parsed.netloc)
            last_exc = exc
            if attempt + 1 >= max_attempts:
                raise
    assert last_exc is not None
    raise last_exc


def _parse_decimal(val: Any, default: str = "0") -> Decimal:
    if val is None or val == "":
        return Decimal(default)
    return Decimal(str(val))


class BinanceUmClient:
    """Isolated Binance UM Futures / Portfolio Margin client for Plan Z1."""

    ACCOUNT_TYPES = ("PORTFOLIO_MARGIN", "STANDARD", "TESTNET")

    def __init__(
        self,
        *,
        api_key: str,
        api_secret: str,
        account_type: str = "PORTFOLIO_MARGIN",
        symbol: str = "ETHUSDC",
        client_prefix: str = "Z1B218",
        recv_window: int = 15000,
        timeout: float = 15.0,
        transport: HttpTransport | None = None,
    ) -> None:
        acct = account_type.strip().upper()
        if acct not in self.ACCOUNT_TYPES:
            raise ValueError(f"unsupported account_type {account_type!r}; expected {self.ACCOUNT_TYPES}")
        self.api_key = api_key.strip()
        self.api_secret = api_secret.strip()
        if not self.api_key or not self.api_secret:
            raise ValueError("api_key and api_secret must be non-empty")
        self.account_type = acct
        self.symbol = symbol.strip().upper()
        self.client_prefix = client_prefix.strip()
        if not self.client_prefix:
            raise ValueError("client_prefix must be non-empty")
        self.recv_window = int(recv_window)
        self.timeout = float(timeout)
        self._transport = transport or _default_transport
        self._time_lock = threading.Lock()
        self._time_offset_ms = 0
        self._last_time_sync_mono = 0.0
        self.effective_position_mode: str | None = None  # "ONE_WAY" or "HEDGE"

    @property
    def trade_base_url(self) -> str:
        if self.account_type == "PORTFOLIO_MARGIN":
            return "https://papi.binance.com"
        if self.account_type == "TESTNET":
            return "https://testnet.binancefuture.com"
        return "https://fapi.binance.com"

    @property
    def market_base_url(self) -> str:
        if self.account_type == "TESTNET":
            return "https://testnet.binancefuture.com"
        return "https://fapi.binance.com"

    def _private_path(self, name: str) -> str:
        if self.account_type == "PORTFOLIO_MARGIN":
            if name == "account":
                return "/papi/v1/account"
            if name == "balance":
                return "/papi/v1/balance"
            return f"/papi/v1/um/{name}"
        if name == "account":
            return "/fapi/v2/account"
        if name == "balance":
            return "/fapi/v2/balance"
        if name == "positionRisk":
            return "/fapi/v3/positionRisk"
        return f"/fapi/v1/{name}"

    def _call(
        self,
        method: str,
        base_url: str,
        path: str,
        params: dict[str, Any] | None = None,
        *,
        signed: bool = False,
        _1021_attempt: int = 0,
    ) -> Any:
        if signed and self._last_time_sync_mono > 0.0 and (time.monotonic() - self._last_time_sync_mono) >= 300.0:
            self.sync_server_time()

        q = {k: str(v) for k, v in (params or {}).items() if v is not None}
        headers = {"User-Agent": "alpha-mining-live-z1/1.0"}
        if signed:
            q["timestamp"] = str(int(time.time() * 1000) + self._time_offset_ms)
            q["recvWindow"] = str(self.recv_window)
            query_str = urllib.parse.urlencode(list(q.items()))
            sig = hmac.new(
                self.api_secret.encode("utf-8"),
                query_str.encode("utf-8"),
                hashlib.sha256,
            ).hexdigest()
            full_query = f"{query_str}&signature={sig}"
            headers["X-MBX-APIKEY"] = self.api_key
        else:
            full_query = urllib.parse.urlencode(list(q.items()))

        url = f"{base_url}{path}" + (f"?{full_query}" if full_query else "")
        status, raw = self._transport(method.upper(), url, headers, self.timeout)
        try:
            payload = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            payload = {"msg": raw}

        if status >= 400 or (isinstance(payload, dict) and isinstance(payload.get("code"), int) and payload["code"] < 0):
            code = payload.get("code") if isinstance(payload, dict) else None
            msg = str(payload.get("msg", raw)) if isinstance(payload, dict) else raw
            # Binance rejects -1021 (timestamp outside recvWindow) before order execution;
            # re-sync server clock with safety bias and retry up to 2 times cleanly.
            if signed and code == -1021 and _1021_attempt < 2:
                self.sync_server_time(extra_lag_ms=500 * (_1021_attempt + 1))
                return self._call(
                    method,
                    base_url,
                    path,
                    params,
                    signed=True,
                    _1021_attempt=_1021_attempt + 1,
                )
            raise BinanceApiError(status, code, msg, path=path)
        return payload

    def sync_server_time(self, *, extra_lag_ms: int = 0) -> int:
        with self._time_lock:
            t0 = int(time.time() * 1000)
            data = self._call("GET", self.market_base_url, "/fapi/v1/time", signed=False)
            t1 = int(time.time() * 1000)
            srv = int(data["serverTime"])
            local_mid = (t0 + t1) // 2
            # Bias -250ms behind server time so timestamps never exceed Binance's +1000ms ahead limit
            # (and absorb any fapi-vs-papi clock skew on Portfolio Margin).
            self._time_offset_ms = (srv - local_mid) - 250 - int(extra_lag_ms)
            self._last_time_sync_mono = time.monotonic()
            return self._time_offset_ms

    def fetch_symbol_filters(self) -> SymbolFilters:
        data = self._call("GET", self.market_base_url, "/fapi/v1/exchangeInfo", signed=False)
        symbols = data.get("symbols") or []
        match = next((s for s in symbols if str(s.get("symbol", "")).upper() == self.symbol), None)
        if not isinstance(match, dict):
            raise BinanceApiError(404, None, f"symbol {self.symbol} not found in exchangeInfo", "/fapi/v1/exchangeInfo")
        fmap = {str(f.get("filterType")): f for f in (match.get("filters") or []) if isinstance(f, dict)}
        pf = fmap.get("PRICE_FILTER") or {}
        ls = fmap.get("LOT_SIZE") or {}
        mn = fmap.get("MIN_NOTIONAL") or {}
        pp = fmap.get("PERCENT_PRICE") or {}
        return SymbolFilters(
            symbol=self.symbol,
            tick_size=_parse_decimal(pf.get("tickSize"), "0.01"),
            step_size=_parse_decimal(ls.get("stepSize"), "0.001"),
            min_qty=_parse_decimal(ls.get("minQty"), "0.001"),
            min_notional=_parse_decimal(mn.get("notional"), "20"),
            pct_up=_parse_decimal(pp.get("multiplierUp"), "1.05"),
            pct_down=_parse_decimal(pp.get("multiplierDown"), "0.95"),
            quote_asset=str(match.get("quoteAsset") or "USDC"),
        )

    def resolve_position_mode(self) -> str:
        endpoint = "accountConfig" if self.account_type == "PORTFOLIO_MARGIN" else "positionSide/dual"
        res = self._call("GET", self.trade_base_url, self._private_path(endpoint), signed=True)
        dual = bool(res.get("dualSidePosition")) if isinstance(res, dict) else False
        mode = "HEDGE" if dual else "ONE_WAY"
        self.effective_position_mode = mode
        return mode

    def fetch_account_summary(self) -> dict[str, Any]:
        """Return normalized exchange balance/position metrics cleanly for UI display."""
        with ThreadPoolExecutor(max_workers=3) as pool:
            f_acct = pool.submit(self._call, "GET", self.trade_base_url, self._private_path("account"), None, signed=True)
            f_pos = pool.submit(
                self._call, "GET", self.trade_base_url, self._private_path("positionRisk"), {"symbol": self.symbol}, signed=True
            )
            f_bal = (
                pool.submit(self._call, "GET", self.trade_base_url, self._private_path("balance"), None, signed=True)
                if self.account_type == "PORTFOLIO_MARGIN"
                else None
            )
            acct = f_acct.result()
            positions = f_pos.result()
            bal_rows = f_bal.result() if f_bal is not None else None
        pos_list = positions if isinstance(positions, list) else []
        matching = [p for p in pos_list if str(p.get("symbol", "")).upper() == self.symbol]
        pos_qty = sum((float(p.get("positionAmt") or 0.0) for p in matching), 0.0)
        unr_pnl = sum((float(p.get("unRealizedProfit") or p.get("unrealizedProfit") or 0.0) for p in matching), 0.0)
        mark_price = max((float(p.get("markPrice") or 0.0) for p in matching), default=0.0)

        if self.account_type == "PORTFOLIO_MARGIN":
            usdc_row = next(
                (r for r in (bal_rows if isinstance(bal_rows, list) else []) if str(r.get("asset", "")).upper() == "USDC"),
                {},
            )
            equity = float(acct.get("accountEquity") or 0.0)
            avail = float(acct.get("totalAvailableBalance") or 0.0)
            usdc_wallet = float(usdc_row.get("crossWalletBalance") or usdc_row.get("umWalletBalance") or equity)
            return {
                "account_type": self.account_type,
                "status": str(acct.get("accountStatus") or "NORMAL"),
                "equity": equity,
                "wallet_balance": usdc_wallet,
                "available_balance": avail,
                "uni_mmr": float(acct.get("uniMMR") or 0.0),
                "exchange_pos_qty": pos_qty,
                "exchange_unrealized_pnl": unr_pnl,
                "mark_price": mark_price,
                "asset_unit": "USD / USDC",
            }

        assets = acct.get("assets") or []
        quote_row = next((a for a in assets if str(a.get("asset", "")).upper() == "USDC"), None)
        if quote_row is None:
            quote_row = next((a for a in assets if str(a.get("asset", "")).upper() == "USDT"), {})
        total_mb = float(acct.get("totalMarginBalance") or 0.0)
        total_mm = float(acct.get("totalMaintMargin") or 0.0)
        std_mmr = round(total_mb / total_mm, 4) if total_mm > 1e-9 else 0.0
        return {
            "account_type": self.account_type,
            "status": "NORMAL" if acct.get("canTrade", True) else "RESTRICTED",
            "equity": float(quote_row.get("marginBalance") or total_mb or 0.0),
            "wallet_balance": float(quote_row.get("walletBalance") or acct.get("totalWalletBalance") or 0.0),
            "available_balance": float(quote_row.get("availableBalance") or acct.get("availableBalance") or 0.0),
            "uni_mmr": std_mmr,
            "exchange_pos_qty": pos_qty,
            "exchange_unrealized_pnl": unr_pnl,
            "mark_price": mark_price,
            "asset_unit": str(quote_row.get("asset") or "USDC"),
        }

    def fetch_book_ticker(self) -> tuple[float, float]:
        res = self._call("GET", self.market_base_url, "/fapi/v1/ticker/bookTicker", {"symbol": self.symbol}, signed=False)
        return float(res["bidPrice"]), float(res["askPrice"])

    def fetch_mark_price(self) -> float:
        res = self._call("GET", self.market_base_url, "/fapi/v1/premiumIndex", {"symbol": self.symbol}, signed=False)
        return float(res["markPrice"])

    def fetch_klines(self, interval: str = "1m", limit: int = 250) -> list[Bar]:
        rows = self._call(
            "GET",
            self.market_base_url,
            "/fapi/v1/klines",
            {"symbol": self.symbol, "interval": interval, "limit": int(limit)},
            signed=False,
        )
        bars: list[Bar] = []
        for r in rows if isinstance(rows, list) else []:
            bars.append(
                Bar(
                    open_time_ms=int(r[0]),
                    open=float(r[1]),
                    high=float(r[2]),
                    low=float(r[3]),
                    close=float(r[4]),
                    volume=float(r[5]),
                    close_time_ms=int(r[6]),
                )
            )
        return bars

    def fetch_owned_open_orders(self) -> list[dict[str, Any]]:
        """Return ONLY open orders whose clientOrderId starts with our bot prefix (`MANAGED_ONLY`)."""
        rows = self._call(
            "GET",
            self.trade_base_url,
            self._private_path("openOrders"),
            {"symbol": self.symbol},
            signed=True,
        )
        if not isinstance(rows, list):
            return []
        return [o for o in rows if str(o.get("clientOrderId", "")).startswith(self.client_prefix)]

    def fetch_order_by_client_id(self, client_order_id: str, *, order_id: str = "") -> dict[str, Any]:
        if not client_order_id.startswith(self.client_prefix):
            raise ValueError(f"refusing to inspect non-bot order {client_order_id!r}")
        try:
            return self._call(
                "GET",
                self.trade_base_url,
                self._private_path("order"),
                {"symbol": self.symbol, "origClientOrderId": client_order_id},
                signed=True,
            )
        except BinanceApiError as exc:
            oid = str(order_id or "").strip()
            if oid and exc.code in (-2013, -2011):
                return self._call(
                    "GET",
                    self.trade_base_url,
                    self._private_path("order"),
                    {"symbol": self.symbol, "orderId": oid},
                    signed=True,
                )
            raise

    def fetch_user_trades(self, limit: int = 200) -> list[dict[str, Any]]:
        rows = self._call(
            "GET",
            self.trade_base_url,
            self._private_path("userTrades"),
            {"symbol": self.symbol, "limit": int(limit)},
            signed=True,
        )
        return rows if isinstance(rows, list) else []

    def place_limit_order(
        self,
        *,
        side: str,
        qty: Decimal,
        price: Decimal,
        client_order_id: str,
        time_in_force: str = "GTX",
        reduce_only: bool = False,
    ) -> dict[str, Any]:
        if not client_order_id.startswith(self.client_prefix):
            raise ValueError(f"client_order_id must start with {self.client_prefix!r}")
        side_u = side.strip().upper()
        if side_u not in {"BUY", "SELL"}:
            raise ValueError(f"invalid side {side!r}")
        if qty <= 0 or price <= 0:
            raise ValueError("qty and price must be positive")
        mode = self.effective_position_mode or self.resolve_position_mode()
        params: dict[str, Any] = {
            "symbol": self.symbol,
            "side": side_u,
            "positionSide": "LONG" if mode == "HEDGE" else "BOTH",
            "type": "LIMIT",
            "timeInForce": time_in_force,
            "quantity": f"{qty.normalize():f}",
            "price": f"{price.normalize():f}",
            "newClientOrderId": client_order_id,
            "newOrderRespType": "RESULT",
        }
        # Binance rejects reduceOnly in HEDGE mode (positionSide=LONG already restricts closing LONG).
        if reduce_only and mode == "ONE_WAY":
            params["reduceOnly"] = "true"
        return self._call("POST", self.trade_base_url, self._private_path("order"), params, signed=True)

    def cancel_owned_order(self, client_order_id: str) -> dict[str, Any]:
        """Cancel ONE bot-owned order; strictly rejects non-bot clientOrderId."""
        if not client_order_id.startswith(self.client_prefix):
            raise ValueError(f"MANAGED_ONLY guard blocked cancel of foreign order {client_order_id!r}")
        return self._call(
            "DELETE",
            self.trade_base_url,
            self._private_path("order"),
            {"symbol": self.symbol, "origClientOrderId": client_order_id},
            signed=True,
        )

    def fetch_options_balance(self, asset: str = "USDT") -> dict[str, Any]:
        """Read Binance Options wallet balance via EAPI (`GET /eapi/v1/account`)."""
        want = asset.strip().upper() or "USDT"
        res = self._call("GET", "https://eapi.binance.com", "/eapi/v1/account", None, signed=True)
        rows = res.get("asset") if isinstance(res, dict) else []
        match = next((r for r in (rows if isinstance(rows, list) else []) if str(r.get("asset", "")).upper() == want), {})
        return {
            "asset": want,
            "available": float(match.get("available") or 0.0),
            "equity": float(match.get("equity") or 0.0),
            "margin_balance": float(match.get("marginBalance") or 0.0),
            "unrealized_pnl": float(match.get("unrealizedPNL") or 0.0),
        }

    def universal_transfer(
        self,
        *,
        transfer_type: str,
        asset: str,
        amount: Decimal | float,
    ) -> dict[str, Any]:
        """Execute one Binance Universal Transfer (`POST /sapi/v1/asset/transfer`)."""
        amt_d = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
        if amt_d <= 0:
            raise ValueError(f"transfer amount must be positive, got {amount!r}")
        params = {
            "type": transfer_type.strip().upper(),
            "asset": asset.strip().upper(),
            "amount": f"{amt_d.normalize():f}",
        }
        res = self._call("POST", "https://api.binance.com", "/sapi/v1/asset/transfer", params, signed=True)
        tran_id = str(res.get("tranId") or "") if isinstance(res, dict) else ""
        return {"tranId": tran_id, "type": params["type"], "asset": params["asset"], "amount": float(amt_d)}

    def transfer_option_to_futures(
        self,
        *,
        asset: str = "USDT",
        amount: Decimal | float,
        resume_from_spot: bool = False,
    ) -> dict[str, Any]:
        """Transfer collateral from Binance Options wallet into Futures / Portfolio Margin.

        - STANDARD USD-M Futures: 1-hop (`OPTION_UMFUTURE`)
        - PORTFOLIO_MARGIN: 2-hop (`OPTION_MAIN` -> `MAIN_PORTFOLIO_MARGIN`) with safe Hop-2 resume.
        """
        want_asset = asset.strip().upper() or "USDT"
        if self.account_type == "PORTFOLIO_MARGIN":
            tran_id_1 = ""
            if not resume_from_spot:
                hop1 = self.universal_transfer(transfer_type="OPTION_MAIN", asset=want_asset, amount=amount)
                tran_id_1 = hop1["tranId"]
            try:
                hop2 = self.universal_transfer(transfer_type="MAIN_PORTFOLIO_MARGIN", asset=want_asset, amount=amount)
            except Exception as exc:
                # Attach hop1 info so caller persists Spot-pending recovery without double-pulling Options
                err = RuntimeError(f"HOP2_FAILED_AFTER_HOP1({tran_id_1}): {exc}")
                setattr(err, "hop1_tran_id", tran_id_1)
                raise err from exc
            return {
                "route": "OPTION->MAIN->PORTFOLIO_MARGIN",
                "asset": want_asset,
                "amount": hop2["amount"],
                "tran_id_1": tran_id_1,
                "tran_id_2": hop2["tranId"],
            }
        hop = self.universal_transfer(transfer_type="OPTION_UMFUTURE", asset=want_asset, amount=amount)
        return {
            "route": "OPTION->UMFUTURE",
            "asset": want_asset,
            "amount": hop["amount"],
            "tran_id_1": hop["tranId"],
            "tran_id_2": "",
        }


def compute_safe_order_qty(
    *,
    price: Decimal,
    filters: SymbolFilters,
    base_qty: Decimal = Decimal("0.012"),
    min_notional_usdc: Decimal = Decimal("20.5"),
    auto_min_notional: bool = True,
) -> Decimal:
    """Compute step-aligned ETH quantity from either Min Notional (USDC) or Base Lot (ETH)."""
    if not math.isfinite(float(price)) or price <= 0:
        raise ValueError(f"invalid price {price!r}")
    if auto_min_notional:
        raw_qty = min_notional_usdc / price
        qty = filters.round_qty_up(max(raw_qty, filters.min_qty))
    else:
        qty = filters.round_qty_up(max(base_qty, filters.min_qty))
    return max(qty, filters.min_qty)
