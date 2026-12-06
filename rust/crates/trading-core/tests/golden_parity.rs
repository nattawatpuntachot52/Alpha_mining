use std::fs;
use std::path::PathBuf;
use std::str::FromStr;

use proptest::prelude::*;
use rust_decimal::Decimal;
use serde::Deserialize;
use trading_core::{
    call_payoff, check_butterfly_convexity, check_call_bounds, check_put_bounds,
    check_strike_monotonicity, compute_safe_order_qty, compute_tp_price, create_signal_provider,
    create_spacing_provider, create_tp_policy, forward_payoff, put_call_parity_deviation,
    put_payoff, recommend_synthetic_long_call, recommend_synthetic_long_put,
    resolve_target_buy_price, within_spacing, Bar, SymbolFilters, SyntheticChoice, TpMode,
};

#[derive(Deserialize)]
struct GoldenFixture {
    symbol_filters: SymbolFilters,
    sizing_cases: Vec<SizingCase>,
    spacing_guard_cases: Vec<SpacingGuardCase>,
    bar_series: Vec<BarCase>,
    tp_cases: Vec<TpCase>,
    buy_target_cases: Vec<BuyTargetCase>,
    percent_price_bounds_cases: Vec<BoundsCase>,
}

#[derive(Deserialize)]
struct SizingCase {
    price: String,
    auto_min_notional: bool,
    min_notional_usdc: String,
    base_qty: String,
    expected_qty: String,
}

#[derive(Deserialize)]
struct SpacingGuardCase {
    a: String,
    b: String,
    spacing_pct: String,
    tick: String,
    expected_within: bool,
}

#[derive(Deserialize)]
struct BarCase {
    open_time_ms: i64,
    open: f64,
    high: f64,
    low: f64,
    close: f64,
    volume: f64,
    close_time_ms: i64,
    expected_hooke_5m: i8,
    expected_atr_spacing_pct: f64,
    expected_parkinson_spacing_pct: f64,
}

#[derive(Deserialize)]
struct TpCase {
    tp_mode: String,
    spacing_pct: f64,
    inventory_ratio: f64,
    avg_entry: String,
    qty: String,
    filled_buy_qty: String,
    raw_buy_fee: String,
    tp_net_pct: String,
    tp_fee_buffer_pct: String,
    bid: String,
    expected_eff_tp_pct: f64,
    expected_tp_price: String,
}

#[derive(Deserialize)]
struct BuyTargetCase {
    bid: String,
    ask: String,
    spacing_pct: String,
    held_entries: Vec<String>,
    expected_target_buy_price: String,
}

#[derive(Deserialize)]
struct BoundsCase {
    mark_price: String,
    expected_low: String,
    expected_high: String,
}

fn load_fixture() -> GoldenFixture {
    let mut path = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    path.push("../../fixtures/z1_golden_parity_v1.json");
    let raw = fs::read_to_string(&path).expect("failed to read z1_golden_parity_v1.json");
    serde_json::from_str(&raw).expect("failed to parse z1_golden_parity_v1.json")
}

fn dec(s: &str) -> Decimal {
    Decimal::from_str(s).expect("valid decimal literal")
}

#[test]
fn golden_parity_sizing_spacing_guard_and_bounds() {
    let fx = load_fixture();
    fx.symbol_filters.validate().expect("valid filters");

    for c in &fx.sizing_cases {
        let got = compute_safe_order_qty(
            dec(&c.price),
            &fx.symbol_filters,
            dec(&c.base_qty),
            dec(&c.min_notional_usdc),
            c.auto_min_notional,
        )
        .expect("compute_safe_order_qty");
        assert_eq!(
            got,
            dec(&c.expected_qty),
            "sizing mismatch at price {}",
            c.price
        );
    }

    for c in &fx.spacing_guard_cases {
        let got = within_spacing(dec(&c.a), dec(&c.b), dec(&c.spacing_pct), dec(&c.tick));
        assert_eq!(
            got, c.expected_within,
            "within_spacing mismatch for a={}, b={}, pct={}",
            c.a, c.b, c.spacing_pct
        );
    }

    for c in &fx.percent_price_bounds_cases {
        let (low, high) = fx
            .symbol_filters
            .percent_price_bounds(dec(&c.mark_price))
            .expect("bounds");
        assert_eq!(
            low,
            dec(&c.expected_low),
            "low bound mismatch at {}",
            c.mark_price
        );
        assert_eq!(
            high,
            dec(&c.expected_high),
            "high bound mismatch at {}",
            c.mark_price
        );
    }
}

