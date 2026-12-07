use std::str::FromStr;
use std::time::Duration;

use async_trait::async_trait;
use chrono::Utc;
use reqwest::Client;
use risk_gate::{ApprovedOrder, OrderSide, TimeInForce};
use rust_decimal::Decimal;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use trading_core::{Bar, SymbolFilters};

use crate::error::{ExchangeError, ExchangeResult};
use crate::signing::ZeroizedCredentials;
use crate::venue::{AccountSummary, BookTicker, ExchangeOrder, ExchangeVenue, OrderReceipt};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "SCREAMING_SNAKE_CASE")]
pub enum AccountType {
    PortfolioMargin,
    Standard,
    Testnet,
}

impl AccountType {
    #[must_use]
    pub const fn as_str(self) -> &'static str {
        match self {
            Self::PortfolioMargin => "PORTFOLIO_MARGIN",
            Self::Standard => "STANDARD",
            Self::Testnet => "TESTNET",
        }
    }

    pub fn parse(raw: &str) -> ExchangeResult<Self> {
        match raw.trim().to_ascii_uppercase().as_str() {
            "PORTFOLIO_MARGIN" | "PM" => Ok(Self::PortfolioMargin),
            "STANDARD" | "UM" | "FAPI" => Ok(Self::Standard),
            "TESTNET" => Ok(Self::Testnet),
            other => Err(ExchangeError::InvalidConfig(format!(
                "unsupported account_type {other:?}; expected PORTFOLIO_MARGIN, STANDARD, or TESTNET"
            ))),
        }
    }
}

#[derive(Debug, Clone)]
pub struct BinanceEndpoints {
    pub market_rest_base: String,
    pub trade_rest_base: String,
    /// Binance Futures split-endpoint public orderbook stream base (`@bookTicker`).
    pub public_ws_base: String,
    /// Binance Futures split-endpoint market stream base (`@kline_1m`, trades, markPrice).
    pub market_ws_base: String,
    pub user_ws_base: String,
    pub order_prefix_path: String,
}

impl BinanceEndpoints {
    #[must_use]
    pub fn for_account_type(account_type: AccountType) -> Self {
        match account_type {
            AccountType::PortfolioMargin => Self {
                market_rest_base: "https://fapi.binance.com".into(),
                trade_rest_base: "https://papi.binance.com".into(),
                public_ws_base: "wss://fstream.binance.com/public".into(),
                market_ws_base: "wss://fstream.binance.com/market".into(),
                user_ws_base: "wss://fstream.binance.com/pm/ws".into(),
                order_prefix_path: "/papi/v1/um".into(),
            },
            AccountType::Standard => Self {
                market_rest_base: "https://fapi.binance.com".into(),
                trade_rest_base: "https://fapi.binance.com".into(),
                public_ws_base: "wss://fstream.binance.com/public".into(),
                market_ws_base: "wss://fstream.binance.com/market".into(),
                user_ws_base: "wss://fstream.binance.com/ws".into(),
                order_prefix_path: "/fapi/v1".into(),
            },
            AccountType::Testnet => Self {
                market_rest_base: "https://testnet.binancefuture.com".into(),
                trade_rest_base: "https://testnet.binancefuture.com".into(),
                public_ws_base: "wss://stream.binancefuture.com".into(),
                market_ws_base: "wss://stream.binancefuture.com".into(),
                user_ws_base: "wss://stream.binancefuture.com/ws".into(),
                order_prefix_path: "/fapi/v1".into(),
            },
        }
    }
}

fn parse_dec(v: Option<&Value>, default: &str) -> Decimal {
    let raw = match v {
        Some(Value::String(s)) if !s.trim().is_empty() => s.trim(),
        Some(Value::Number(n)) => {
            return Decimal::from_str(&n.to_string()).unwrap_or(Decimal::ZERO)
        }
        _ => default,
    };
    Decimal::from_str(raw).unwrap_or_else(|_| Decimal::from_str(default).unwrap_or(Decimal::ZERO))
}

fn parse_f64(v: Option<&Value>) -> f64 {
    match v {
        Some(Value::Number(n)) => n.as_f64().unwrap_or(0.0),
        Some(Value::String(s)) => s.parse::<f64>().unwrap_or(0.0),
        _ => 0.0,
    }
}

