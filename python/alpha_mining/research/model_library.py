"""Model Library (`library.html`) — searchable archive of ALL mined Alpha & Beta models
with full backtest report metrics, stability measurements (Vol / Ulcer / R²),
human-readable + raw strategy conditions, mini equity curve preview, and direct report links.

100% self-contained / zero-CDN.
"""

from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .portal_hub import beta_sizing_study_href, humanize_alpha_model, humanize_beta_model, humanize_beta_signal
from .stability import stability_from_alpha_series, stability_from_beta_series

_SAFE_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

_SIZING_STUDY_ANCHORS = {
    "beta_280_tf30m_rsi_trend_28_50_50_ewma_logret_30_3_5_1_6_0_1_1_4": "b-280",
    "beta_529_tf5m_ema_13_55_inv_convex_0_3_3_2_4_5_0_3_2_0_net_decay": "b-529",
}

_DIR_LABELS = {
    "long_only": "Buy อย่างเดียว (Long Only)",
    "short_only": "Sell อย่างเดียว (Short Only)",
    "long_short": "Buy & Sell (Long/Short)",
}


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _safe_inline_json(payload: Any) -> str:
    return (
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
        .replace("<", "\\u003c")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def _read_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _downsample(vals: list[float], max_pts: int = 90) -> list[float]:
    n = len(vals)
    if n <= max_pts:
        return [round(float(v), 2) for v in vals]
    step = (n - 1) / (max_pts - 1)
    return [round(float(vals[min(n - 1, round(i * step))]), 2) for i in range(max_pts)]


def _alpha_series_pack(series_doc: dict[str, Any]) -> dict[str, Any]:
    bps = series_doc.get("strategy_bp")
    if not isinstance(bps, list) or not bps:
        return {"spark": [], "bench_spark": [], "dd_spark": [], "oos_ratio": None}
    eq = 1.0
    peak = 1.0
    pts: list[float] = []
    dds: list[float] = []
    for bp in bps:
        eq *= max(1e-6, 1.0 + float(bp) / 1e4)
        if eq > peak:
            peak = eq
        pts.append((eq - 1.0) * 100.0)
        dds.append(((eq / peak) - 1.0) * 100.0 if peak > 0 else 0.0)

    ubps = series_doc.get("underlying_bp")
    bpts: list[float] = []
    if isinstance(ubps, list) and ubps:
        beq = 1.0
        for bp in ubps:
            beq *= max(1e-6, 1.0 + float(bp) / 1e4)
            bpts.append((beq - 1.0) * 100.0)

    oos_idx = series_doc.get("oos_start_index")
    oos_ratio = None
    if isinstance(oos_idx, (int, float)) and len(bps) > 1 and 0 < int(oos_idx) < len(bps):
        oos_ratio = round(int(oos_idx) / (len(bps) - 1), 4)

    return {
        "spark": _downsample(pts, 72),
        "bench_spark": _downsample(bpts, 72) if bpts else [],
        "dd_spark": _downsample(dds, 72),
        "oos_ratio": oos_ratio,
    }


def _beta_series_pack(series_doc: dict[str, Any]) -> dict[str, Any]:
    eq = series_doc.get("equity")
    eth = series_doc.get("eth_return")
    cf = series_doc.get("cf")
    dd = series_doc.get("dd")
    inv = series_doc.get("inventory")
    return {
        "spark": _downsample([float(v) for v in eq], 72) if isinstance(eq, list) and eq else [],
        "bench_spark": _downsample([float(v) for v in eth], 72) if isinstance(eth, list) and eth else [],
        "cf_spark": _downsample([float(v) for v in cf], 72) if isinstance(cf, list) and cf else [],
        "dd_spark": _downsample([float(v) for v in dd], 72) if isinstance(dd, list) and dd else [],
        "inv_spark": _downsample([float(v) for v in inv], 72) if isinstance(inv, list) and inv else [],
    }


_ALPHA_SIGNAL_EXPLAINERS: dict[str, str] = {
    "momentum_roc": "คำนวณอัตราการเปลี่ยนแปลงราคา (Close[t] / Close[t-N] - 1) เข้าตามทิศโมเมนตัมเมื่อค่า ROC ข้ามศูนย์",
    "ma_cross": "คำนวณเส้นค่าเฉลี่ยเร็วตัดช้า (EMA/SMA Fast vs Slow) เข้า Long เมื่อเส้นเร็วตัดขึ้น และ Short เมื่อตัดลง",
    "heiken_ma_cross": "แปลงแท่งเทียนเป็น Heikin-Ashi เพื่อลด Noise แล้วใช้เส้นค่าเฉลี่ยเร็วตัดช้าหาจุดกลับตัว",
    "donchian_breakout": "คำนวณกรอบสูงสุด/ต่ำสุดย้อนหลัง N แท่ง (Donchian Channel) เข้าเมื่อราคาเบรกกรอบและออกเมื่อหลุดกรอบสั้น",
    "session_time": "เข้า-ออกตามช่วงเวลา UTC (Session Effect) เช่น ช่วงตลาดเอเชีย/ลอนดอน/นิวยอร์ก",
    "impulse_efficiency": "วัดแรงกระแทก (Z-score ของผลตอบแทน) คูณกับ Efficiency Ratio (ระยะสุทธิ / ระยะทางรวม) เพื่อแยกเทรนด์จริงจากแกว่งหลอก",
    "ibs_reversion": "คำนวณ Internal Bar Strength = (Close - Low) / (High - Low) เข้าซื้อเมื่อปิดใกล้ Low และขายเมื่อดีดใกล้ High",
    "rsi_reversion": "คำนวณ Wilder RSI(N) เข้าสวนเมื่อ Oversold/Overbought และปิดเมื่อกลับมาโซนสมดุล",
    "rsi_regime": "ใช้ RSI แบ่งสภาวะตลาด (Bull/Bear Regime) เข้าเทรดตามทิศเมื่อ RSI ทะลุกรอบบน/ล่าง",
    "bollinger_reversion": "คำนวณ Z-score ของราคาเทียบค่าเฉลี่ย SMA ± k×SD เข้าสวนเมื่อราคาเบี่ยงเบนเกิน k เท่าของส่วนเบี่ยงเบนมาตรฐาน",
    "vol_expansion_breakout": "วัดการขยายตัวของช่วงราคาเทียบ ATR(N) เข้าตามทิศเมื่อแท่งราคาทะลุเกิน k×ATR",
    "asia_range_breakout": "คำนวณ High-Low ช่วงเซสชันเอเชีย แล้วเข้าเทรดเมื่อราคาเบรกกรอบเอเชียในเซสชันถัดไป",
    "calendar_turn": "จับจังหวะผลตอบแทนตามปฏิทิน (Turn-of-Month / วันในเดือน)",
    "hurst_variance_regime": "คำนวณ Variance Ratio VR(q) = Var(r_q) / (q·Var(r_1)) แยกตลาดเทรนด์ (VR>1) กับตลาดเด้งกลับ (VR<1) อัตโนมัติ",
    "vwap_volume_dislocation": "คำนวณ Rolling VWAP ถ่วงน้ำหนักด้วย Volume และ Z-score ของราคาเทียบ VWAP + ปริมาณซื้อขายผิดปกติ",
    "liquidity_sweep_reversal": "ตรวจจับแท่งกวาด Liquidity (ไส้เทียนยาวทะลุ Low/High เก่าแล้วดึงกลับปิดในกรอบ)",
    "kalman_efficiency_trend": "ใช้ Efficiency Ratio ปรับค่าคงที่การลู่ (Adaptive Kalman Gain) เพื่อลดความหน่วงเวลาเป็นเทรนด์และนิ่งเวลาไซด์เวย์",
    "asymmetric_semivariance": "แยกความผันผวนขาขึ้น (Upside Semivariance) กับขาลง (Downside Semivariance) วัดความเบ้ของแรงซื้อ-ขาย",
    "compositional_signal": "รวมสัญญาณ 2 ชั้น: ใช้ตัวกรองสภาวะตลาด (Regime Gate) คุมทิศ แล้วรอจังหวะเข้าจากตัวกระตุ้น (Entry Trigger)",
    "kinematic_jerk_momentum": "ฟิสิกส์จลนศาสตร์: วัดความเร็ว v = ΔClose/ATR และความเร่ง a = Δv เข้าตามแรงส่งและออกเมื่อแรงเร่งหมด",
    "damped_oscillator_reversion": "ฟิสิกส์กฎของฮุค: จำลองแรงดึงกลับสปริงแบบหน่วง F = -k·x - c·v รอบสมดุล EMA เพื่อจับจังหวะดีดกลับ",
    "thermo_entropy_regime": "ฟิสิกส์อุณหพลศาสตร์: วัด Shannon Entropy ของการกระจาย Return เพื่อเข้าเทรดเฉพาะช่วงตลาดมีระเบียบ (Entropy ต่ำ)",
    "fluid_reynolds_breakout": "ฟิสิกส์พลศาสตร์ของไหล: วัดเลขเรย์โนลด์ (แรงเฉื่อย EMA / ความหนืดของราคา) จับจังหวะทะลุจากไซด์เวย์สู่การไหล Laminar",
    "symbolic_gp": "วิวัฒนาการสมการสัญญาณอัตโนมัติ (Symbolic GP Expression Tree, depth≤3, nodes≤9): ผสมตัวแปรดิบไร้มิติ (Return/ATR, Vol Ratio, Volume Surge, Wick Imbalance, Body Efficiency, Settled Funding Z) เพื่อค้นหาจุดเข้า-ออกสัญญาณทิศทางแบบ Causal",
}


def _explain_beta_signal(sig_name: str) -> str:
    k = sig_name.strip().lower()
    if k.startswith("tf") and ":" in k:
        tf_part, inner = sig_name.strip().split(":", 1)
        tf_lbl = tf_part[2:].upper()
        return f"[สัญญาณปิดแท่ง {tf_lbl} · จับคู่กริด/DD บน 1m] {_explain_beta_signal(inner)}"
    if k in {"pure_grid", "always_on", "grid_only"}:
        return "Pure Grid (ไม่มีตัวกรอง): วาง Bid/Ask พร้อมกันสองฝั่งตลอดเวลา เพื่อปั่น Cashflow ทุกรอบที่ราคาแกว่ง"
    if k.startswith("spring_hooke_"):
        return f"ฟิสิกส์กฎของฮุค ({sig_name}): วัดระยะยืดของราคาเทียบสมดุล EMA/ATR เปิดรับซื้อเมื่อสปริงถูกกด และพักซื้อด้านบนเมื่อตึงเกิน"
    if k.startswith("reynolds_lam_"):
        return f"ฟิสิกส์เลขเรย์โนลด์ ({sig_name}): วัดอัตราส่วนการไหลตรงเทียบระยะทางรวม ปั่นกริดช่วงตลาดแกว่ง และเบรกเมื่อไหลลงเป็นเส้นตรง (Laminar Crash)"
    if k.startswith("kinematic_brake_"):
        return f"ฟิสิกส์เบรกจลนศาสตร์ ({sig_name}): วัดความเร็วและความเร่งขาลง พักรับมีดตอนเร่งลงแรง และเปิดรับเมื่อความเร่งเริ่มเบรก"
    if k.startswith("thermo_grid_"):
        return f"ฟิสิกส์อุณหพลศาสตร์ ({sig_name}): วัด Shannon Entropy ของ Return แยกช่วงตลาดมีระเบียบ vs พายุความผันผวน"
    if k.startswith("asym_skew_"):
        return f"Asymmetric Semivariance ({sig_name}): แยกความผันผวนฝั่งขึ้น (RV+) เทียบฝั่งลง (RV-) คุมรับซื้อเมื่อแรงขายนำขาด"
    if k.startswith("squeeze_pulse_"):
        return f"Bollinger/Keltner Squeeze ({sig_name}): จับจังหวะบีบอัดความผันผวนเพื่อปั่นกริดและพักรับเมื่อหลุดขอบ Keltner ล่าง"
    if k.startswith("hawkes_flow_"):
        return f"Hawkes Shock Exhaustion ({sig_name}): จำลองแรงกระแทกสะสมฝั่งขาย หยุดรับช่วง Panic และเปิดรับทันทีเมื่อแรงขายหมด"
    if k.startswith("kalman_er_"):
        return f"Adaptive Kalman ER ({sig_name}): ใช้ Efficiency Ratio แยกช่วงไซด์เวย์กับเทรนด์ขาลงแรง"
    if k.startswith("vwap_z_"):
        return f"VWAP Z-Score ({sig_name}): วัดระยะเบี่ยงเบนของราคาจาก Rolling VWAP เปิดรับซื้อเมื่อราคาต่ำกว่า/ใกล้ VWAP"
    if k.startswith("sweep_rev_"):
        return f"Liquidity Sweep ({sig_name}): รอสัญญาณแท่งเทียนกวาดไส้ล่างแล้วดึงกลับเพื่อเปิดรอบซื้อ"
    if k.startswith("rsi_trend") or k.startswith("rsi_reversion"):
        return f"RSI Filter ({sig_name}): ใช้ Wilder RSI กรองโซนซื้อ-หยุดซื้อ"
    if k.startswith("ema_"):
        return f"EMA Cross ({sig_name}): ใช้เส้นค่าเฉลี่ยเร็วตัดช้าคุมจังหวะเปิด-พักฝั่งซื้อ"
    if k.startswith("supertrend"):
        return f"Supertrend ({sig_name}): ใช้แถบ ATR Trend กรองทิศทางก่อนวางกริด"
    if k in {"ha_1m", "ha", "baseline"}:
        return "Heikin-Ashi: แปลงแท่งเทียนเป็น Heikin-Ashi เพื่อกรองแนวโน้มระยะสั้น"
    if k.startswith("gp_"):
        gp_parts = k.split("_", 3)
        if len(gp_parts) == 4 and gp_parts[3]:
            from ..ml.symbolic_gp import SymbolicGpError, format_gp_formula

            try:
                f_txt = format_gp_formula(gp_parts[3], compact=False)
                return f"วิวัฒนาการสมการ Symbolic GP: S = {f_txt} (เปิดรับซื้อเมื่อ S ≥ {gp_parts[1]}, พักรับมีด/ตั้งขาย TP เมื่อ S ≤ -{gp_parts[2]})"
            except SymbolicGpError:
                pass
    return f"Signal ({sig_name}): คำนวณจากแท่งเทียนปิดล่าสุดแบบ Causal (ไม่มองอนาคต)"


def _describe_alpha_details(spec: dict[str, Any], metrics: dict[str, Any]) -> dict[str, str]:
    sym = str(spec.get("symbol") or metrics.get("symbol") or "")
    tf = str(spec.get("timeframe") or metrics.get("timeframe") or "").upper()
    fam = str(spec.get("family") or metrics.get("family") or "")
    direction = _DIR_LABELS.get(str(spec.get("direction") or metrics.get("direction") or ""), str(spec.get("direction") or ""))
    params = spec.get("params") if isinstance(spec.get("params"), dict) else {}
    param_str = ", ".join(f"{k}={v}" for k, v in params.items()) if params else "ค่ามาตรฐาน"
    if fam == "symbolic_gp" and params.get("dna"):
        from ..ml.symbolic_gp import SymbolicGpError, format_gp_formula

        try:
            f_txt = format_gp_formula(str(params["dna"]), compact=False)
            param_str = f"S = {f_txt}, entry_th={params.get('entry_th', 0.35)}, exit_th={params.get('exit_th', 0.10)}, max_hold={params.get('max_hold', 0)}"
        except SymbolicGpError:
            pass
    sl = spec.get("sl_pct")
    tp = spec.get("tp_pct")
    ts = spec.get("time_stop_bars")
    risk_parts = []
    if sl:
        risk_parts.append(f"SL -{sl}%")
    if tp:
        risk_parts.append(f"TP +{tp}%")
    if ts:
        risk_parts.append(f"Time-Stop {ts} แท่ง")
    exit_txt = " · ".join(risk_parts) if risk_parts else "ออกตามสัญญาณกลับทิศ / หมดเงื่อนไข (Signal Exit)"
    cost = "2 bps/ขา (PAXG proxy)" if sym == "XAUUSD" else ("5 bps/ขา (QQQUSDT proxy)" if sym == "NASDAQ" else "5 bps/ขา")
    return {
        "entry_rule": f"ปิดแท่ง {tf} แล้วเข้าที่ Open แท่งถัดไป ({direction}) · {sym}",
        "exit_rule": f"{exit_txt} · ค่าธรรมเนียม {cost}",
        "size_rule": "1x เต็มพอร์ต (100% Allocation ต่อไม้, ไม่ใช้ Leverage)",
        "signal_formula": f"{_ALPHA_SIGNAL_EXPLAINERS.get(fam, fam)} | พารามิเตอร์: {param_str}",
    }


def _describe_beta_details(spec: dict[str, Any], metrics: dict[str, Any]) -> dict[str, str]:
    raw_spec = str(spec.get("signal_spec") or metrics.get("signal_spec") or metrics.get("signal_name") or "")
    parts = [p.strip() for p in raw_spec.split("@")] if raw_spec else []
    sig_name = str(metrics.get("signal_name") or (parts[0] if len(parts) >= 1 else raw_spec))
    sp_spec = str(metrics.get("spacing_spec") or (parts[1] if len(parts) >= 2 else "fixed_0.20"))
    tp_spec = str(metrics.get("tp_mode_label") or (parts[2] if len(parts) >= 3 else "legacy_ppc"))
    sz_spec = str(metrics.get("size_spec") or (parts[3] if len(parts) >= 4 else "size_fixed_0.01"))
    sz_mode = str(metrics.get("size_mode") or "")

    sp_min = metrics.get("effective_spacing_min_pct")
    sp_avg = metrics.get("effective_spacing_avg_pct")
    sp_max = metrics.get("effective_spacing_max_pct")
    if sp_spec.startswith("fixed_"):
        entry_txt = f"วางกริดคงที่ทุกๆ {sp_spec.replace('fixed_', '')}% ({sp_spec})"
    elif sp_avg is not None:
        entry_txt = f"กริดยืดหยุ่น (Dynamic) เฉลี่ย {float(sp_avg):.2f}% (ช่วง {float(sp_min or sp_avg):.2f}%–{float(sp_max or sp_avg):.2f}%) · {sp_spec}"
    else:
        entry_txt = f"ระยะกริด {sp_spec}"

    if tp_spec.startswith("net_fixed_"):
        exit_txt = f"TP สุทธิ +{tp_spec.replace('net_fixed_', '')}% ต่อไม้ (หลังหักค่าธรรมเนียมแล้ว)"
    elif tp_spec == "net_dyn":
        exit_txt = "TP ยืดหยุ่นตามระยะกริด (Dynamic NET TP หลังหักค่าธรรมเนียม)"
    else:
        exit_txt = f"TP {tp_spec}"

    q_min = metrics.get("effective_size_min_qty")
    q_avg = metrics.get("effective_size_avg_qty")
    q_max = metrics.get("effective_size_max_qty")
    cfg = spec.get("config_snapshot") if isinstance(spec.get("config_snapshot"), dict) else {}
    max_pos = cfg.get("max_position_quantity") or "2.0"
    if q_min is not None and q_max is not None:
        if abs(float(q_min) - float(q_max)) < 1e-6:
            size_txt = f"คงที่ {float(q_avg or q_min):.4g} ETH/ไม้ ({sz_spec}) · เพดานพอร์ต ≤ {max_pos} ETH"
        else:
            size_txt = f"{sz_mode or 'Dynamic'} ({sz_spec}): {float(q_min):.4g}–{float(q_max):.4g} ETH/ไม้ (เฉลี่ย {float(q_avg or q_min):.4g} ETH) · เพดาน ≤ {max_pos} ETH"
    else:
        size_txt = f"{sz_spec} · เพดานพอร์ต ≤ {max_pos} ETH"

    return {
        "entry_rule": entry_txt,
        "exit_rule": exit_txt,
        "size_rule": size_txt,
        "signal_formula": _explain_beta_signal(sig_name),
    }


def _describe_alpha_conditions(spec: dict[str, Any], metrics: dict[str, Any]) -> list[str]:
    sym = str(spec.get("symbol") or metrics.get("symbol") or "")
    tf = str(spec.get("timeframe") or metrics.get("timeframe") or "").upper()
    fam = str(spec.get("family") or metrics.get("family") or "")
    direction = _DIR_LABELS.get(str(spec.get("direction") or metrics.get("direction") or ""), str(spec.get("direction") or ""))
    params = spec.get("params") if isinstance(spec.get("params"), dict) else {}
    param_str = ", ".join(f"{k}={v}" for k, v in params.items()) if params else "ค่ามาตรฐาน"
    if fam == "symbolic_gp" and params.get("dna"):
        from ..ml.symbolic_gp import SymbolicGpError, format_gp_formula

        try:
            f_txt = format_gp_formula(str(params["dna"]), compact=False)
            param_str = f"S = {f_txt}, entry_th={params.get('entry_th', 0.35)}, exit_th={params.get('exit_th', 0.10)}, max_hold={params.get('max_hold', 0)}"
        except SymbolicGpError:
            pass
    sl = spec.get("sl_pct")
    tp = spec.get("tp_pct")
    ts = spec.get("time_stop_bars")
    risk_parts = []
    if sl:
        risk_parts.append(f"SL {sl}%")
    if tp:
        risk_parts.append(f"TP {tp}%")
    if ts:
        risk_parts.append(f"Time-Stop {ts} แท่ง")
    risk_txt = " · ".join(risk_parts) if risk_parts else "ออกตามสัญญาณกลับทิศ (Signal Exit)"
    cost = "2 bps/ขา (PAXG proxy)" if sym == "XAUUSD" else ("5 bps/ขา (QQQUSDT Binance USD-M Perp proxy)" if sym == "NASDAQ" else "5 bps/ขา (Binance USD-M Perp)")
    oos_pct = int(round(float(metrics.get("oos_fraction", 0.3)) * 100))
    return [
        f"สินทรัพย์ / Timeframe: {sym} · {tf} · {direction}",
        f"ตระกูลสัญญาณ: {fam} ({param_str})",
        f"การบริหารความเสี่ยง: {risk_txt}",
        f"สมมติฐานการทำงาน: Causal ปิดแท่งตัดสินใจ → เข้าที่ราคาเปิดแท่งถัดไป · ค่าธรรมเนียม {cost} · แบ่ง OOS {oos_pct}% ล่าสุด",
    ]


def _describe_beta_conditions(spec: dict[str, Any], metrics: dict[str, Any]) -> list[str]:
    sig = str(spec.get("signal_spec") or metrics.get("signal_name") or "")
    cfg = spec.get("config_snapshot") if isinstance(spec.get("config_snapshot"), dict) else {}
    high = cfg.get("high") or metrics.get("zone_high") or 5000
    low = cfg.get("low") or metrics.get("zone_low") or 500
    details = _describe_beta_details(spec, metrics)
    max_not = cfg.get("max_notional_usdt") or "10000"
    init_cap = cfg.get("initial_capital") or metrics.get("initial_capital") or 10000
    fill = cfg.get("fill_mode") or "strict_cross"
    rec = cfg.get("recovery_mode") or "partial_only"
    tf_sig = sig.split("@")[0].split(":", 1)[0][2:].upper() if sig.lower().startswith("tf") and ":" in sig else ""
    tf_badge = f"Execution 1m · Signal {tf_sig}" if tf_sig else "1m"
    return [
        f"ระบบกริด: LGB154 ETHUSDT ({tf_badge}) · โซนราคา {high} → {low} · {details['entry_rule']}",
        f"ระยะออก & ขนาดไม้: {details['exit_rule']} · {details['size_rule']}",
        f"วิธีคำนวณสัญญาณ ({sig}): {details['signal_formula']}",
        f"ทุนเริ่มต้น ${init_cap} · Max Notional ${max_not} · fill_mode={fill} · recovery_mode={rec} · รวม Funding 8h และค่าธรรมเนียมแล้ว",
    ]


def collect_model_library_payload(
    *,
    alpha_dir: Path,
    beta_dir: Path,
    alpha_prefix: str = "alpha",
    beta_prefix: str = "beta",
) -> dict[str, Any]:
    """Scan all isolated Alpha & Beta model folders and assemble the complete Library catalog."""
    a_pref = alpha_prefix.strip("/")
    b_pref = beta_prefix.strip("/")
    alpha_idx = _read_json(alpha_dir / "daily" / "index.json")
    beta_idx = _read_json(beta_dir / "daily" / "index.json")
    alpha_latest = str(alpha_idx.get("latest_date", "")).strip()
    beta_latest = str(beta_idx.get("latest_date", "")).strip()

    items: list[dict[str, Any]] = []

    # 1. Alpha models
    alpha_models_dir = alpha_dir / "models"
    if alpha_models_dir.is_dir():
        for mdir in sorted(alpha_models_dir.iterdir()):
            if not mdir.is_dir():
                continue
            metrics = _read_json(mdir / "latest_metrics.json")
            if not metrics:
                continue
            spec = _read_json(mdir / "spec.json")
            series = _read_json(mdir / "latest_series.json")
            stab = stability_from_alpha_series(series)
            bdate = str(metrics.get("batch_date", "")).strip()
            safe_bdate = bdate if _SAFE_DATE_RE.fullmatch(bdate) else alpha_latest
            sym = str(metrics.get("symbol") or spec.get("symbol") or "XAUUSD").upper()
            mid = str(metrics.get("model_id") or mdir.name)
            row_for_title = dict(metrics)
            if "params" not in row_for_title and isinstance(spec.get("params"), dict):
                row_for_title["params"] = spec["params"]
            items.append(
                {
                    "track": "alpha",
                    "category": f"ALPHA_{sym}",
                    "model_id": mid,
                    "title": humanize_alpha_model(row_for_title),
                    "symbol": sym,
                    "timeframe": str(metrics.get("timeframe") or spec.get("timeframe") or "").upper(),
                    "direction": str(metrics.get("direction") or spec.get("direction") or ""),
                    "family": str(metrics.get("family") or spec.get("family") or ""),
                    "batch_date": safe_bdate,
                    "trial_number": int(metrics.get("trial_number") or 0),
                    "hypothesis": str(spec.get("hypothesis") or metrics.get("hypothesis") or ""),
                    **_describe_alpha_details(spec, metrics),
                    "conditions": _describe_alpha_conditions(spec, metrics),
                    "spec": spec,
                    "reuse_cmd": f"python3 scripts/alpha_mining.py show {mid}",
                    "dashboard_href": f"{a_pref}/daily/{safe_bdate}/dashboard.html#sym={sym}" if safe_bdate else f"{a_pref}/index.html",
                    "top9_href": f"{a_pref}/daily/{alpha_latest or safe_bdate}/dashboard.html#sym={sym}&tab=ranking" if (alpha_latest or safe_bdate) else f"{a_pref}/index.html",
                    "report_href": f"{a_pref}/daily/{safe_bdate}/daily_summary.md" if safe_bdate else "",
                    **_alpha_series_pack(series),
                    # Normalized comparison metrics
                    "primary_return_pct": round(float(metrics.get("oos_return_pct", 0.0)), 2),
                    "total_return_pct": round(float(metrics.get("total_return_pct", 0.0)), 2),
                    "cagr_pct": round(float(metrics.get("cagr_pct", 0.0)), 2),
                    "oos_sharpe_ann": round(float(metrics.get("oos_sharpe_ann", 0.0)), 2),
                    "is_sharpe_ann": round(float(metrics.get("is_sharpe_ann", 0.0)), 2),
                    "is_return_pct": round(float(metrics.get("is_return_pct", 0.0)), 2),
                    "is_max_drawdown_pct": round(float(metrics.get("is_max_drawdown_pct", 0.0)), 2),
                    "oos_max_drawdown_pct": round(float(metrics.get("oos_max_drawdown_pct", 0.0)), 2),
                    "oos_days": int(metrics.get("oos_days", 0) or 0),
                    "sharpe_daily_ann": round(float(metrics.get("sharpe_daily_ann", 0.0)), 2),
                    "sortino_daily_ann": round(float(metrics.get("sortino_daily_ann", 0.0)), 2),
                    "calmar_ratio": round(float(metrics.get("calmar_ratio", 0.0)), 2),
                    "psr_vs_zero": round(float(metrics.get("psr_vs_zero", 0.0)), 3),
                    "buy_hold_return_pct": round(float(metrics.get("buy_hold_return_pct", 0.0)), 2),
                    "excess_vs_buy_hold_pct": round(float(metrics.get("excess_vs_buy_hold_pct", 0.0)), 2),
                    "avg_trade_pct": round(float(metrics.get("avg_trade_pct", 0.0)), 3),
                    "avg_hold_bars": round(float(metrics.get("avg_hold_bars", 0.0)), 2),
                    "long_trades": int(metrics.get("long_trades", 0) or 0),
                    "short_trades": int(metrics.get("short_trades", 0) or 0),
                    "window_start": str(metrics.get("window_start_utc") or "")[:10],
                    "window_end": str(metrics.get("window_end_utc") or "")[:10],
                    "days_covered": round(float(metrics.get("days_covered", 0.0) or 0.0), 1),
                    "max_drawdown_pct": round(float(metrics.get("max_drawdown_pct", 0.0)), 2),
                    "ann_vol_pct": stab["ann_vol_pct"],
                    "ulcer_index_pct": stab["ulcer_index_pct"],
                    "equity_r2": stab["equity_r2"],
                    "trades": int(metrics.get("trades", 0)),
                    "win_rate_pct": round(float(metrics.get("win_rate_pct", 0.0)), 1),
                    "profit_factor": round(float(metrics.get("profit_factor", 0.0)), 2),
                    "exposure_pct": round(float(metrics.get("exposure_pct", 0.0)), 1),
                    "beta": round(float(metrics.get("beta_to_underlying", 0.0)), 2),
                    "corr": round(float(metrics.get("corr_to_underlying", 0.0)), 2),
                    "would_liquidate": False,
                    "cashflow_net_usd": 0.0,
                    "avg_weekly_cf_usd": 0.0,
                    "cashflow_to_dd_ratio": 0.0,
                }
            )

    # 2. Beta models
    beta_models_dir = beta_dir / "models"
    study_href = beta_sizing_study_href(beta_dir)
    if beta_models_dir.is_dir():
        for mdir in sorted(beta_models_dir.iterdir()):
            if not mdir.is_dir():
                continue
            metrics = _read_json(mdir / "latest_metrics.json")
            if not metrics:
                continue
            spec = _read_json(mdir / "spec.json")
            series = _read_json(mdir / "latest_series.json")
            stab = stability_from_beta_series(series)
            bdate = str(metrics.get("batch_date", "")).strip()
            safe_bdate = bdate if _SAFE_DATE_RE.fullmatch(bdate) else beta_latest
            mid = str(metrics.get("model_id") or mdir.name)
            sig = str(metrics.get("signal_name") or spec.get("signal_spec") or "")
            beta_row = {**spec, **metrics, "model_id": mid, "signal_name": sig}
            study_link = {}
            if study_href and mid in _SIZING_STUDY_ANCHORS:
                study_link["sizing_study_href"] = f"{study_href}#{_SIZING_STUDY_ANCHORS[mid]}"
            items.append(
                {
                    "track": "beta",
                    **study_link,
                    "category": "BETA_ETH_GRID",
                    "model_id": mid,
                    "title": humanize_beta_model(beta_row),
                    "symbol": str(metrics.get("symbol") or "ETHUSDT").upper(),
                    "timeframe": (sig.split(":", 1)[0][2:].upper() if sig.lower().startswith("tf") and ":" in sig else "1M"),
                    "direction": "Grid Cashflow",
                    "family": humanize_beta_signal(sig, mid),
                    "batch_date": safe_bdate,
                    "trial_number": int(metrics.get("trial_number") or 0),
                    "hypothesis": str(spec.get("hypothesis") or metrics.get("hypothesis") or ""),
                    **_describe_beta_details(spec, metrics),
                    "conditions": _describe_beta_conditions(spec, metrics),
                    "spec": spec,
                    "reuse_cmd": f"python3 scripts/beta_mining.py show {mid}",
                    "dashboard_href": f"{b_pref}/daily/{safe_bdate}/dashboard.html" if safe_bdate else f"{b_pref}/index.html",
                    "top9_href": f"{b_pref}/daily/{beta_latest or safe_bdate}/dashboard.html#mode=top9" if (beta_latest or safe_bdate) else f"{b_pref}/index.html",
                    "report_href": f"{b_pref}/daily/{safe_bdate}/daily_summary.md" if safe_bdate else "",
                    **_beta_series_pack(series),
                    "primary_return_pct": round(float(metrics.get("cashflow_pct", 0.0)), 2),
                    "total_return_pct": round(float(metrics.get("mtm_return_pct", 0.0)), 2),
                    "cagr_pct": 0.0,
                    "oos_sharpe_ann": 0.0,
                    "is_sharpe_ann": 0.0,
                    "sharpe_daily_ann": round(float(metrics.get("sharpe_daily_ann", 0.0)), 2),
                    "sortino_daily_ann": round(float(metrics.get("sortino_daily_ann", 0.0)), 2),
                    "calmar_ratio": round(float(metrics.get("calmar_ratio", 0.0)), 2),
                    "cashflow_per_30d_usd": round(float(metrics.get("cashflow_per_30d_usd", 0.0)), 2),
                    "weekly_positive_cf_pct": round(float(metrics.get("weekly_positive_cf_pct", 0.0)), 1),
                    "avg_hold_minutes": round(float(metrics.get("avg_hold_minutes", 0.0)), 1),
                    "turnover_usd": round(float(metrics.get("turnover_usd", 0.0)), 0),
                    "max_open_qty": round(float(metrics.get("max_open_qty", 0.0)), 3),
                    "ending_open_qty": round(float(metrics.get("ending_open_qty", 0.0)), 3),
                    "unrealized_end_usd": round(float(metrics.get("unrealized_end_usd", 0.0)), 2),
                    "worst_unrealized_usd": round(float(metrics.get("worst_unrealized_usd", 0.0)), 2),
                    "window_start": str(metrics.get("window_start_utc") or "")[:10],
                    "window_end": str(metrics.get("window_end_utc") or "")[:10],
                    "days_covered": round(float(metrics.get("days_covered", 0.0) or 0.0), 1),
                    "max_drawdown_pct": round(float(metrics.get("max_drawdown_pct", 0.0)), 2),
                    "ann_vol_pct": stab["ann_vol_pct"],
                    "ulcer_index_pct": stab["ulcer_index_pct"],
                    "equity_r2": stab["equity_r2"],
                    "trades": int(metrics.get("closed_trades_count", 0)),
                    "win_rate_pct": round(float(metrics.get("win_rate_pct", 0.0)), 1),
                    "profit_factor": 0.0,
                    "exposure_pct": round(float(metrics.get("max_utilization_pct", 0.0)), 1),
                    "beta": round(float(metrics.get("beta_to_eth", 0.0)), 2),
                    "corr": round(float(metrics.get("corr_to_eth", 0.0)), 2),
                    "would_liquidate": bool(metrics.get("would_liquidate", False)),
                    "cashflow_net_usd": round(float(metrics.get("cashflow_net_usd", 0.0)), 2),
                    "avg_weekly_cf_usd": round(float(metrics.get("avg_weekly_cf_usd", 0.0)), 2),
                    "cashflow_to_dd_ratio": round(float(metrics.get("cashflow_to_dd_ratio", 0.0)), 2),
                    "crash_dd_pct": round(float((metrics.get("crash_stress") or {}).get("max_drawdown_pct", 0.0)), 2)
                    if isinstance(metrics.get("crash_stress"), dict)
                    else None,
                    "fees_paid": round(float(metrics.get("total_fees_paid", 0.0)), 2),
                    "funding_pnl": round(float(metrics.get("total_funding_pnl", 0.0)), 2),
                }
            )

    return {
        "generated_at_utc": _now_utc_iso(),
        "alpha_prefix": a_pref,
        "beta_prefix": b_pref,
        "alpha_latest": alpha_latest,
        "beta_latest": beta_latest,
        "total_models": len(items),
        "alpha_count": sum(1 for x in items if x["track"] == "alpha"),
        "beta_count": sum(1 for x in items if x["track"] == "beta"),
        "models": items,
    }


def render_model_library_html(payload: dict[str, Any]) -> str:
    """Render WriteTime Research Lab Model Library (`library.html`) with Catalog + Per-Model Detailed Dashboard."""
    safe_json = _safe_inline_json(payload)
    a_pref = html.escape(str(payload.get("alpha_prefix", "alpha")))
    b_pref = html.escape(str(payload.get("beta_prefix", "beta")))
    a_latest = html.escape(str(payload.get("alpha_latest", "")))
    b_latest = html.escape(str(payload.get("beta_latest", "")))
    a_base = f"{a_pref}/daily/{a_latest}/dashboard.html" if a_latest else f"{a_pref}/index.html"
    b_base = f"{b_pref}/daily/{b_latest}/dashboard.html" if b_latest else f"{b_pref}/index.html"

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>WriteTime Research Lab — ห้องสมุดโมเดล &amp; Dashboard รายโมเดล</title>
  <link rel="icon" type="image/png" href="writetime_logo.png">
  <style>
    :root {{
      --bg: #090d14;
      --nav: #0e141f;
      --card: #111824;
      --surf: #162030;
      --surf-hi: #1c293d;
      --bd: #223044;
      --bd-hi: #324663;
      --fg: #eef3fa;
      --fg-2: #c5d2e3;
      --mut: #8b9eb7;
      --gold: #eab308;
      --gold-soft: rgba(234, 179, 8, 0.13);
      --cyan: #06b6d4;
      --cyan-soft: rgba(6, 182, 212, 0.13);
      --blue: #3b82f6;
      --blue-soft: rgba(59, 130, 246, 0.14);
      --purple: #a855f7;
      --purple-soft: rgba(168, 85, 247, 0.14);
      --ok: #22c55e;
      --ok-soft: rgba(34, 197, 94, 0.13);
      --err: #ef4444;
      --err-soft: rgba(239, 68, 68, 0.13);
      --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Thai", sans-serif;
    }}
    body.light {{
      --bg: #f5f7fb;
      --nav: #ffffff;
      --card: #ffffff;
      --surf: #f0f4f9;
      --surf-hi: #e6edf6;
      --bd: #d7e0ec;
      --bd-hi: #b8c7dc;
      --fg: #0f172a;
      --fg-2: #334155;
      --mut: #52637a;
      --gold: #b45309;
      --gold-soft: rgba(180, 83, 9, 0.10);
      --cyan: #0e7490;
      --cyan-soft: rgba(14, 116, 144, 0.10);
      --blue: #1d4ed8;
      --blue-soft: rgba(29, 78, 216, 0.10);
      --purple: #7e22ce;
      --purple-soft: rgba(126, 34, 206, 0.10);
      --ok: #15803d;
      --ok-soft: rgba(21, 128, 61, 0.10);
      --err: #b91c1c;
      --err-soft: rgba(185, 28, 28, 0.10);
    }}
    * {{ box-sizing: border-box; }}
    html {{ color-scheme: dark; }}
    body.light {{ color-scheme: light; }}
    body {{
      margin: 0; background: var(--bg); color: var(--fg);
      font: 13.5px/1.5 var(--sans); -webkit-font-smoothing: antialiased;
    }}
    :focus-visible {{ outline: 2px solid var(--cyan); outline-offset: 2px; border-radius: 6px; }}
    @media (prefers-reduced-motion: reduce) {{
      *, *::before, *::after {{ transition: none !important; animation: none !important; }}
    }}
    .hidden {{ display: none !important; }}

    /* Top Nav */
    .topnav {{
      position: sticky; top: 0; z-index: 20;
      background: var(--nav); border-bottom: 1px solid var(--bd);
      padding: 12px 24px;
    }}
    .topnav-in {{
      max-width: 1440px; margin: 0 auto;
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    }}
    .brand {{ display: inline-flex; align-items: center; gap: 10px; text-decoration: none; color: var(--fg); }}
    .brand-mark {{
      width: 30px; height: 30px; border-radius: 8px;
      background: var(--surf-hi); border: 1px solid var(--bd-hi);
      display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
    }}
    .brand-text {{ display: flex; flex-direction: column; line-height: 1.15; }}
    .brand-name {{ font-size: 15px; font-weight: 800; letter-spacing: -0.01em; }}
    .brand-tag {{ font-size: 10.5px; font-weight: 600; color: var(--mut); letter-spacing: 0.04em; text-transform: uppercase; }}
    .menu {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
    .m-link {{
      padding: 7px 13px; border-radius: 8px; border: 1px solid transparent;
      color: var(--fg-2); text-decoration: none; font-size: 13px; font-weight: 600;
      transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    }}
    .m-link:hover {{ background: var(--surf); border-color: var(--bd); color: var(--fg); }}
    .m-link.active {{ background: var(--fg); color: var(--bg); border-color: var(--fg); font-weight: 700; }}
    .theme-btn {{
      cursor: pointer; padding: 7px 12px; border-radius: 8px;
      border: 1px solid var(--bd); background: var(--surf); color: var(--fg-2); font-weight: 600; font-size: 12px;
    }}
    .theme-btn:hover {{ border-color: var(--bd-hi); color: var(--fg); }}

    .wrap {{
      max-width: 1440px; margin: 22px auto 56px; padding: 0 24px;
      display: flex; flex-direction: column; gap: 18px;
    }}
    h1 {{ margin: 0; font-size: 22px; font-weight: 800; letter-spacing: -0.02em; }}
    h2 {{ margin: 0; font-size: 16px; font-weight: 800; letter-spacing: -0.01em; }}
    .sub {{ margin: 4px 0 0; color: var(--mut); font-size: 13.5px; max-width: 74ch; }}

    .kpis {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
    .kpis-6 {{ display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; }}
    @media (max-width: 1120px) {{ .kpis-6 {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }} }}
    @media (max-width: 820px) {{ .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .kpis-6 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
    @media (max-width: 520px) {{ .kpis, .kpis-6 {{ grid-template-columns: 1fr; }} }}

    .card {{
      background: var(--card); border: 1px solid var(--bd); border-radius: 12px; padding: 14px 16px;
    }}
    .kl {{ color: var(--mut); font-size: 11.5px; font-weight: 600; }}
    .kv {{ font-size: 19px; font-weight: 800; font-family: var(--mono); margin-top: 3px; letter-spacing: -0.01em; }}
    .ks {{ color: var(--mut); font-size: 11.5px; font-family: var(--mono); margin-top: 2px; }}

    /* Filter Toolbar */
    .toolbar {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between; }}
    .grp {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
    .pill {{
      cursor: pointer; padding: 6px 12px; border-radius: 8px;
      border: 1px solid var(--bd); background: var(--surf); color: var(--fg-2);
      font-size: 12px; font-weight: 700; transition: border-color 0.15s ease, background 0.15s ease, color 0.15s ease;
    }}
    .pill:hover {{ border-color: var(--bd-hi); color: var(--fg); }}
    .pill.on {{ background: var(--blue); border-color: var(--blue); color: #ffffff; }}
    .pill.on.gold {{ background: var(--gold); border-color: var(--gold); color: #090d14; }}
    .pill.on.cyan {{ background: var(--cyan); border-color: var(--cyan); color: #061318; }}
    .pill.on.nas {{ background: var(--purple); border-color: var(--purple); color: #ffffff; }}
    input[type="search"], select {{
      padding: 7px 11px; border-radius: 8px; border: 1px solid var(--bd);
      background: var(--surf); color: var(--fg); font-size: 12.5px; font-family: var(--sans);
    }}
    input[type="search"] {{ min-width: 260px; }}
    input[type="range"] {{ width: 104px; accent-color: var(--blue); }}
    .lbl {{ display: inline-flex; align-items: center; gap: 6px; font-size: 12px; color: var(--fg-2); }}

    /* Split Catalog + Quick Dossier */
    .split {{ display: grid; grid-template-columns: minmax(0, 1.65fr) minmax(370px, 450px); gap: 16px; align-items: start; }}
    @media (max-width: 1120px) {{ .split {{ grid-template-columns: 1fr; }} }}
    .tw {{ overflow-x: auto; max-height: 760px; }}
    table.lib-tbl {{ border-collapse: collapse; width: 100%; font-size: 12px; }}
    table.lib-tbl th, table.lib-tbl td {{ padding: 8px 8px; border-bottom: 1px solid var(--bd); text-align: right; white-space: nowrap; }}
    table.lib-tbl th {{
      position: sticky; top: 0; background: var(--surf); color: var(--mut);
      font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.03em; z-index: 2;
    }}
    table.lib-tbl th.l, table.lib-tbl td.l {{ text-align: left; }}
    .lib-name {{ max-width: 225px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
    table.lib-tbl tbody tr {{ cursor: pointer; transition: background 0.12s ease; }}
    table.lib-tbl tbody tr:hover {{ background: var(--surf); }}
    table.lib-tbl tbody tr.sel {{ background: var(--blue-soft); }}

    .badge {{ display: inline-block; padding: 3px 8px; border-radius: 6px; font-size: 11px; font-weight: 700; white-space: nowrap; }}
    .b-xau {{ background: var(--gold-soft); color: var(--gold); }}
    .b-eth {{ background: var(--cyan-soft); color: var(--cyan); }}
    .b-nas {{ background: var(--purple-soft); color: var(--purple); }}
    .b-beta {{ background: var(--blue-soft); color: var(--blue); }}
    .b-pass {{ background: var(--ok-soft); color: var(--ok); }}
    .b-fail {{ background: var(--err-soft); color: var(--err); }}
    .pos {{ color: var(--ok); font-weight: 700; }}
    .neg {{ color: var(--err); font-weight: 700; }}
    .mut {{ color: var(--mut); }}
    .mono {{ font-family: var(--mono); }}

    .open-mini {{
      cursor: pointer; padding: 4px 8px; border-radius: 6px;
      border: 1px solid var(--bd); background: var(--surf); color: var(--fg);
      font-size: 11px; font-weight: 700;
    }}
    .open-mini:hover {{ border-color: var(--cyan); color: var(--cyan); }}

    /* Quick Dossier */
    .dossier {{ position: sticky; top: 72px; display: flex; flex-direction: column; gap: 12px; }}
    .d-head {{ border-bottom: 1px solid var(--bd); padding-bottom: 10px; }}
    .d-title {{ font-size: 16px; font-weight: 800; margin: 6px 0 2px; line-height: 1.3; }}
    .spark-box {{ width: 100%; height: 155px; background: var(--surf); border: 1px solid var(--bd); border-radius: 10px; padding: 6px; }}
    .spark-box canvas {{ width: 100%; height: 100%; display: block; }}
    .mgrid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }}
    .sgrid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }}
    @media (max-width: 680px) {{ .sgrid {{ grid-template-columns: 1fr; }} }}
    .mbox {{ background: var(--surf); border: 1px solid var(--bd); border-radius: 9px; padding: 9px 11px; }}
    .sbox {{ background: var(--surf); border: 1px solid var(--bd); border-radius: 9px; padding: 10px 12px; }}
    .sbox-full {{ grid-column: 1 / -1; }}
    .sv {{ font-size: 12.5px; line-height: 1.48; font-weight: 600; margin-top: 4px; color: var(--fg); }}
    .ml {{ color: var(--mut); font-size: 11px; font-weight: 600; }}
    .mv {{ font-family: var(--mono); font-weight: 800; font-size: 14px; margin-top: 2px; }}
    .cond-list {{ margin: 6px 0 0; padding-left: 18px; display: flex; flex-direction: column; gap: 5px; font-size: 12.5px; color: var(--fg-2); }}
    pre.code {{
      margin: 0; padding: 10px 12px; border-radius: 9px;
      background: var(--surf); border: 1px solid var(--bd);
      font: 11.5px/1.45 var(--mono); overflow-x: auto; max-height: 220px;
      white-space: pre-wrap; word-break: break-word; color: var(--fg-2);
    }}
    .btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
    .btn {{
      cursor: pointer; display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      padding: 8px 13px; border-radius: 8px; text-decoration: none;
      font-size: 12.5px; font-weight: 700; border: 1px solid var(--bd);
      background: var(--surf); color: var(--fg); transition: border-color 0.15s ease, filter 0.15s ease;
    }}
    .btn:hover {{ border-color: var(--bd-hi); filter: brightness(1.06); }}
    .btn.pri {{ background: var(--blue); border-color: var(--blue); color: #ffffff; }}
    .btn.cyan {{ background: var(--cyan); border-color: var(--cyan); color: #061318; }}

    /* Full Per-Model Detailed Dashboard */
    .detail-bar {{
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
      padding-bottom: 14px; border-bottom: 1px solid var(--bd);
    }}
    .detail-title {{ font-size: 22px; font-weight: 800; letter-spacing: -0.02em; margin: 6px 0 2px; }}
    .chart-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
    @media (max-width: 960px) {{ .chart-grid {{ grid-template-columns: 1fr; }} }}
    .chart-card {{
      background: var(--card); border: 1px solid var(--bd); border-radius: 12px; padding: 14px 16px;
      display: flex; flex-direction: column; gap: 8px;
    }}
    .chart-hdr {{ display: flex; justify-content: space-between; align-items: baseline; gap: 8px; flex-wrap: wrap; }}
    .chart-t {{ font-size: 13.5px; font-weight: 800; }}
    .chart-sub {{ font-size: 11.5px; color: var(--mut); font-family: var(--mono); }}
    .chart-box {{ width: 100%; height: 220px; background: var(--surf); border: 1px solid var(--bd); border-radius: 9px; padding: 6px; }}
    .chart-box canvas {{ width: 100%; height: 100%; display: block; }}

    .matrix-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }}
    @media (max-width: 1020px) {{ .matrix-3 {{ grid-template-columns: 1fr; }} }}
    table.kv-tbl {{ width: 100%; border-collapse: collapse; font-size: 12.5px; }}
    table.kv-tbl td {{ padding: 7px 4px; border-bottom: 1px solid var(--bd); }}
    table.kv-tbl tr:last-child td {{ border-bottom: none; }}
    table.kv-tbl td:first-child {{ color: var(--mut); }}
    table.kv-tbl td:last-child {{ text-align: right; font-family: var(--mono); font-weight: 700; }}

    .detail-2 {{ display: grid; grid-template-columns: 1.2fr 1fr; gap: 14px; }}
    @media (max-width: 1020px) {{ .detail-2 {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
  <nav class="topnav">
    <div class="topnav-in">
      <a class="brand" href="index.html">
        <span class="brand-mark" aria-hidden="true" style="padding:0;overflow:hidden;background:#000;border-color:#2d384e;">
          <img src="writetime_logo.png" alt="WRITE TIME" style="width:100%;height:100%;object-fit:cover;display:block;">
        </span>
        <span class="brand-text">
          <span class="brand-name">WriteTime Research Lab</span>
          <span class="brand-tag">Model Library &amp; Deep-Dive Tearsheet</span>
        </span>
      </a>
      <div class="menu">
        <a class="m-link" href="index.html">หน้าหลัก</a>
        <a class="m-link active" href="library.html" id="nav-lib">ห้องสมุดโมเดล</a>
        <a class="m-link" href="{a_base}#sym=XAUUSD">ALPHA · ทองคำ (XAUUSD)</a>
        <a class="m-link" href="{a_base}#sym=ETHUSDT">ALPHA · ETH</a>
        <a class="m-link" href="{a_base}#sym=NASDAQ">ALPHA · NASDAQ</a>
        <a class="m-link" href="{b_base}">BETA · ETH Grid</a>
        <button id="theme-toggle" type="button" class="theme-btn">สลับโหมดสี</button>
      </div>
    </div>
  </nav>

  <!-- VIEW A: MODEL LIBRARY CATALOG -->
  <main class="wrap" id="catalog-view">
    <div>
      <h1>ห้องสมุดโมเดล (Model Library)</h1>
      <p class="sub">รวมโมเดลวิจัยทั้งหมดใน WriteTime Research Lab ทั้ง Alpha และ Beta — กดปุ่ม "Dashboard รายตัว" หรือดับเบิลคลิกแถวใดก็ได้เพื่อเปิด Dashboard แบบละเอียดเฉพาะโมเดลนั้น</p>
    </div>

    <section class="kpis" id="kpis"></section>

    <section class="card">
      <div class="toolbar">
        <div class="grp" id="cat-pills">
          <button type="button" class="pill on" data-cat="ALL">ทั้งหมด</button>
          <button type="button" class="pill gold" data-cat="ALPHA_XAUUSD">ALPHA · XAUUSD</button>
          <button type="button" class="pill cyan" data-cat="ALPHA_ETHUSDT">ALPHA · ETHUSDT</button>
          <button type="button" class="pill nas" data-cat="ALPHA_NASDAQ">ALPHA · NASDAQ</button>
          <button type="button" class="pill" data-cat="BETA_ETH_GRID">BETA · ETH Grid</button>
        </div>
        <div class="grp">
          <input id="q-search" type="search" placeholder="ค้นหาชื่อโมเดล, signal, TF, สมมติฐาน..." />
          <select id="q-sort">
            <option value="stability" selected>เรียงตามความนิ่ง (R² สูง → Vol ต่ำ)</option>
            <option value="primary">เรียงตามกำไรหลัก / Cashflow</option>
            <option value="dd">เรียงตาม Max DD ต่ำสุด</option>
            <option value="vol">เรียงตามความแกว่ง (Vol/ปี) ต่ำสุด</option>
            <option value="newest">เรียงตามวันที่ทดสอบล่าสุด</option>
          </select>
        </div>
      </div>
      <div class="toolbar" style="margin-top:10px;padding-top:10px;border-top:1px solid var(--bd);">
        <div class="grp">
          <label class="lbl"><span class="mut">Max DD ≤</span><input id="f-dd" type="range" min="5" max="100" step="1" value="50" /><b id="f-dd-v" class="mono">50%</b></label>
          <label class="lbl"><span class="mut">ความแกว่ง Vol ≤</span><input id="f-vol" type="range" min="5" max="100" step="1" value="60" /><b id="f-vol-v" class="mono">60%</b></label>
          <label class="lbl"><span class="mut">ความนิ่ง R² ≥</span><input id="f-r2" type="range" min="0" max="0.95" step="0.05" value="0" /><b id="f-r2-v" class="mono">0.00</b></label>
          <label class="lbl"><input id="f-pass" type="checkbox" /><span>แสดงเฉพาะที่ผ่าน Gate</span></label>
        </div>
        <div class="grp">
          <span id="f-count" class="mut mono" style="font-size:12px;"></span>
          <button id="f-reset" type="button" class="pill">รีเซ็ตตัวกรอง</button>
        </div>
      </div>
    </section>

    <section class="split">
      <div class="card" style="padding:0;overflow:hidden;">
        <div class="tw">
          <table class="lib-tbl">
            <thead>
              <tr>
                <th class="l">หมวด</th>
                <th class="l">โมเดล / กลยุทธ์</th>
                <th>วันที่</th>
                <th>ผลตอบแทน / CF</th>
                <th>Max DD</th>
                <th>Vol/ปี</th>
                <th>R² นิ่ง</th>
                <th>Gate</th>
                <th>เจาะลึก</th>
              </tr>
            </thead>
            <tbody id="lib-body"></tbody>
          </table>
        </div>
      </div>

      <aside class="card dossier" id="dossier">
        <div class="mut">คลิกที่โมเดลด้านซ้ายเพื่อดูสรุป หรือเปิด Dashboard ละเอียดรายตัว</div>
      </aside>
    </section>
  </main>

  <!-- VIEW B: PER-MODEL DETAILED DASHBOARD -->
  <main class="wrap hidden" id="detail-view"></main>

  <script>
    const DATA = {safe_json};
    const MODELS = DATA.models || [];
    const $ = (id) => document.getElementById(id);
    const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
    const num = (v, d = 2) => (v == null || Number.isNaN(Number(v))) ? "–" : Number(v).toFixed(d);

    const ST = {{
      cat: "ALL",
      q: "",
      sort: "stability",
      maxDd: 50,
      maxVol: 60,
      minR2: 0,
      onlyPass: false,
      selectedId: (MODELS[0] && MODELS[0].model_id) || "",
      detailId: "",
      filteredList: []
    }};

    function catBadge(m) {{
      if (m.category === "ALPHA_XAUUSD") return `<span class="badge b-xau">ALPHA · XAU</span>`;
      if (m.category === "ALPHA_ETHUSDT") return `<span class="badge b-eth">ALPHA · ETH</span>`;
      if (m.category === "ALPHA_NASDAQ") return `<span class="badge b-nas">ALPHA · NASDAQ</span>`;
      return `<span class="badge b-beta">BETA · Grid</span>`;
    }}

    function accentColor(m) {{
      if (m.category === "ALPHA_XAUUSD") return "#eab308";
      if (m.category === "ALPHA_ETHUSDT") return "#06b6d4";
      if (m.category === "ALPHA_NASDAQ") return "#a855f7";
      return "#3b82f6";
    }}

    function evalGate(m) {{
      const reasons = [];
      if (m.would_liquidate) reasons.push("LIQ");
      if (Number(m.max_drawdown_pct || 0) > ST.maxDd) reasons.push(`DD>${{ST.maxDd}}%`);
      if (ST.maxVol < 100 && Number(m.ann_vol_pct || 0) > ST.maxVol) reasons.push(`VOL>${{ST.maxVol}}%`);
      if (ST.minR2 > 0 && Number(m.equity_r2 || 0) < ST.minR2) reasons.push(`R2<${{ST.minR2.toFixed(2)}}`);
      if (m.track === "alpha" && Number(m.primary_return_pct || 0) <= 0) reasons.push("OOS<=0%");
      if (m.track === "beta" && Number(m.cashflow_net_usd || 0) <= 0) reasons.push("CF<=0");
      return {{ pass: reasons.length === 0, reasons }};
    }}

    function prepCanvas(canvas) {{
      if (!canvas) return null;
      const r = canvas.getBoundingClientRect();
      const d = window.devicePixelRatio || 1;
      const w = Math.max(200, r.width);
      const h = Math.max(120, r.height);
      canvas.width = Math.round(w * d);
      canvas.height = Math.round(h * d);
      const ctx = canvas.getContext("2d");
      ctx.setTransform(d, 0, 0, d, 0, 0);
      ctx.clearRect(0, 0, w, h);
      return {{ ctx, w, h }};
    }}

    function drawMultiLine(canvas, seriesList, opts) {{
      const box = prepCanvas(canvas);
      if (!box) return;
      const {{ ctx, w, h }} = box;
      const valid = (seriesList || []).filter((s) => s.pts && s.pts.length >= 2);
      if (!valid.length) {{
        ctx.fillStyle = "#8b9eb7";
        ctx.font = "12px sans-serif";
        ctx.fillText("ไม่มีข้อมูลเส้นกราฟสำหรับโมเดลนี้", 16, h / 2);
        return;
      }}
      const unit = (opts && opts.unit) || "%";
      const allVals = [];
      valid.forEach((s) => s.pts.forEach((v) => allVals.push(Number(v))));
      if (!opts || opts.includeZero !== false) allVals.push(0);
      let y0 = Math.min(...allVals), y1 = Math.max(...allVals);
      if (Math.abs(y1 - y0) < 1e-6) {{ y0 -= 1; y1 += 1; }}
      const pad = (y1 - y0) * 0.08;
      y0 -= pad; y1 += pad;
      const ml = 54, mr = 14, mt = 14, mb = 24;
      const plotW = w - ml - mr, plotH = h - mt - mb;
      const Y = (v) => mt + ((y1 - v) / (y1 - y0)) * plotH;

      // Grid lines
      ctx.strokeStyle = "rgba(148,163,184,0.16)";
      ctx.lineWidth = 1;
      for (let k = 0; k <= 4; k++) {{
        const v = y0 + (y1 - y0) * k / 4;
        const y = Y(v);
        ctx.beginPath(); ctx.moveTo(ml, y); ctx.lineTo(w - mr, y); ctx.stroke();
        ctx.fillStyle = "#8b9eb7";
        ctx.font = "10.5px ui-monospace, Menlo, monospace";
        ctx.textAlign = "right";
        const lbl = unit === "$" ? ("$" + v.toFixed(0)) : (unit === "ETH" ? v.toFixed(2) : (v.toFixed(1) + unit));
        ctx.fillText(lbl, ml - 6, y + 3.5);
      }}

      // Zero line
      if (y0 < 0 && y1 > 0) {{
        ctx.save();
        ctx.strokeStyle = "rgba(148,163,184,0.42)";
        ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(ml, Y(0)); ctx.lineTo(w - mr, Y(0)); ctx.stroke();
        ctx.restore();
      }}

      // Optional IS|OOS split marker
      if (opts && opts.oosRatio != null && opts.oosRatio > 0 && opts.oosRatio < 1) {{
        const ox = ml + opts.oosRatio * plotW;
        ctx.save();
        ctx.strokeStyle = "rgba(234,179,8,0.65)";
        ctx.setLineDash([4, 3]);
        ctx.lineWidth = 1.3;
        ctx.beginPath(); ctx.moveTo(ox, mt); ctx.lineTo(ox, h - mb); ctx.stroke();
        ctx.fillStyle = "#eab308";
        ctx.font = "10px ui-monospace, Menlo, monospace";
        ctx.textAlign = "left";
        ctx.fillText("OOS →", ox + 5, mt + 11);
        ctx.restore();
      }}

      // Series
      valid.forEach((ser) => {{
        const pts = ser.pts;
        const X = (i) => ml + (i / (pts.length - 1)) * plotW;
        if (ser.fill) {{
          ctx.save();
          ctx.fillStyle = ser.fill;
          ctx.beginPath();
          const baseVal = ser.fillToZero ? Math.max(y0, Math.min(y1, 0)) : y0;
          ctx.moveTo(X(0), Y(baseVal));
          pts.forEach((v, i) => ctx.lineTo(X(i), Y(v)));
          ctx.lineTo(X(pts.length - 1), Y(baseVal));
          ctx.closePath();
          ctx.fill();
          ctx.restore();
        }}
        ctx.save();
        ctx.strokeStyle = ser.color || "#3b82f6";
        ctx.lineWidth = ser.width || 2;
        if (ser.dashed) ctx.setLineDash([5, 4]);
        ctx.beginPath();
        pts.forEach((v, i) => {{
          const px = X(i), py = Y(v);
          i ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
        }});
        ctx.stroke();
        ctx.restore();
      }});

      // Bottom legend
      if (opts && opts.windowLabel) {{
        ctx.fillStyle = "#8b9eb7";
        ctx.font = "10px ui-monospace, Menlo, monospace";
        ctx.textAlign = "left";
        ctx.fillText(opts.windowLabel, ml, h - 7);
      }}
    }}

    function drawCompareBars(canvas, items) {{
      const box = prepCanvas(canvas);
      if (!box) return;
      const {{ ctx, w, h }} = box;
      if (!items || !items.length) return;
      const vals = items.map((it) => Number(it.val || 0));
      vals.push(0);
      let y0 = Math.min(...vals), y1 = Math.max(...vals);
      if (Math.abs(y1 - y0) < 1e-6) {{ y0 = -1; y1 = 1; }}
      const pad = (y1 - y0) * 0.14;
      y0 -= pad; y1 += pad;
      const ml = 48, mr = 14, mt = 18, mb = 28;
      const plotW = w - ml - mr, plotH = h - mt - mb;
      const Y = (v) => mt + ((y1 - v) / (y1 - y0)) * plotH;
      const zeroY = Y(0);

      ctx.strokeStyle = "rgba(148,163,184,0.28)";
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(ml, zeroY); ctx.lineTo(w - mr, zeroY); ctx.stroke();

      const step = plotW / items.length;
      const barW = Math.max(18, Math.min(54, step * 0.56));
      items.forEach((it, i) => {{
        const v = Number(it.val || 0);
        const bx = ml + i * step + (step - barW) / 2;
        const by = Y(v);
        const bh = Math.max(2, Math.abs(zeroY - by));
        ctx.fillStyle = it.color || (v >= 0 ? "#22c55e" : "#ef4444");
        ctx.fillRect(bx, v >= 0 ? by : zeroY, barW, bh);
        ctx.fillStyle = "#eef3fa";
        ctx.font = "10.5px ui-monospace, Menlo, monospace";
        ctx.textAlign = "center";
        ctx.fillText(it.valText || v.toFixed(1), bx + barW / 2, v >= 0 ? (by - 5) : (zeroY + bh + 12));
        ctx.fillStyle = "#8b9eb7";
        ctx.font = "10.5px sans-serif";
        ctx.fillText(it.label, bx + barW / 2, h - 8);
      }});
    }}

    function openModelDetail(modelId) {{
      if (!modelId) return;
      ST.detailId = modelId;
      ST.selectedId = modelId;
      try {{ window.location.hash = "model=" + encodeURIComponent(modelId); }} catch (_e) {{}}
      renderDetailView();
      window.scrollTo({{ top: 0, behavior: "instant" }});
    }}

    function closeModelDetail() {{
      ST.detailId = "";
      try {{ history.replaceState(null, "", window.location.pathname + window.location.search); }} catch (_e) {{ window.location.hash = ""; }}
      $("detail-view").classList.add("hidden");
      $("catalog-view").classList.remove("hidden");
      render();
    }}

    function renderDetailView() {{
      const m = MODELS.find((x) => x.model_id === ST.detailId);
      if (!m) {{
        closeModelDetail();
        return;
      }}
      $("catalog-view").classList.add("hidden");
      $("detail-view").classList.remove("hidden");

      const g = evalGate(m);
      const isAlpha = m.track === "alpha";
      const col = accentColor(m);
      const list = ST.filteredList.length ? ST.filteredList : MODELS;
      const idx = list.findIndex((x) => x.model_id === m.model_id);
      const prevM = idx > 0 ? list[idx - 1] : null;
      const nextM = (idx >= 0 && idx < list.length - 1) ? list[idx + 1] : null;
      const winText = (m.window_start && m.window_end) ? `${{m.window_start}} → ${{m.window_end}} (${{num(m.days_covered, 0)}} วัน)` : `Batch ${{m.batch_date}}`;

      const kpi6 = isAlpha ? `
        <div class="card"><div class="kl">ผลตอบแทน OOS</div><div class="kv ${{m.primary_return_pct >= 0 ? 'pos' : 'neg'}}">${{m.primary_return_pct >= 0 ? '+' : ''}}${{num(m.primary_return_pct, 2)}}%</div><div class="ks">IS: ${{num(m.is_return_pct, 1)}}% · ${{m.oos_days || 0}}d OOS</div></div>
        <div class="card"><div class="kl">OOS Sharpe (Ann)</div><div class="kv">${{num(m.oos_sharpe_ann, 2)}}</div><div class="ks">IS: ${{num(m.is_sharpe_ann, 2)}} · Full: ${{num(m.sharpe_daily_ann, 2)}}</div></div>
        <div class="card"><div class="kl">กำไรสะสม / CAGR</div><div class="kv">${{num(m.total_return_pct, 1)}}%</div><div class="ks">CAGR ${{num(m.cagr_pct, 1)}}% · B&amp;H ${{num(m.buy_hold_return_pct, 1)}}%</div></div>
        <div class="card"><div class="kl">Max Drawdown</div><div class="kv neg">-${{num(m.max_drawdown_pct, 2)}}%</div><div class="ks">OOS DD: -${{num(m.oos_max_drawdown_pct, 1)}}%</div></div>
        <div class="card"><div class="kl">ความนิ่ง R² / Vol</div><div class="kv">${{num(m.equity_r2, 2)}}</div><div class="ks">Vol ${{num(m.ann_vol_pct, 1)}}%/yr · Ulcer ${{num(m.ulcer_index_pct, 1)}}%</div></div>
        <div class="card"><div class="kl">Profit Factor / Win</div><div class="kv">${{num(m.profit_factor, 2)}}</div><div class="ks">${{m.trades}} trades · Win ${{num(m.win_rate_pct, 1)}}%</div></div>
      ` : `
        <div class="card"><div class="kl">Realized Cashflow</div><div class="kv pos">+$${{num(m.cashflow_net_usd, 2)}}</div><div class="ks">+${{num(m.primary_return_pct, 2)}}% · +$${{num(m.cashflow_per_30d_usd, 1)}}/30d</div></div>
        <div class="card"><div class="kl">AVG Weekly CF</div><div class="kv pos">+$${{num(m.avg_weekly_cf_usd, 2)}}</div><div class="ks">Positive weeks: ${{num(m.weekly_positive_cf_pct, 1)}}%</div></div>
        <div class="card"><div class="kl">MTM Return / CF÷DD</div><div class="kv">${{num(m.total_return_pct, 2)}}%</div><div class="ks">Ratio CF/DD: ${{num(m.cashflow_to_dd_ratio, 2)}}x</div></div>
        <div class="card"><div class="kl">Max MTM DD</div><div class="kv neg">-${{num(m.max_drawdown_pct, 2)}}%</div><div class="ks">Crash Stress: ${{m.crash_dd_pct != null ? "-" + num(m.crash_dd_pct, 1) + "%" : "N/A"}}</div></div>
        <div class="card"><div class="kl">ความนิ่ง R² / Vol</div><div class="kv">${{num(m.equity_r2, 2)}}</div><div class="ks">Vol ${{num(m.ann_vol_pct, 1)}}%/yr · Ulcer ${{num(m.ulcer_index_pct, 1)}}%</div></div>
        <div class="card"><div class="kl">Closed Lots / Beta</div><div class="kv">${{Number(m.trades || 0).toLocaleString()}}</div><div class="ks">Beta ${{num(m.beta, 2)}} · Corr ${{num(m.corr, 2)}}</div></div>
      `;

      const chartsHtml = isAlpha ? `
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Cumulative Equity (%) vs Underlying Benchmark</span><span class="chart-sub">Solid: Strategy · Dashed: Buy &amp; Hold</span></div>
          <div class="chart-box"><canvas id="det-c1"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Underwater Drawdown (%)</span><span class="chart-sub">Max DD -${{num(m.max_drawdown_pct, 2)}}% · Ulcer ${{num(m.ulcer_index_pct, 2)}}%</span></div>
          <div class="chart-box"><canvas id="det-c2"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">In-Sample vs Out-of-Sample Comparison</span><span class="chart-sub">IS vs OOS Return &amp; Max DD (%)</span></div>
          <div class="chart-box"><canvas id="det-c3"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Strategy vs Buy &amp; Hold Return Profile</span><span class="chart-sub">Excess Return: ${{m.excess_vs_buy_hold_pct >= 0 ? '+' : ''}}${{num(m.excess_vs_buy_hold_pct, 1)}}%</span></div>
          <div class="chart-box"><canvas id="det-c4"></canvas></div>
        </div>
      ` : `
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">MTM Equity Return (%) vs ETH Benchmark</span><span class="chart-sub">Solid: Strategy MTM · Dashed: ETH Spot</span></div>
          <div class="chart-box"><canvas id="det-c1"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Accumulated Realized Cashflow (USD)</span><span class="chart-sub">Net +$${{num(m.cashflow_net_usd, 2)}} · Avg +$${{num(m.avg_weekly_cf_usd, 2)}}/wk</span></div>
          <div class="chart-box"><canvas id="det-c2"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Underwater MTM Drawdown (%)</span><span class="chart-sub">Max DD -${{num(m.max_drawdown_pct, 2)}}% · Crash DD ${{m.crash_dd_pct != null ? "-" + num(m.crash_dd_pct, 1) + "%" : "N/A"}}</span></div>
          <div class="chart-box"><canvas id="det-c3"></canvas></div>
        </div>
        <div class="chart-card">
          <div class="chart-hdr"><span class="chart-t">Inventory Exposure Over Time (ETH)</span><span class="chart-sub">Max ${{num(m.max_open_qty, 3)}} ETH · End ${{num(m.ending_open_qty, 3)}} ETH</span></div>
          <div class="chart-box"><canvas id="det-c4"></canvas></div>
        </div>
      `;

      const mReturnRows = isAlpha ? `
        <tr><td>Out-of-Sample Return</td><td class="${{m.primary_return_pct >= 0 ? 'pos' : 'neg'}}">${{m.primary_return_pct >= 0 ? '+' : ''}}${{num(m.primary_return_pct, 2)}}%</td></tr>
        <tr><td>In-Sample Return</td><td>${{num(m.is_return_pct, 2)}}%</td></tr>
        <tr><td>Total Cumulative Return</td><td>${{num(m.total_return_pct, 2)}}%</td></tr>
        <tr><td>CAGR (Annualized)</td><td>${{num(m.cagr_pct, 2)}}%</td></tr>
        <tr><td>Buy &amp; Hold Return</td><td>${{num(m.buy_hold_return_pct, 2)}}%</td></tr>
        <tr><td>Excess vs Buy &amp; Hold</td><td class="${{m.excess_vs_buy_hold_pct >= 0 ? 'pos' : 'neg'}}">${{m.excess_vs_buy_hold_pct >= 0 ? '+' : ''}}${{num(m.excess_vs_buy_hold_pct, 2)}}%</td></tr>
        <tr><td>Sharpe / Sortino / Calmar</td><td>${{num(m.sharpe_daily_ann, 2)}} / ${{num(m.sortino_daily_ann, 2)}} / ${{num(m.calmar_ratio, 2)}}</td></tr>
      ` : `
        <tr><td>Realized Net Cashflow</td><td class="pos">+$${{num(m.cashflow_net_usd, 2)}} (+${{num(m.primary_return_pct, 2)}}%)</td></tr>
        <tr><td>Cashflow per 30 Days</td><td class="pos">+$${{num(m.cashflow_per_30d_usd, 2)}}</td></tr>
        <tr><td>Average Weekly Cashflow</td><td class="pos">+$${{num(m.avg_weekly_cf_usd, 2)}} (${{num(m.weekly_positive_cf_pct, 1)}}% +wk)</td></tr>
        <tr><td>MTM Return (Net Equity)</td><td>${{num(m.total_return_pct, 2)}}%</td></tr>
        <tr><td>Cashflow ÷ Max DD Ratio</td><td>${{num(m.cashflow_to_dd_ratio, 2)}}x</td></tr>
        <tr><td>Sharpe / Sortino / Calmar</td><td>${{num(m.sharpe_daily_ann, 2)}} / ${{num(m.sortino_daily_ann, 2)}} / ${{num(m.calmar_ratio, 2)}}</td></tr>
        <tr><td>Unrealized End / Worst</td><td>$${{num(m.unrealized_end_usd, 2)}} / $${{num(m.worst_unrealized_usd, 2)}}</td></tr>
      `;

      const mRiskRows = isAlpha ? `
        <tr><td>Max Drawdown (Full)</td><td class="neg">-${{num(m.max_drawdown_pct, 2)}}%</td></tr>
        <tr><td>IS Max DD / OOS Max DD</td><td>-${{num(m.is_max_drawdown_pct, 2)}}% / -${{num(m.oos_max_drawdown_pct, 2)}}%</td></tr>
        <tr><td>Annualized Volatility</td><td>${{num(m.ann_vol_pct, 2)}}%</td></tr>
        <tr><td>Ulcer Index</td><td>${{num(m.ulcer_index_pct, 2)}}%</td></tr>
        <tr><td>Equity Smoothness (R²)</td><td>${{num(m.equity_r2, 3)}}</td></tr>
        <tr><td>PSR vs Zero</td><td>${{num(m.psr_vs_zero, 3)}}</td></tr>
        <tr><td>Beta / Correlation</td><td>${{num(m.beta, 2)}} / ${{num(m.corr, 2)}}</td></tr>
      ` : `
        <tr><td>Max MTM Drawdown</td><td class="neg">-${{num(m.max_drawdown_pct, 2)}}%</td></tr>
        <tr><td>Crash Stress Max DD</td><td>${{m.crash_dd_pct != null ? "-" + num(m.crash_dd_pct, 2) + "%" : "N/A"}}</td></tr>
        <tr><td>Liquidation Check</td><td class="${{m.would_liquidate ? 'neg' : 'pos'}}">${{m.would_liquidate ? "LIQUIDATED" : "SURVIVED"}}</td></tr>
        <tr><td>Annualized Volatility</td><td>${{num(m.ann_vol_pct, 2)}}%</td></tr>
        <tr><td>Ulcer Index</td><td>${{num(m.ulcer_index_pct, 2)}}%</td></tr>
        <tr><td>Equity Smoothness (R²)</td><td>${{num(m.equity_r2, 3)}}</td></tr>
        <tr><td>Beta / Corr vs ETH</td><td>${{num(m.beta, 2)}} / ${{num(m.corr, 2)}}</td></tr>
      `;

      const mExecRows = isAlpha ? `
        <tr><td>Total Trades (L / S)</td><td>${{m.trades}} (${{m.long_trades || 0}} / ${{m.short_trades || 0}})</td></tr>
        <tr><td>Win Rate</td><td>${{num(m.win_rate_pct, 1)}}%</td></tr>
        <tr><td>Profit Factor</td><td>${{num(m.profit_factor, 2)}}</td></tr>
        <tr><td>Avg Trade Return</td><td>${{num(m.avg_trade_pct, 3)}}%</td></tr>
        <tr><td>Avg Hold Duration</td><td>${{num(m.avg_hold_bars, 1)}} bars</td></tr>
        <tr><td>Market Exposure</td><td>${{num(m.exposure_pct, 1)}}%</td></tr>
        <tr><td>Window / Timeframe</td><td>${{esc(m.timeframe)}} · ${{num(m.days_covered, 0)}}d</td></tr>
      ` : `
        <tr><td>Closed Grid Lots</td><td>${{Number(m.trades || 0).toLocaleString()}}</td></tr>
        <tr><td>Win Rate (Closed Lots)</td><td class="pos">${{num(m.win_rate_pct, 1)}}%</td></tr>
        <tr><td>Avg Hold Time</td><td>${{num(m.avg_hold_minutes, 0)}} min</td></tr>
        <tr><td>Max Capital Utilization</td><td>${{num(m.exposure_pct, 1)}}%</td></tr>
        <tr><td>Total Turnover</td><td>$${{Number(m.turnover_usd || 0).toLocaleString()}}</td></tr>
        <tr><td>Total Fees Paid</td><td>$${{num(m.fees_paid, 2)}}</td></tr>
        <tr><td>Cumulative Funding PnL</td><td>$${{num(m.funding_pnl, 2)}}</td></tr>
      `;

      const conds = (m.conditions || []).map((c) => `<li>${{esc(c)}}</li>`).join("");
      const repBtn = m.report_href ? `<a class="btn" href="${{esc(m.report_href)}}" target="_blank" rel="noopener">เปิด Report (.md)</a>` : "";
      const studyBtn = m.sizing_study_href ? `<a class="btn" href="${{esc(m.sizing_study_href)}}">เปรียบเทียบขนาดไม้ 3 ชุดค่า</a>` : "";

      $("detail-view").innerHTML = `
        <div class="detail-bar">
          <div>
            <div class="btn-row" style="margin-bottom:6px;">
              <button type="button" class="btn" id="btn-back-lib">← กลับหน้าห้องสมุดโมเดล</button>
              ${{catBadge(m)}}
              <span class="badge ${{g.pass ? 'b-pass' : 'b-fail'}}">${{g.pass ? 'PASS GATE' : 'FAIL: ' + esc(g.reasons.join(', '))}}</span>
              <span class="mut mono" style="font-size:12px;">Trial #${{m.trial_number}} · ${{esc(winText)}}</span>
            </div>
            <div class="detail-title">${{esc(m.title)}}</div>
            <div class="mut mono" style="font-size:12px;">${{esc(m.model_id)}}</div>
          </div>
          <div class="btn-row">
            ${{prevM ? `<button type="button" class="btn" id="btn-prev-m">← ก่อนหน้า</button>` : ""}}
            ${{nextM ? `<button type="button" class="btn" id="btn-next-m">ถัดไป →</button>` : ""}}
            <a class="btn pri" href="${{esc(m.dashboard_href)}}">เปิด 9-Panel วันทดสอบ</a>
            <a class="btn" href="${{esc(m.top9_href)}}">ดู Top-9</a>
            ${{studyBtn}}
            ${{repBtn}}
          </div>
        </div>

        <section class="kpis-6">${{kpi6}}</section>
        <section class="chart-grid">${{chartsHtml}}</section>

        <section class="matrix-3">
          <div class="card"><h2 style="margin-bottom:8px;">Return &amp; Efficiency Matrix</h2><table class="kv-tbl">${{mReturnRows}}</table></div>
          <div class="card"><h2 style="margin-bottom:8px;">Risk &amp; Stability Matrix</h2><table class="kv-tbl">${{mRiskRows}}</table></div>
          <div class="card"><h2 style="margin-bottom:8px;">Execution &amp; Cost Matrix</h2><table class="kv-tbl">${{mExecRows}}</table></div>
        </section>

        <section class="detail-2">
          <div class="card" style="display:flex;flex-direction:column;gap:12px;">
            <h2>สเปกกลยุทธ์และเงื่อนไขการทำงาน (Strategy Blueprint)</h2>
            <div class="sgrid">
              <div class="sbox"><div class="ml">ระยะเข้า (Entry)</div><div class="sv">${{esc(m.entry_rule || "-")}}</div></div>
              <div class="sbox"><div class="ml">ระยะออก (Exit / TP)</div><div class="sv">${{esc(m.exit_rule || "-")}}</div></div>
              <div class="sbox sbox-full"><div class="ml">ขนาดไม้ (Order Size &amp; Cap)</div><div class="sv">${{esc(m.size_rule || "-")}}</div></div>
              <div class="sbox sbox-full"><div class="ml">วิธีคำนวณ Signal</div><div class="sv">${{esc(m.signal_formula || "-")}}</div></div>
            </div>
            ${{m.hypothesis ? `<div class="mbox"><div class="ml">สมมติฐานกลยุทธ์ (Hypothesis)</div><div class="sv" style="font-weight:500;">${{esc(m.hypothesis)}}</div></div>` : ""}}
            <div>
              <div class="ml">เงื่อนไขและพารามิเตอร์ฉบับเต็ม</div>
              <ul class="cond-list">${{conds}}</ul>
            </div>
          </div>
          <div class="card" style="display:flex;flex-direction:column;gap:10px;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <h2>Spec JSON &amp; Reproducible CLI</h2>
              <button type="button" class="btn" id="btn-copy-cli" style="padding:5px 10px;font-size:11.5px;">คัดลอก CLI</button>
            </div>
            <pre class="code" style="max-height:360px;">${{esc(m.reuse_cmd)}}\n\n${{esc(JSON.stringify(m.spec || {{}}, null, 2))}}</pre>
          </div>
        </section>
      `;

      $("btn-back-lib").onclick = closeModelDetail;
      if (prevM && $("btn-prev-m")) $("btn-prev-m").onclick = () => openModelDetail(prevM.model_id);
      if (nextM && $("btn-next-m")) $("btn-next-m").onclick = () => openModelDetail(nextM.model_id);
      if ($("btn-copy-cli")) {{
        $("btn-copy-cli").onclick = () => {{
          try {{ navigator.clipboard.writeText(m.reuse_cmd || ""); $("btn-copy-cli").textContent = "คัดลอกแล้ว"; }} catch (_e) {{}}
        }};
      }}

      requestAnimationFrame(() => {{
        if (isAlpha) {{
          drawMultiLine($("det-c1"), [
            {{ pts: m.bench_spark, color: "#94a3b8", width: 1.5, dashed: true }},
            {{ pts: m.spark, color: col, width: 2.2 }}
          ], {{ unit: "%", oosRatio: m.oos_ratio, windowLabel: winText }});
          drawMultiLine($("det-c2"), [
            {{ pts: m.dd_spark, color: "#ef4444", width: 1.8, fill: "rgba(239,68,68,0.16)", fillToZero: true }}
          ], {{ unit: "%", oosRatio: m.oos_ratio, windowLabel: "Underwater Drawdown" }});
          drawCompareBars($("det-c3"), [
            {{ label: "IS Return%", val: m.is_return_pct, valText: num(m.is_return_pct, 1) + "%", color: "#3b82f6" }},
            {{ label: "OOS Return%", val: m.primary_return_pct, valText: num(m.primary_return_pct, 1) + "%", color: m.primary_return_pct >= 0 ? "#22c55e" : "#ef4444" }},
            {{ label: "IS MaxDD%", val: -Math.abs(m.is_max_drawdown_pct || 0), valText: "-" + num(m.is_max_drawdown_pct, 1) + "%", color: "#f59e0b" }},
            {{ label: "OOS MaxDD%", val: -Math.abs(m.oos_max_drawdown_pct || 0), valText: "-" + num(m.oos_max_drawdown_pct, 1) + "%", color: "#ef4444" }}
          ]);
          drawCompareBars($("det-c4"), [
            {{ label: "Strategy%", val: m.total_return_pct, valText: num(m.total_return_pct, 1) + "%", color: col }},
            {{ label: "Buy&Hold%", val: m.buy_hold_return_pct, valText: num(m.buy_hold_return_pct, 1) + "%", color: "#94a3b8" }},
            {{ label: "Excess%", val: m.excess_vs_buy_hold_pct, valText: num(m.excess_vs_buy_hold_pct, 1) + "%", color: m.excess_vs_buy_hold_pct >= 0 ? "#22c55e" : "#ef4444" }},
            {{ label: "Vol/yr%", val: m.ann_vol_pct, valText: num(m.ann_vol_pct, 1) + "%", color: "#a855f7" }}
          ]);
        }} else {{
          drawMultiLine($("det-c1"), [
            {{ pts: m.bench_spark, color: "#eab308", width: 1.5, dashed: true }},
            {{ pts: m.spark, color: "#3b82f6", width: 2.2 }}
          ], {{ unit: "%", windowLabel: winText }});
          drawMultiLine($("det-c2"), [
            {{ pts: m.cf_spark, color: "#22c55e", width: 2.2, fill: "rgba(34,197,94,0.16)", fillToZero: true }}
          ], {{ unit: "$", windowLabel: "Realized Cashflow (USD)" }});
          drawMultiLine($("det-c3"), [
            {{ pts: m.dd_spark, color: "#ef4444", width: 1.8, fill: "rgba(239,68,68,0.16)", fillToZero: true }}
          ], {{ unit: "%", windowLabel: "MTM Underwater Drawdown" }});
          drawMultiLine($("det-c4"), [
            {{ pts: m.inv_spark, color: "#06b6d4", width: 1.9, fill: "rgba(6,182,212,0.16)", fillToZero: true }}
          ], {{ unit: "ETH", windowLabel: "Open Inventory (ETH)" }});
        }}
      }});
    }}

    function renderDossier(m) {{
      if (!m) {{
        $("dossier").innerHTML = `<div class="mut">ไม่พบโมเดลตามเงื่อนไขที่กรอง</div>`;
        return;
      }}
      const g = evalGate(m);
      const isAlpha = m.track === "alpha";
      const col = accentColor(m);
      const metricsHtml = isAlpha ? `
        <div class="mbox"><div class="ml">กำไร OOS</div><div class="mv ${{m.primary_return_pct >= 0 ? 'pos' : 'neg'}}">${{m.primary_return_pct >= 0 ? '+' : ''}}${{num(m.primary_return_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">OOS / IS Sharpe</div><div class="mv">${{num(m.oos_sharpe_ann)}} / ${{num(m.is_sharpe_ann)}}</div></div>
        <div class="mbox"><div class="ml">กำไรรวม / CAGR</div><div class="mv">${{num(m.total_return_pct, 1)}}% / ${{num(m.cagr_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">Max DD</div><div class="mv neg">-${{num(m.max_drawdown_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">ความแกว่ง (Vol/ปี)</div><div class="mv">${{num(m.ann_vol_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">ความนิ่ง R² / Ulcer</div><div class="mv">${{num(m.equity_r2, 2)}} / ${{num(m.ulcer_index_pct, 1)}}%</div></div>
      ` : `
        <div class="mbox"><div class="ml">Realized Cashflow</div><div class="mv pos">+$${{num(m.cashflow_net_usd, 0)}}</div></div>
        <div class="mbox"><div class="ml">AVG Weekly CF</div><div class="mv pos">+$${{num(m.avg_weekly_cf_usd, 1)}}/wk</div></div>
        <div class="mbox"><div class="ml">MTM / CF÷DD</div><div class="mv">${{num(m.total_return_pct, 1)}}% · ${{num(m.cashflow_to_dd_ratio, 2)}}x</div></div>
        <div class="mbox"><div class="ml">Max MTM DD</div><div class="mv neg">-${{num(m.max_drawdown_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">ความแกว่ง (Vol/ปี)</div><div class="mv">${{num(m.ann_vol_pct, 1)}}%</div></div>
        <div class="mbox"><div class="ml">ความนิ่ง R² / Ulcer</div><div class="mv">${{num(m.equity_r2, 2)}} / ${{num(m.ulcer_index_pct, 1)}}%</div></div>
      `;

      const specCards = `
        <div class="sgrid">
          <div class="sbox"><div class="ml">ระยะเข้า (Entry)</div><div class="sv">${{esc(m.entry_rule || "-")}}</div></div>
          <div class="sbox"><div class="ml">ระยะออก (Exit / TP)</div><div class="sv">${{esc(m.exit_rule || "-")}}</div></div>
          <div class="sbox sbox-full"><div class="ml">ขนาดไม้ (Order Size &amp; Cap)</div><div class="sv">${{esc(m.size_rule || "-")}}</div></div>
          <div class="sbox sbox-full"><div class="ml">วิธีคำนวณ Signal</div><div class="sv">${{esc(m.signal_formula || "-")}}</div></div>
        </div>
      `;

      $("dossier").innerHTML = `
        <div class="d-head">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <div>${{catBadge(m)}} <span class="badge ${{g.pass ? 'b-pass' : 'b-fail'}}">${{g.pass ? 'PASS GATE' : 'FAIL: ' + esc(g.reasons.join(', '))}}</span></div>
            <span class="mut mono" style="font-size:11.5px;">Trial #${{m.trial_number}} · ${{esc(m.batch_date)}}</span>
          </div>
          <div class="d-title">${{esc(m.title)}}</div>
          <div class="mut mono" style="font-size:11.5px;">${{esc(m.model_id)}}</div>
        </div>
        <div class="spark-box"><canvas id="lib-spark"></canvas></div>
        <div class="btn-row">
          <button type="button" class="btn pri" id="btn-open-detail" style="flex:1;">เปิด Dashboard ละเอียดรายโมเดล →</button>
          <a class="btn" href="${{esc(m.dashboard_href)}}">9-Panel วันทดสอบ</a>
        </div>
        <div class="mgrid">${{metricsHtml}}</div>
        ${{specCards}}
      `;
      $("btn-open-detail").onclick = () => openModelDetail(m.model_id);
      requestAnimationFrame(() => {{
        drawMultiLine($("lib-spark"), [
          {{ pts: m.bench_spark, color: "rgba(148,163,184,0.45)", width: 1.2, dashed: true }},
          {{ pts: m.spark, color: col, width: 2 }}
        ], {{ unit: "%", oosRatio: m.oos_ratio }});
      }});
    }}

    function render() {{
      const q = ST.q.trim().toLowerCase();
      const list = MODELS.filter((m) => {{
        if (ST.cat !== "ALL" && m.category !== ST.cat) return false;
        if (q) {{
          const hay = `${{m.model_id}} ${{m.title}} ${{m.family}} ${{m.symbol}} ${{m.timeframe}} ${{m.hypothesis}} ${{m.entry_rule || ""}} ${{m.exit_rule || ""}} ${{m.size_rule || ""}} ${{m.signal_formula || ""}} ${{(m.conditions || []).join(" ")}}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        if (ST.onlyPass && !evalGate(m).pass) return false;
        return true;
      }});

      list.sort((a, b) => {{
        if (ST.sort === "stability") {{
          if (Math.abs(b.equity_r2 - a.equity_r2) > 1e-4) return b.equity_r2 - a.equity_r2;
          return a.ann_vol_pct - b.ann_vol_pct;
        }}
        if (ST.sort === "primary") {{
          const va = a.track === "beta" ? a.cashflow_net_usd : a.primary_return_pct * 100;
          const vb = b.track === "beta" ? b.cashflow_net_usd : b.primary_return_pct * 100;
          return vb - va;
        }}
        if (ST.sort === "dd") return a.max_drawdown_pct - b.max_drawdown_pct;
        if (ST.sort === "vol") return a.ann_vol_pct - b.ann_vol_pct;
        return String(b.batch_date).localeCompare(String(a.batch_date)) || (b.trial_number - a.trial_number);
      }});
      ST.filteredList = list;

      const passAll = list.filter((m) => evalGate(m).pass);
      const avgVol = list.length ? list.reduce((s, m) => s + Number(m.ann_vol_pct || 0), 0) / list.length : 0;
      const bestStab = list.reduce((a, m) => (!a || m.equity_r2 > a.equity_r2) ? m : a, null);
      $("kpis").innerHTML = `
        <div class="card"><div class="kl">โมเดลในห้องสมุดทั้งหมด</div><div class="kv">${{DATA.total_models.toLocaleString()}}</div><div class="ks">Alpha ${{DATA.alpha_count}} · Beta ${{DATA.beta_count}}</div></div>
        <div class="card"><div class="kl">ผ่าน Gate ปัจจุบัน</div><div class="kv pos">${{passAll.length}} / ${{list.length}}</div><div class="ks">DD ≤ ${{ST.maxDd}}% · Vol ≤ ${{ST.maxVol}}%</div></div>
        <div class="card"><div class="kl">ความแกว่งพอร์ตเฉลี่ย (Vol/ปี)</div><div class="kv">${{avgVol.toFixed(1)}}%</div><div class="ks">คำนวณจากชุดที่กรองอยู่</div></div>
        <div class="card"><div class="kl">ความนิ่งสูงสุด (Equity R²)</div><div class="kv" style="font-size:16px;">${{bestStab ? num(bestStab.equity_r2, 2) : "–"}}</div><div class="ks" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${{bestStab ? esc(bestStab.title) : "–"}}</div></div>
      `;
      $("f-count").textContent = `แสดง ${{list.length}} จาก ${{MODELS.length}} โมเดล`;

      if (!list.some((m) => m.model_id === ST.selectedId)) {{
        ST.selectedId = (list[0] && list[0].model_id) || "";
      }}
      const tbody = $("lib-body");
      tbody.innerHTML = list.map((m) => {{
        const g = evalGate(m);
        const perf = m.track === "beta"
          ? `<span class="pos">+$${{num(m.cashflow_net_usd, 0)}}</span>`
          : `<span class="${{m.primary_return_pct >= 0 ? 'pos' : 'neg'}}">${{m.primary_return_pct >= 0 ? '+' : ''}}${{num(m.primary_return_pct, 1)}}% OOS</span>`;
        return `<tr data-id="${{esc(m.model_id)}}" class="${{m.model_id === ST.selectedId ? 'sel' : ''}}">
          <td class="l">${{catBadge(m)}}</td>
          <td class="l"><div class="lib-name" title="${{esc(m.title)}}"><b>${{esc(m.title)}}</b></div><div class="mut mono lib-name" style="font-size:11px;" title="${{esc(m.model_id)}}">${{esc(m.model_id)}}</div></td>
          <td class="mono">${{esc(m.batch_date)}}</td>
          <td class="mono">${{perf}}</td>
          <td class="mono neg">-${{num(m.max_drawdown_pct, 1)}}%</td>
          <td class="mono">${{num(m.ann_vol_pct, 1)}}%</td>
          <td class="mono">${{num(m.equity_r2, 2)}}</td>
          <td><span class="badge ${{g.pass ? 'b-pass' : 'b-fail'}}">${{g.pass ? 'PASS' : 'FAIL'}}</span></td>
          <td><button type="button" class="open-mini" data-open="${{esc(m.model_id)}}">Dashboard</button></td>
        </tr>`;
      }}).join("") || `<tr><td colspan="9" class="l mut" style="padding:18px;">ไม่พบโมเดลที่ตรงกับตัวกรอง</td></tr>`;

      tbody.querySelectorAll("tr[data-id]").forEach((tr) => {{
        tr.onclick = (ev) => {{
          if (ev.target && ev.target.closest && ev.target.closest("button[data-open]")) return;
          ST.selectedId = tr.dataset.id;
          tbody.querySelectorAll("tr").forEach((r) => r.classList.toggle("sel", r.dataset.id === ST.selectedId));
          renderDossier(MODELS.find((x) => x.model_id === ST.selectedId));
        }};
        tr.ondblclick = () => openModelDetail(tr.dataset.id);
      }});
      tbody.querySelectorAll("button[data-open]").forEach((btn) => {{
        btn.onclick = () => openModelDetail(btn.getAttribute("data-open"));
      }});
      renderDossier(list.find((x) => x.model_id === ST.selectedId) || list[0] || null);
    }}

    function syncFromHash() {{
      const h = (window.location.hash || "").replace(/^#/, "");
      const params = new URLSearchParams(h);
      const mid = params.get("model");
      const cat = params.get("cat");
      if (cat && ["ALL", "ALPHA_XAUUSD", "ALPHA_ETHUSDT", "ALPHA_NASDAQ", "BETA_ETH_GRID"].includes(cat)) {{
        ST.cat = cat;
        document.querySelectorAll("#cat-pills .pill").forEach((x) => x.classList.toggle("on", x.dataset.cat === cat));
      }}
      if (mid && MODELS.some((m) => m.model_id === mid)) {{
        ST.detailId = mid;
        ST.selectedId = mid;
        renderDetailView();
      }} else {{
        ST.detailId = "";
        $("detail-view").classList.add("hidden");
        $("catalog-view").classList.remove("hidden");
        render();
      }}
    }}

    document.querySelectorAll("#cat-pills .pill").forEach((b) => {{
      b.onclick = () => {{
        ST.cat = b.dataset.cat;
        document.querySelectorAll("#cat-pills .pill").forEach((x) => x.classList.toggle("on", x === b));
        render();
      }};
    }});
    $("nav-lib").addEventListener("click", (ev) => {{
      if (ST.detailId) {{ ev.preventDefault(); closeModelDetail(); }}
    }});
    $("q-search").addEventListener("input", (e) => {{ ST.q = e.target.value; render(); }});
    $("q-sort").addEventListener("change", (e) => {{ ST.sort = e.target.value; render(); }});
    $("f-dd").addEventListener("input", (e) => {{ ST.maxDd = Number(e.target.value); $("f-dd-v").textContent = ST.maxDd + "%"; render(); }});
    $("f-vol").addEventListener("input", (e) => {{ ST.maxVol = Number(e.target.value); $("f-vol-v").textContent = ST.maxVol >= 100 ? "ไม่จำกัด" : (ST.maxVol + "%"); render(); }});
    $("f-r2").addEventListener("input", (e) => {{ ST.minR2 = Number(e.target.value); $("f-r2-v").textContent = ST.minR2.toFixed(2); render(); }});
    $("f-pass").addEventListener("change", (e) => {{ ST.onlyPass = e.target.checked; render(); }});
    $("f-reset").onclick = () => {{
      ST.cat = "ALL"; ST.q = ""; ST.sort = "stability"; ST.maxDd = 50; ST.maxVol = 60; ST.minR2 = 0; ST.onlyPass = false;
      $("q-search").value = ""; $("q-sort").value = "stability";
      $("f-dd").value = "50"; $("f-dd-v").textContent = "50%";
      $("f-vol").value = "60"; $("f-vol-v").textContent = "60%";
      $("f-r2").value = "0"; $("f-r2-v").textContent = "0.00";
      $("f-pass").checked = false;
      document.querySelectorAll("#cat-pills .pill").forEach((x) => x.classList.toggle("on", x.dataset.cat === "ALL"));
      render();
    }};
    $("theme-toggle").addEventListener("click", () => {{
      document.body.classList.toggle("light");
      try {{ localStorage.setItem("wt_lab_theme", document.body.classList.contains("light") ? "light" : "dark"); }} catch (_e) {{}}
    }});
    try {{ if (localStorage.getItem("wt_lab_theme") === "light") document.body.classList.add("light"); }} catch (_e) {{}}
    window.addEventListener("hashchange", syncFromHash);
    window.addEventListener("resize", () => {{
      if (ST.detailId) {{ renderDetailView(); }}
      else {{
        const cur = MODELS.find((x) => x.model_id === ST.selectedId);
        if (cur) renderDossier(cur);
      }}
    }});
    syncFromHash();

    (function () {{
      if (!window.parent || window.parent === window) return;
      document.documentElement.style.minHeight = "0";
      document.documentElement.style.height = "auto";
      document.body.style.minHeight = "0";
      document.body.style.height = "auto";
      document.body.style.overflowY = "hidden";
      let lastH = 0;
      function postH(force) {{
        const main = document.querySelector(".wrap") || document.body;
        const rectBottom = main ? Math.ceil(main.getBoundingClientRect().bottom + 24) : 0;
        const h = Math.ceil(Math.max(document.body.offsetHeight || 0, rectBottom));
        if (h > 0 && (force || Math.abs(h - lastH) > 4)) {{
          lastH = h;
          try {{ window.parent.postMessage({{ type: "writetime-lab-height", height: h }}, "*"); }} catch (_e) {{}}
        }}
      }}
      window.addEventListener("load", () => postH(true));
      window.addEventListener("resize", () => postH(false));
      window.addEventListener("hashchange", function () {{ setTimeout(() => postH(true), 120); }});
      if (typeof ResizeObserver !== "undefined") {{
        const ro = new ResizeObserver(() => postH(false));
        ro.observe(document.body);
        const main = document.querySelector(".wrap");
        if (main && main !== document.body) ro.observe(main);
      }}
      if (typeof MutationObserver !== "undefined") {{
        new MutationObserver(() => requestAnimationFrame(() => postH(false))).observe(document.body, {{
          childList: true,
          subtree: true,
          attributes: true,
          attributeFilter: ["class", "style"],
        }});
      }}
      setTimeout(() => postH(true), 120);
      setTimeout(() => postH(true), 500);
    }})();
  </script>
</body>
</html>
"""