#[test]
fn golden_parity_1000_bars_hooke_5m_atr_and_parkinson() {
    let fx = load_fixture();
    assert_eq!(fx.bar_series.len(), 1000);

    let mut hooke = create_signal_provider("tf5m:spring_hooke_45_-0.5_0.6").expect("hooke");
    let mut atr = create_spacing_provider("atr_60_4.5_0.35_1.40").expect("atr");
    let mut park = create_spacing_provider("parkinson_60_3.8_0.16_1.40").expect("parkinson");

    for (idx, row) in fx.bar_series.iter().enumerate() {
        let bar = Bar {
            open_time_ms: row.open_time_ms,
            open: row.open,
            high: row.high,
            low: row.low,
            close: row.close,
            volume: row.volume,
            close_time_ms: row.close_time_ms,
        };
        let sig = hooke.on_closed_bar(&bar);
        assert_eq!(
            sig.as_i8(),
            row.expected_hooke_5m,
            "Hooke 5m signal mismatch at bar idx={idx} ts={}",
            row.open_time_ms
        );

        atr.on_closed_bar(&bar);
        let got_atr = atr.current_spacing_pct(0.0);
        assert!(
            (got_atr - row.expected_atr_spacing_pct).abs() < 1e-9,
            "ATR spacing mismatch at idx={idx}: got={got_atr} expected={}",
            row.expected_atr_spacing_pct
        );

        park.on_closed_bar(&bar);
        let got_park = park.current_spacing_pct(0.0);
        assert!(
            (got_park - row.expected_parkinson_spacing_pct).abs() < 1e-9,
            "Parkinson spacing mismatch at idx={idx}: got={got_park} expected={}",
            row.expected_parkinson_spacing_pct
        );
    }
}

#[test]
fn golden_parity_tp_pricing_and_target_buy_resolution() {
    let fx = load_fixture();
    let policy = create_tp_policy("net_dyn").expect("net_dyn policy");

    for (idx, c) in fx.tp_cases.iter().enumerate() {
        let mode = match c.tp_mode.as_str() {
            "net_dyn" => TpMode::NetDyn,
            "fixed" => TpMode::Fixed,
            other => panic!("unexpected tp_mode {other}"),
        };
        let eff_tp = match mode {
            TpMode::NetDyn => policy.target_net_pct(c.spacing_pct, c.inventory_ratio, 0.0),
            TpMode::Fixed => 1.5,
        };
        assert!(
            (eff_tp - c.expected_eff_tp_pct).abs() < 1e-9,
            "eff_tp mismatch at case {idx}"
        );
        let got_tp = compute_tp_price(
            &fx.symbol_filters,
            mode,
            &policy,
            dec(&c.avg_entry),
            dec(&c.qty),
            dec(&c.filled_buy_qty),
            dec(&c.raw_buy_fee),
            eff_tp,
            dec(&c.tp_net_pct),
            dec(&c.tp_fee_buffer_pct),
            dec(&c.bid),
        )
        .expect("compute_tp_price");
        assert_eq!(
            got_tp,
            dec(&c.expected_tp_price),
            "tp price mismatch at case {idx}"
        );
    }

    for (idx, c) in fx.buy_target_cases.iter().enumerate() {
        let held: Vec<Decimal> = c.held_entries.iter().map(|s| dec(s)).collect();
        let got = resolve_target_buy_price(
            &fx.symbol_filters,
            dec(&c.bid),
            dec(&c.ask),
            dec(&c.spacing_pct),
            &held,
        )
        .expect("resolve_target_buy_price");
        assert_eq!(
            got,
            dec(&c.expected_target_buy_price),
            "target buy price mismatch at case {idx}"
        );
    }
}

#[test]
fn o1_options_put_call_parity_synthetic_and_convexity() {
    let s0 = dec("2000");
    let k = dec("2000");
    let d = dec("1");
    let tol = dec("0.01");

    assert!(check_call_bounds(dec("120"), s0, k, d, tol));
    assert!(!check_call_bounds(dec("2500"), s0, k, d, tol));
    assert!(check_put_bounds(dec("120"), s0, k, d, tol));
    assert!(!check_put_bounds(dec("-1"), s0, k, d, tol));

    // Call rich by $15 vs Put -> Synthetic Long Call (Long Futures + Long Put) beats Direct Call
    assert_eq!(
        recommend_synthetic_long_call(dec("135"), dec("120"), s0, k, d, dec("5")),
        SyntheticChoice::SyntheticLongCallViaFuturesAndPut
    );
    // Put rich by $15 vs Call -> Synthetic Long Put (Short Futures + Long Call) beats Direct Put
    assert_eq!(
        recommend_synthetic_long_put(dec("120"), dec("135"), s0, k, d, dec("5")),
        SyntheticChoice::SyntheticLongPutViaShortFuturesAndCall
    );

    assert_eq!(
        put_call_parity_deviation(dec("120"), dec("120"), s0, k, d),
        dec("0")
    );
    assert!(
        check_strike_monotonicity(dec("1800"), dec("260"), dec("2000"), dec("120"), tol).unwrap()
    );
    assert!(check_butterfly_convexity(
        dec("1800"),
        dec("260"),
        dec("2000"),
        dec("120"),
        dec("2200"),
        dec("40"),
        tol
    )
    .unwrap());
    // Violated convexity (negative butterfly cost -> static arbitrage / bad surface quote)
    assert!(!check_butterfly_convexity(
        dec("1800"),
        dec("200"),
        dec("2000"),
        dec("150"),
        dec("2200"),
        dec("50"),
        tol
    )
    .unwrap());
}

proptest! {
    #[test]
    fn prop_put_call_parity_expiry_identity_holds_everywhere(
        spot_t in 1i64..100_000,
        strike in 1i64..100_000,
    ) {
        let s = Decimal::from(spot_t);
        let k = Decimal::from(strike);
        // C_T(K) - P_T(K) == S_T - K identically for all S_T, K
        prop_assert_eq!(call_payoff(s, k) - put_payoff(s, k), forward_payoff(s, k));
    }
}