/// Async Binance HTTP/2 REST client supporting Public Read-Only and RAM-only Signed sessions.
///
/// Notice: bulk `cancelAllOpenOrders` is intentionally NOT implemented.
#[derive(Clone)]
pub struct BinanceClient {
    http: Client,
    account_type: AccountType,
    endpoints: BinanceEndpoints,
    client_prefix: String,
    recv_window_ms: u64,
    credentials: Option<ZeroizedCredentials>,
}

impl BinanceClient {
    pub fn new_public(
        account_type: AccountType,
        client_prefix: impl Into<String>,
    ) -> ExchangeResult<Self> {
        let prefix = client_prefix.into().trim().to_string();
        if prefix.is_empty() {
            return Err(ExchangeError::InvalidConfig(
                "client_prefix must be non-empty".into(),
            ));
        }
        let http = Client::builder()
            .timeout(Duration::from_secs(12))
            .pool_idle_timeout(Duration::from_secs(20))
            .tcp_nodelay(true)
            .build()?;
        Ok(Self {
            http,
            account_type,
            endpoints: BinanceEndpoints::for_account_type(account_type),
            client_prefix: prefix,
            recv_window_ms: 15_000,
            credentials: None,
        })
    }

    pub fn new_signed(
        account_type: AccountType,
        client_prefix: impl Into<String>,
        credentials: ZeroizedCredentials,
    ) -> ExchangeResult<Self> {
        let mut client = Self::new_public(account_type, client_prefix)?;
        client.credentials = Some(credentials);
        Ok(client)
    }

    #[must_use]
    pub fn endpoints(&self) -> &BinanceEndpoints {
        &self.endpoints
    }

    #[must_use]
    pub const fn account_type(&self) -> AccountType {
        self.account_type
    }

    #[must_use]
    pub fn client_prefix(&self) -> &str {
        &self.client_prefix
    }

    async fn get_public_json(&self, path: &str, query: &[(&str, String)]) -> ExchangeResult<Value> {
        let url = format!("{}{path}", self.endpoints.market_rest_base);
        let resp = self.http.get(&url).query(query).send().await?;
        let status = resp.status().as_u16();
        let text = resp.text().await?;
        if status >= 400 {
            let parsed: Value = serde_json::from_str(&text).unwrap_or(Value::Null);
            return Err(ExchangeError::Api {
                status,
                code: parsed.get("code").and_then(Value::as_i64),
                msg: parsed
                    .get("msg")
                    .and_then(Value::as_str)
                    .unwrap_or(&text)
                    .to_string(),
                path: path.to_string(),
            });
        }
        Ok(serde_json::from_str(&text)?)
    }

    async fn signed_request(
        &self,
        method: reqwest::Method,
        path: &str,
        mut params: Vec<(&str, String)>,
    ) -> ExchangeResult<Value> {
        let creds = self.credentials.as_ref().ok_or_else(|| {
            ExchangeError::InvalidConfig("signed endpoint requires RAM credentials".into())
        })?;
        params.push(("recvWindow", self.recv_window_ms.to_string()));
        params.push(("timestamp", Utc::now().timestamp_millis().to_string()));

        let query = params
            .iter()
            .map(|(k, v)| format!("{k}={v}"))
            .collect::<Vec<_>>()
            .join("&");
        let sig = creds.sign(&query);
        let url = format!(
            "{}{path}?{query}&signature={sig}",
            self.endpoints.trade_rest_base
        );

        let resp = self
            .http
            .request(method, &url)
            .header("X-MBX-APIKEY", creds.api_key())
            .send()
            .await?;
        let status = resp.status().as_u16();
        let text = resp.text().await?;
        if status >= 400 {
            let parsed: Value = serde_json::from_str(&text).unwrap_or(Value::Null);
            return Err(ExchangeError::Api {
                status,
                code: parsed.get("code").and_then(Value::as_i64),
                msg: parsed
                    .get("msg")
                    .and_then(Value::as_str)
                    .unwrap_or(&text)
                    .to_string(),
                path: path.to_string(),
            });
        }
        Ok(serde_json::from_str(&text)?)
    }

