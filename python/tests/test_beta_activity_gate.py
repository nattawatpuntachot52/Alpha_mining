from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SRC = REPO_ROOT / "python"
if str(PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(PYTHON_SRC))

from alpha_mining.research.beta_dashboard import render_dashboard_html  # noqa: E402
from alpha_mining.research.beta_store import BetaModelStore  # noqa: E402


class _DashboardElements(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.elements: dict[str, dict[str, Any]] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if "id" in values:
            self.elements[str(values["id"])] = {
                "tag": tag,
                "type": values.get("type", ""),
                "attrs": values,
                "value": values.get("value", ""),
                "checked": "checked" in values,
            }


def _model(model_id: str, **overrides: Any) -> dict[str, Any]:
    row = {
        "model_id": model_id,
        "signal_name": "ha_1m",
        "batch_date": "2026-12-03",
        "cashflow_net_usd": 1000.0,
        "max_drawdown_pct": 10.0,
        "ann_vol_pct": 10.0,
        "equity_r2": 0.5,
        "active_trading_pct": 80.0,
        "weekly_positive_cf_pct": 55.0,
        "weekly_count": 100,
        "closed_trades_count": 100,
        "would_liquidate": False,
        "cashflow_to_dd_ratio": 100.0,
        "mtm_return_pct": 10.0,
    }
    row.update(overrides)
    return row


# Run the emitted gate functions and event listeners, with only unrelated chart
# dependencies stubbed. The real ranking renderer exercises the failure badges.
_NODE_HARNESS = r"""
const fs = require('fs');
const vm = require('vm');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const script = input.script;
new vm.Script(script); // Syntax-check the entire generated dashboard, too.
function between(start, end) {
  const first = script.indexOf(start);
  const last = script.indexOf(end, first);
  if (first < 0 || last < 0) throw new Error(`Missing dashboard section: ${start}`);
  return script.slice(first, last);
}
const nodes = new Map();
function element(initial = {}) {
  const listeners = new Map();
  return Object.assign({
    value: '', checked: false, textContent: '', children: [], className: '',
    classList: {toggle() {}},
    addEventListener(type, callback) {
      if (!listeners.has(type)) listeners.set(type, []);
      listeners.get(type).push(callback);
    },
    dispatch(type) {
      const callbacks = listeners.get(type) || [];
      if (!callbacks.length) throw new Error(`No ${type} listener on ${this.id}`);
      callbacks.forEach(callback => callback({target: this}));
    },
    appendChild(child) { this.children.push(child); },
    set innerHTML(value) { this.markup = value; this.children = []; },
    get innerHTML() { return this.markup || ''; }
  }, initial);
}
for (const [id, initial] of Object.entries(input.elements)) {
  nodes.set(id, element(Object.assign({id}, initial)));
}
const document = {
  getElementById(id) { return nodes.get(id) || null; },
  createElement() { return element(); }
};
const dependencies = `
const assert = require('assert/strict');
let activePanelScope = 'daily';
let currentTab = 'ranking';
let selectedId = null;
let cachedWindowData = null;
let cachedWindowKey = '';
const visibleIds = new Set();
const renderInspector = () => {};
const updateLookbackUi = () => {};
const renderDailyPillsAndTables = () => {};
const drawAllDailyCharts = () => {};
const getPoolModels = () => computeBetaRankedPool().top;
const fmtUsd = value => '$' + Number(value || 0).toFixed(2);
const fmtPct = value => Number(value || 0).toFixed(2) + '%';
const escHtml = value => String(value ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const node = id => document.getElementById(id);
const rowHtml = id => node('rank-body').children.find(row => row.innerHTML.includes(id)).innerHTML;
`;
const program = dependencies
  + between('const PAYLOAD = ', 'let activePanelScope = ')
  + between('function syncBetaGateUi()', 'function renderAllModelsTable()')
  + between('["rank-mode",', '\n    [\n      ["t9-scope-all"')
  + '\nsyncBetaGateUi();\n'
  + input.assertions;
vm.runInNewContext(program, {require, document}, {timeout: 10000});
"""


class TestBetaActivityGate(unittest.TestCase):
    def _run_js(
        self,
        assertions: str,
        *,
        models: list[dict[str, Any]] | None = None,
        threshold: float | None = None,
    ) -> None:
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node not installed")
        rows = models if models is not None else [_model("beta_activity")]
        hard_gates: dict[str, Any] = {"max_drawdown_pct_limit": 40.0}
        if threshold is not None:
            hard_gates["min_active_trading_pct"] = threshold
        html = render_dashboard_html(
            batch_date="2026-12-03",
            batch_metrics=rows,
            all_models_metrics=rows,
            ranking_board={"ranking_rule": {"hard_gates": hard_gates, "top_n": 9}},
        )
        match = re.search(r"<script>([\s\S]*?)</script>", html)
        self.assertIsNotNone(match)
        parser = _DashboardElements()
        parser.feed(html)
        proc = subprocess.run(
            [node_bin, "-e", _NODE_HARNESS],
            input=json.dumps({
                "script": match.group(1),  # type: ignore[union-attr]
                "elements": parser.elements,
                "assertions": assertions,
            }),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)

    def test_activity_boundary_uses_unrounded_metric_and_truthful_badge(self) -> None:
        rows = [
            _model("beta_below", active_trading_pct=69.99),
            _model("beta_equal", active_trading_pct=70.0),
            _model("beta_above", active_trading_pct=70.01),
        ]
        self._run_js(r"""
const pool = computeBetaRankedPool();
assert.deepEqual(pool.qual.map(m => m.model_id), ['beta_equal', 'beta_above']);
assert.deepEqual(pool.top.map(m => m.model_id), ['beta_equal', 'beta_above']);
for (const m of pool.rows) {
  assert.equal(m.passGate, betaPassesGate(m));
  assert.equal(m.passGate, m.gateReasons.length === 0);
}
const below = pool.rows.find(m => m.model_id === 'beta_below');
assert.equal(below.gateReasons.length, 1);
assert.match(below.gateReasons[0], /Activity/);
assert.doesNotMatch(below.gateReasons[0], /CF/);
renderRanking();
assert.match(rowHtml('beta_below'), /Activity/);
assert.match(rowHtml('beta_below'), /69\.99%/);
assert.doesNotMatch(rowHtml('beta_below'), /CF&lt;|CF <|CF&lt;\$/);
assert.match(rowHtml('beta_equal'), /badge-pass/);
assert.match(rowHtml('beta_equal'), /70\.00%/);
assert.match(rowHtml('beta_above'), /badge-pass/);
assert.match(rowHtml('beta_above'), /70\.01%/);
assert.match(node('kpi-gate').textContent, /Activity.*70/);
""", models=rows)

    def test_all_failed_gates_are_reported_by_ranking(self) -> None:
        self._run_js(r"""
const m = PAYLOAD.models[0];
const reasons = betaGateReasons(m);
assert.equal(reasons.length, 6);
for (const expected of ['LIQ', 'DD', 'VOL', 'R', 'CF', 'Activity']) {
  assert.ok(reasons.some(reason => reason.includes(expected)), expected);
}
assert.equal(betaPassesGate(m), false);
renderRanking();
const html = rowHtml(m.model_id);
for (const reason of reasons) assert.ok(html.includes(escHtml(reason)), reason);
""", models=[_model(
            "beta_multi_failure", would_liquidate=True, max_drawdown_pct=41.0,
            ann_vol_pct=23.0, equity_r2=0.01, cashflow_net_usd=-1.0,
            active_trading_pct=65.0,
        )])

    def test_invalid_metrics_fail_closed_with_truthful_reasons_and_existing_bypasses(self) -> None:
        self._run_js(r"""
const valid = PAYLOAD.models[0];
const invalid = [
  ['max_drawdown_pct', 'DD'],
  ['cashflow_net_usd', 'CF'],
  ['ann_vol_pct', 'VOL'],
  ['equity_r2', 'R²'],
  ['active_trading_pct', 'Activity'],
].map(([field, label], index) => ({
  ...valid, model_id: 'beta_invalid_' + index, [field]: 'bad-metric', expectedLabel: label
}));
const proxy = {...valid, model_id: 'beta_invalid_proxy', weekly_positive_cf_pct: 'bad-metric'};
delete proxy.active_trading_pct;
invalid.push({...proxy, expectedLabel: 'Activity'});
const combined = {
  ...valid, model_id: 'beta_invalid_combined', max_drawdown_pct: 'bad-metric',
  cashflow_net_usd: 'bad-metric', ann_vol_pct: 'bad-metric',
  equity_r2: 'bad-metric', active_trading_pct: 'bad-metric'
};
PAYLOAD.models.splice(0, PAYLOAD.models.length, ...invalid, combined);
const pool = computeBetaRankedPool();
assert.equal(pool.qual.length, 0);
for (const m of invalid) {
  const reasons = betaGateReasons(m);
  assert.equal(reasons.length, 1, m.model_id);
  assert.match(reasons[0], /ข้อมูลไม่ถูกต้อง/, m.model_id);
  assert.ok(reasons[0].startsWith(m.expectedLabel + ':'), m.model_id);
  assert.equal(betaPassesGate(m), false, m.model_id);
}
assert.match(betaGateReasons(proxy)[0], /Wk\+ proxy/);
assert.match(betaActivityText(proxy), /ข้อมูลไม่ถูกต้อง.*Wk\+ proxy/);
assert.doesNotMatch(betaActivityText(proxy), /NaN/);
assert.equal(betaGateReasons(combined).length, 5);
renderRanking();
for (const m of pool.rows) {
  assert.equal(m.passGate, m.gateReasons.length === 0, m.model_id);
  assert.equal(m.passGate, betaPassesGate(m), m.model_id);
  const html = rowHtml(m.model_id);
  assert.match(html, /badge-fail/, m.model_id);
  for (const reason of m.gateReasons) assert.ok(html.includes(escHtml(reason)), reason);
}
const optionalOnly = {...valid, ann_vol_pct: 'bad-metric', equity_r2: 'bad-metric', active_trading_pct: 'bad-metric'};
BETA_GATES.maxVol = 60;
BETA_GATES.minR2 = 0;
BETA_GATES.minActivePct = 0;
assert.equal(betaPassesGate(optionalOnly), true, 'Disabled optional gates retain their bypasses');
Object.assign(BETA_GATES, DEFAULT_BETA_GATES);
const legacy = {...valid, active_trading_pct: 'bad-metric', weekly_count: 0, closed_trades_count: 1};
assert.equal(betaPassesGate(legacy), true, 'Existing legacy Activity exemption remains');
assert.equal(betaPassesGate({...legacy, closed_trades_count: 0}), false, 'No trades means no legacy exemption');
""")

    def test_legacy_activity_exception_matches_backend_and_proxy_is_labeled(self) -> None:
        rows = [
            _model("beta_zero_no_trades", active_trading_pct=0.0, weekly_count=0, closed_trades_count=0),
            _model("beta_zero_with_trades", active_trading_pct=0.0, weekly_count=0, closed_trades_count=1),
            _model("beta_known_weeks_no_activity", active_trading_pct=0.0, weekly_count=1),
            _model("beta_actual_beats_proxy", active_trading_pct=0.0, weekly_positive_cf_pct=100.0),
        ]
        for model_id, proxy, weeks, trades in [
            ("beta_proxy_below", 69.99, 100, 10),
            ("beta_proxy_equal", 70.0, 100, 10),
            ("beta_proxy_no_weeks", 0.0, 0, 1),
            ("beta_proxy_no_trades", 0.0, 0, 0),
        ]:
            row = _model(model_id, weekly_positive_cf_pct=proxy, weekly_count=weeks, closed_trades_count=trades)
            del row["active_trading_pct"]
            rows.append(row)
        missing = _model("beta_missing_activity", weekly_count=0, closed_trades_count=0)
        del missing["active_trading_pct"]
        del missing["weekly_positive_cf_pct"]
        rows.append(missing)
        expected = {m["model_id"]: not BetaModelStore.evaluate_hard_gates(m) for m in rows}
        self._run_js("const expected = " + json.dumps(expected) + r""";
for (const m of PAYLOAD.models) {
  assert.equal(betaPassesGate(m), expected[m.model_id], m.model_id);
}
const actual = betaActivityInfo(PAYLOAD.models.find(m => m.model_id === 'beta_actual_beats_proxy'));
assert.equal(actual.value, 0);
assert.equal(actual.isProxy, false);
const proxyModel = PAYLOAD.models.find(m => m.model_id === 'beta_proxy_below');
const proxy = betaActivityInfo(proxyModel);
assert.equal(proxy.value, 69.99);
assert.equal(proxy.isProxy, true);
assert.match(betaGateReasons(proxyModel).join(' '), /Wk\+ proxy/);
renderRanking();
assert.match(rowHtml('beta_proxy_equal'), /Wk\+ proxy/);
assert.doesNotMatch(rowHtml('beta_actual_beats_proxy'), /Wk\+ proxy/);
assert.match(rowHtml('beta_missing_activity'), /ไม่มีข้อมูล/);
assert.equal(betaActivityInfo(PAYLOAD.models.find(m => m.model_id === 'beta_missing_activity')).missing, true);
""", models=rows)

    def test_activity_controls_sync_input_change_and_both_reset_buttons(self) -> None:
        self._run_js(r"""
const originalPayload = JSON.stringify(PAYLOAD);
const ids = ['activity-slider', 'activity-input', 't9-activity-slider', 't9-activity-input'];
const expectThreshold = value => {
  assert.equal(BETA_GATES.minActivePct, value);
  for (const id of ids) assert.equal(Number(node(id).value), value, id);
  for (const id of ['activity-label', 't9-activity-label']) {
    assert.ok(node(id).textContent.includes(String(value)), id);
  }
};
for (const id of ids) {
  assert.equal(node(id).attrs.min, '0');
  assert.equal(node(id).attrs.max, '100');
}
for (const [id, event, value] of [
  ['activity-slider', 'input', 69.99],
  ['t9-activity-slider', 'change', 70.01],
  ['activity-input', 'change', 0],
  ['t9-activity-input', 'input', 100],
  ['activity-slider', 'change', 60],
  ['t9-activity-slider', 'input', 80],
  ['activity-input', 'input', 75.5],
  ['t9-activity-input', 'change', 65.25],
]) {
  node(id).value = String(value);
  node(id).dispatch(event);
  expectThreshold(value);
}
node('activity-input').value = '-5';
node('activity-input').dispatch('change');
expectThreshold(0);
node('t9-activity-input').value = '105';
node('t9-activity-input').dispatch('input');
expectThreshold(100);
for (const invalid of ['', 'invalid', 'Infinity']) {
  node('activity-input').value = invalid;
  node('activity-input').dispatch('change');
  expectThreshold(100);
}
document.activeElement = node('activity-input');
node('activity-input').value = '70.00';
node('activity-input').dispatch('input');
expectThreshold(70);
assert.equal(node('activity-input').value, '70.00', 'Preserve the focused decimal editing state');
assert.equal(node('t9-activity-input').value, '70');
document.activeElement = null;
syncBetaGateUi();
assert.equal(node('activity-input').value, '70');
for (const resetId of ['btn-gate-reset', 't9-gate-reset']) {
  node('activity-slider').value = '22';
  node('activity-slider').dispatch('input');
  node(resetId).dispatch('click');
  expectThreshold(70);
}
node('dd-slider').value = '20';
node('dd-slider').dispatch('input');
activePanelScope = 'top9';
node('t9-activity-slider').value = '90';
node('t9-activity-slider').dispatch('change');
expectThreshold(90);
assert.equal(BETA_GATES.ddCap, 20);
assert.equal(BETA_GATES.maxVol, 22);
assert.equal(BETA_GATES.minR2, 0.05);
assert.equal(BETA_GATES.minCf, 0);
assert.equal(BETA_GATES.noLiq, true);
assert.equal(computeBetaRankedPool().top.length, 0);
assert.equal(visibleIds.size, 0);
assert.equal(JSON.stringify(PAYLOAD), originalPayload, 'UI filtering must not mutate source metrics or policy');
""")

    def test_activity_defaults_and_reset_follow_ranking_policy_including_zero(self) -> None:
        for threshold in [None, 82.5, 0.0]:
            with self.subTest(threshold=threshold):
                expected = 70.0 if threshold is None else threshold
                self._run_js("const expected = " + json.dumps(expected) + r""";
assert.equal(DEFAULT_BETA_GATES.minActivePct, expected);
assert.equal(BETA_GATES.minActivePct, expected);
for (const id of ['activity-slider', 'activity-input', 't9-activity-slider', 't9-activity-input']) {
  assert.equal(Number(node(id).value), expected, id);
}
node('t9-activity-input').value = '17';
node('t9-activity-input').dispatch('change');
node('t9-gate-reset').dispatch('click');
assert.equal(BETA_GATES.minActivePct, expected);
assert.equal(betaPassesGate(PAYLOAD.models[0]), expected <= 0);
""", models=[_model("beta_zero_activity", active_trading_pct=0.0)], threshold=threshold)


if __name__ == "__main__":
    unittest.main()