    /// Create a User Data Stream `listenKey` for real-time fill push events.
    pub async fn create_listen_key(&self) -> ExchangeResult<String> {
        let creds = self.credentials.as_ref().ok_or_else(|| {
            ExchangeError::InvalidConfig("listenKey requires RAM credentials".into())
        })?;
        let path = match self.account_type {
            AccountType::PortfolioMargin => "/papi/v1/listenKey",
            AccountType::Standard | AccountType::Testnet => "/fapi/v1/listenKey",
        };
        let url = format!("{}{path}", self.endpoints.trade_rest_base);
        let resp = self
            .http
            .post(&url)
            .header("X-MBX-APIKEY", creds.api_key())
            .send()
            .await?;
        let status = resp.status().as_u16();
        let text = resp.text().await?;
        if status >= 400 {
            return Err(ExchangeError::Api {
                status,
                code: None,
                msg: text,
                path: path.to_string(),
            });
        }
        let parsed: Value = serde_json::from_str(&text)?;
        parsed
            .get("listenKey")
            .and_then(Value::as_str)
            .map(ToString::to_string)
            .ok_or_else(|| ExchangeError::WebSocket("missing listenKey in response".into()))
    }
}

#[async_trait]
impl ExchangeVenue for BinanceClient {
    async fn fetch_symbol_filters(&self, symbol: &str) -> ExchangeResult<SymbolFilters> {
        let sym = symbol.trim().to_ascii_uppercase();
        let data = self.get_public_json("/fapi/v1/exchangeInfo", &[]).await?;
        let symbols = data
            .get("symbols")
            .and_then(Value::as_array)
            .ok_or_else(|| ExchangeError::InvalidConfig("exchangeInfo missing symbols".into()))?;
        let info = symbols
            .iter()
            .find(|s| s.get("symbol").and_then(Value::as_str) == Some(sym.as_str()))
            .ok_or_else(|| ExchangeError::InvalidConfig(format!("symbol {sym} not found")))?;

        let mut tick_size = Decimal::new(1, 2);
        let mut step_size = Decimal::new(1, 3);
        let mut min_qty = Decimal::new(1, 3);
        let mut min_notional = Decimal::from(5);
        let mut pct_up = Decimal::new(105, 2);
        let mut pct_down = Decimal::new(95, 2);

        if let Some(filters) = info.get("filters").and_then(Value::as_array) {
            for f in filters {
                match f.get("filterType").and_then(Value::as_str) {
                    Some("PRICE_FILTER") => tick_size = parse_dec(f.get("tickSize"), "0.01"),
                    Some("LOT_SIZE") => {
                        step_size = parse_dec(f.get("stepSize"), "0.001");
                        min_qty = parse_dec(f.get("minQty"), "0.001");
                    }
                    Some("MIN_NOTIONAL") => min_notional = parse_dec(f.get("notional"), "5"),
                    Some("PERCENT_PRICE") => {
                        pct_up = parse_dec(f.get("multiplierUp"), "1.05");
                        pct_down = parse_dec(f.get("multiplierDown"), "0.95");
                    }
                    _ => {}
                }
            }
        }
        let quote_asset = info
            .get("quoteAsset")
            .and_then(Value::as_str)
            .unwrap_or("USDC")
            .to_string();

        Ok(SymbolFilters {
            symbol: sym,
            tick_size,
            step_size,
            min_qty,
            min_notional,
            pct_up,
            pct_down,
            quote_asset,
        })
    }

    async fn fetch_klines_1m(&self, symbol: &str, limit: usize) -> ExchangeResult<Vec<Bar>> {
        let sym = symbol.trim().to_ascii_uppercase();
        let clamped = limit.clamp(1, 1500);
        let data = self
            .get_public_json(
                "/fapi/v1/klines",
                &[
                    ("symbol", sym),
                    ("interval", "1m".into()),
                    ("limit", clamped.to_string()),
                ],
            )
            .await?;
        let arr = data
            .as_array()
            .ok_or_else(|| ExchangeError::InvalidConfig("klines response not an array".into()))?;
        let mut bars = Vec::with_capacity(arr.len());
        for row in arr {
            if let Some(cols) = row.as_array() {
                if cols.len() >= 7 {
                    bars.push(Bar {
                        open_time_ms: cols[0].as_i64().unwrap_or(0),
                        open: parse_f64(cols.get(1)),
                        high: parse_f64(cols.get(2)),
                        low: parse_f64(cols.get(3)),
                        close: parse_f64(cols.get(4)),
                        volume: parse_f64(cols.get(5)),
                        close_time_ms: cols[6].as_i64().unwrap_or(0),
                    });
                }
            }
        }
        Ok(bars)
    }

    async fn fetch_book_ticker(&self, symbol: &str) -> ExchangeResult<BookTicker> {
        let sym = symbol.trim().to_ascii_uppercase();
        let data = self
            .get_public_json("/fapi/v1/ticker/bookTicker", &[("symbol", sym.clone())])
            .await?;
        Ok(BookTicker {
            symbol: sym,
            bid: parse_dec(data.get("bidPrice"), "0"),
            ask: parse_dec(data.get("askPrice"), "0"),
            event_time_ms: data
                .get("time")
                .and_then(Value::as_i64)
                .unwrap_or_else(|| Utc::now().timestamp_millis()),
        })
    }

    async fn fetch_mark_price(&self, symbol: &str) -> ExchangeResult<Decimal> {
        let sym = symbol.trim().to_ascii_uppercase();
        let data = self
            .get_public_json("/fapi/v1/premiumIndex", &[("symbol", sym)])
            .await?;
        Ok(parse_dec(data.get("markPrice"), "0"))
    }

    async fn fetch_account_summary(&self, symbol: &str) -> ExchangeResult<AccountSummary> {
        let sym = symbol.trim().to_ascii_uppercase();
        match self.account_type {
            AccountType::PortfolioMargin => {
                let acct = self
                    .signed_request(reqwest::Method::GET, "/papi/v1/account", vec![])
                    .await?;
                let um = self
                    .signed_request(reqwest::Method::GET, "/papi/v1/um/account", vec![])
                    .await?;
                let (pos_qty, unr_pnl) = extract_symbol_position(&um, &sym);
                Ok(AccountSummary {
                    account_type: self.account_type.as_str().into(),
                    equity_usd: parse_dec(acct.get("accountEquity"), "0"),
                    wallet_balance_usd: parse_dec(acct.get("actualEquity"), "0"),
                    available_balance_usd: parse_dec(acct.get("virtualMaxWithdrawAmount"), "0"),
                    uni_mmr: parse_dec(acct.get("uniMMR"), "0"),
                    position_qty: pos_qty,
                    unrealized_pnl_usd: unr_pnl,
                })
            }
            AccountType::Standard | AccountType::Testnet => {
                let acct = self
                    .signed_request(reqwest::Method::GET, "/fapi/v2/account", vec![])
                    .await?;
                let (pos_qty, unr_pnl) = extract_symbol_position(&acct, &sym);
                Ok(AccountSummary {
                    account_type: self.account_type.as_str().into(),
                    equity_usd: parse_dec(acct.get("totalMarginBalance"), "0"),
                    wallet_balance_usd: parse_dec(acct.get("totalWalletBalance"), "0"),
                    available_balance_usd: parse_dec(acct.get("availableBalance"), "0"),
                    uni_mmr: Decimal::ZERO,
                    position_qty: pos_qty,
                    unrealized_pnl_usd: unr_pnl,
                })
            }
        }
    }

    async fn fetch_owned_open_orders(&self, symbol: &str) -> ExchangeResult<Vec<ExchangeOrder>> {
        let sym = symbol.trim().to_ascii_uppercase();
        let path = format!("{}/openOrders", self.endpoints.order_prefix_path);
        let data = self
            .signed_request(reqwest::Method::GET, &path, vec![("symbol", sym)])
            .await?;
        let arr = data.as_array().cloned().unwrap_or_default();
        let mut owned = Vec::new();
        for o in arr {
            let cid = o
                .get("clientOrderId")
                .and_then(Value::as_str)
                .unwrap_or("")
                .to_string();
            if !cid.starts_with(&self.client_prefix) {
                continue;
            }
            owned.push(ExchangeOrder {
                order_id: value_id_string(o.get("orderId")),
                client_order_id: cid,
                symbol: o
                    .get("symbol")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string(),
                side: o
                    .get("side")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string(),
                status: o
                    .get("status")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string(),
                price: parse_dec(o.get("price"), "0"),
                orig_qty: parse_dec(o.get("origQty"), "0"),
                executed_qty: parse_dec(o.get("executedQty"), "0"),
                avg_price: parse_dec(o.get("avgPrice"), "0"),
                reduce_only: o
                    .get("reduceOnly")
                    .and_then(Value::as_bool)
                    .unwrap_or(false),
            });
        }
        Ok(owned)
    }

    /// Submit an order that has ALREADY passed `risk_gate::RiskGate` (compile-time sealed `ApprovedOrder`).
    async fn submit_order(&self, approved: ApprovedOrder) -> ExchangeResult<OrderReceipt> {
        let ord = approved.order();
        let path = format!("{}/order", self.endpoints.order_prefix_path);
        let side = match ord.side {
            OrderSide::Buy => "BUY",
            OrderSide::Sell => "SELL",
        };
        let tif = match ord.time_in_force {
            TimeInForce::Gtx => "GTX",
            TimeInForce::Gtc => "GTC",
            TimeInForce::Ioc => "IOC",
        };
        let mut params = vec![
            ("symbol", ord.symbol.clone()),
            ("side", side.into()),
            ("type", "LIMIT".into()),
            ("timeInForce", tif.into()),
            ("quantity", ord.qty.normalize().to_string()),
            ("price", ord.price.normalize().to_string()),
            ("newClientOrderId", ord.client_order_id.clone()),
        ];
        if ord.reduce_only {
            params.push(("reduceOnly", "true".into()));
        }
        let resp = self
            .signed_request(reqwest::Method::POST, &path, params)
            .await?;
        Ok(OrderReceipt {
            order_id: value_id_string(resp.get("orderId")),
            client_order_id: resp
                .get("clientOrderId")
                .and_then(Value::as_str)
                .unwrap_or(&ord.client_order_id)
                .to_string(),
            status: resp
                .get("status")
                .and_then(Value::as_str)
                .unwrap_or("NEW")
                .to_string(),
            price: parse_dec(resp.get("price"), "0"),
            orig_qty: parse_dec(resp.get("origQty"), "0"),
            executed_qty: parse_dec(resp.get("executedQty"), "0"),
        })
    }

    /// Single-order cancellation strictly verifying `MANAGED_ONLY` prefix ownership.
    async fn cancel_owned_order(
        &self,
        symbol: &str,
        client_order_id: &str,
    ) -> ExchangeResult<OrderReceipt> {
        if !client_order_id.starts_with(&self.client_prefix) {
            return Err(ExchangeError::PrefixOwnershipViolation {
                cid: client_order_id.to_string(),
                prefix: self.client_prefix.clone(),
            });
        }
        let path = format!("{}/order", self.endpoints.order_prefix_path);
        let resp = self
            .signed_request(
                reqwest::Method::DELETE,
                &path,
                vec![
                    ("symbol", symbol.trim().to_ascii_uppercase()),
                    ("origClientOrderId", client_order_id.to_string()),
                ],
            )
            .await?;
        Ok(OrderReceipt {
            order_id: value_id_string(resp.get("orderId")),
            client_order_id: resp
                .get("clientOrderId")
                .and_then(Value::as_str)
                .unwrap_or(client_order_id)
                .to_string(),
            status: resp
                .get("status")
                .and_then(Value::as_str)
                .unwrap_or("CANCELED")
                .to_string(),
            price: parse_dec(resp.get("price"), "0"),
            orig_qty: parse_dec(resp.get("origQty"), "0"),
            executed_qty: parse_dec(resp.get("executedQty"), "0"),
        })
    }
}

fn value_id_string(v: Option<&Value>) -> String {
    match v {
        Some(Value::String(s)) => s.clone(),
        Some(Value::Number(n)) => n.to_string(),
        _ => String::new(),
    }
}

fn extract_symbol_position(acct: &Value, symbol: &str) -> (Decimal, Decimal) {
    if let Some(positions) = acct.get("positions").and_then(Value::as_array) {
        for pos in positions {
            if pos.get("symbol").and_then(Value::as_str) == Some(symbol) {
                let qty = parse_dec(pos.get("positionAmt"), "0");
                let unr = parse_dec(pos.get("unrealizedProfit"), "0");
                return (qty, unr);
            }
        }
    }
    (Decimal::ZERO, Decimal::ZERO)
}
