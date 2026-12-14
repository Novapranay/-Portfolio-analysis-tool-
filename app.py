"""Streamlit dashboard. Reads a finished run from runs/<batch>/<case>/; every number
comes from an agent's output JSON (nothing is recomputed here, so the dashboard can
never disagree with the audited results).

    streamlit run app.py

Design direction, written before styling, following the unslop guide by Damir
Sokolovsky (@heydamir, https://github.com/heydamir/unslop, CC BY 4.0):

- Product:   tells an Indian household whether switching its savings is worth the
             tax, fees and lost bonuses, one case at a time.
- Character: frank, exact, unhurried.
- World:     a chartered accountant's ledger and a bank passbook: ruled columns,
             figures in ink, rupees in lakh and crore.
- Theme:     dark graphite (Pranay's choice): surfaces stay grey, the ink accent is lifted
             to a lighter blue so it keeps its contrast, the primary button is off-white.
- Moments:   the wealth fan (staying put in pencil grey, the recommendation in ink,
             the P10 at 80 that the decision rests on marked) and the strategy ranking.
- Signature: every key figure is a "stay → pick" pair, pencil to ink.

Theme values live in .streamlit/config.toml; the few custom pieces are below.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st
import yaml

from agents.common import PLAIN, PRETTY

ROOT = Path(__file__).parent
RUNS = ROOT / "runs"

st.set_page_config(page_title="Portfolio Transition Intelligence", layout="wide")

# ------------------------------------------------------------------ tokens (dark graphite ramp, one ink accent)
INK, INK_SOFT = "#7d9be6", "rgba(125,155,230,0.16)"
PENCIL, PENCIL_SOFT = "#8e8e94", "rgba(161,161,166,0.10)"
T1, T2, T3, LINE, GRID = "#ededed", "#a1a1a6", "#85858b", "rgba(237,237,237,0.08)", "#232326"
MARK, ZERO = "#3a3a3e", "#5a5a60"   # the age-80 rule and the zero line
MONO = "IBM Plex Mono, ui-monospace, monospace"
SANS = "IBM Plex Sans, system-ui, sans-serif"

CSS = """
<style>
:root{--bg:#141415;--card:#19191b;--raised:#232325;--deep:#0f0f10;--line:rgba(237,237,237,.08);--line2:rgba(237,237,237,.2);
--t1:#ededed;--t2:#a1a1a6;--t3:#85858b;--ink:#7d9be6;--ink-soft:rgba(125,155,230,.1);--pos:#4cc38a;--neg:#e5484d;
--warn:#e0a050;--bar:#4a4a50;--bar-dim:#2e2e32;
--mono:'IBM Plex Mono',ui-monospace,monospace;--ease:cubic-bezier(.22,1,.36,1)}
.block-container{padding:32px 32px 64px!important;max-width:1440px}
header[data-testid="stHeader"]{background:transparent}
section[data-testid="stSidebar"] .block-container,[data-testid="stSidebarContent"]{padding-top:8px}
[data-testid="stSidebarUserContent"]{padding:16px 16px 24px}
/* tabs: sentence case, ink underline only on the active one */
.stTabs [data-baseweb="tab-list"]{gap:24px;border-bottom:1px solid var(--line)}
.stTabs [data-baseweb="tab"]{height:40px;padding:0;color:var(--t2);background:transparent}
.stTabs [data-baseweb="tab"] p{font-size:14px}
.stTabs [aria-selected="true"]{color:var(--t1)}
.stTabs [data-baseweb="tab-highlight"]{background:var(--ink);height:2px}
.stTabs [data-baseweb="tab-border"]{display:none}
.stTabs [data-baseweb="tab-panel"]{padding-top:24px}
/* case list in the sidebar reads as navigation, not as a form */
[data-testid="stSidebar"] [role="radiogroup"]{gap:2px;width:100%;display:flex;flex-direction:column}
[data-testid="stSidebar"] [data-testid="stRadioOption"]{display:flex;align-items:center;width:100%;min-height:36px;
 padding:0 12px;margin:0;border-radius:8px;border:1px solid transparent;box-sizing:border-box;cursor:pointer;
 transition:background-color .15s var(--ease),border-color .15s var(--ease)}
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover{background:rgba(237,237,237,.04)}
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"]{background:var(--raised);
 border-color:var(--line);box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:not([data-testid]){display:none}
[data-testid="stSidebar"] [data-testid="stRadioOption"] p{font-size:14px;color:var(--t2);margin:0}
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p{color:var(--t1);font-weight:500}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p{font-size:12px;color:var(--t3);font-family:var(--mono)}
/* bordered containers are cards */
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"]){border-radius:12px}
div[data-testid="stVerticalBlockBorderWrapper"][style*="border"]{background:var(--card)}
/* markdown tables written by the agents (regime, commission) get the ledger look */
.stMarkdown table{border-collapse:collapse;font-size:14px;margin:4px 0 12px}
.stMarkdown th{font-weight:500;color:var(--t3);font-size:12px;text-align:left;border-bottom:1px solid var(--line);padding:8px 12px}
.stMarkdown td{border-bottom:1px solid var(--line);padding:8px 12px;font-variant-numeric:tabular-nums}
.stMarkdown table tr:last-child td{border-bottom:0}
code{font-size:.85em}
[data-testid="stBaseButton-primary"]{background:#ededed!important;border-color:#ededed!important;color:#141415!important;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}
[data-testid="stBaseButton-primary"] p{color:#141415!important;font-weight:500}
[data-testid="stBaseButton-primary"]:hover{background:#ffffff!important;border-color:#ffffff!important}
[data-testid="stSidebar"]{border-right:1px solid var(--line)}

/* ---------- custom pieces ---------- */
.p-head{margin:0 0 24px}
.p-meta{font-family:var(--mono);font-size:12px;color:var(--t3);margin:0 0 8px}
.p-title{font-size:30px;line-height:1.15;font-weight:500;color:var(--t1);margin:0}
.p-sub{font-size:15px;color:var(--t2);margin:8px 0 0}
.p-label{font-size:13px;color:var(--t2);margin:0 0 8px;line-height:20px}
.p-h{font-size:16px;font-weight:500;color:var(--t1);margin:0 0 4px}
.p-hsub{font-size:13px;color:var(--t3);margin:0 0 16px}
.p-verdict-name{font-size:24px;font-weight:500;color:var(--t1);line-height:1.2}
.p-verdict-note{font-size:14px;color:var(--t2);margin:8px 0 0;max-width:46rem}
.p-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:24px 0}
.p-stats.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.p-stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;min-height:132px}
.p-pair{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;font-variant-numeric:tabular-nums}
.p-pair .from{font-size:17px;color:var(--t3)}
.p-pair .arrow{font-size:15px;color:var(--t3)}
.p-pair .to{font-size:28px;line-height:1.1;font-weight:500;color:var(--t1)}
.p-chg{font-family:var(--mono);font-size:12px;color:var(--t3);margin:12px 0 0}
.p-chg b{font-weight:500;color:var(--t1)}
.p-list{margin:0!important;padding:0!important;list-style:none}
.p-list li{margin:0!important}
.p-list li{display:flex;gap:10px;font-size:14px;line-height:20px;color:var(--t2);padding:8px 0;border-top:1px solid var(--line)}
.p-list li:first-child{border-top:0;padding-top:0}
.dot{flex:0 0 8px;width:8px;height:8px;border-radius:50%;margin-top:6px;background:#5a5a60}
.dot.pos{background:var(--pos)}.dot.warn{background:var(--warn)}.dot.neg{background:var(--neg)}.dot.ink{background:var(--ink)}
.p-notice{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);border-radius:12px;background:var(--card);
 padding:12px 16px;font-size:14px;color:var(--t1);margin:0 0 16px}
.p-key{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--t2);margin:0 0 8px}
.p-key i{display:inline-block;width:16px;height:2px;vertical-align:middle;margin-right:8px;background:var(--ink)}
.p-key i.pencil{background:#8e8e94}
.p-key span.note{color:var(--t3);font-family:var(--mono);font-size:12px}
/* strategy ranking: a list with thin bars */
.p-rank{display:flex;flex-direction:column}
.p-rank .row{display:grid;grid-template-columns:minmax(300px,1.5fr) 2fr 200px;gap:16px;align-items:center;padding:12px 0;
 border-top:1px solid var(--line)}
.p-rank .row:first-child{border-top:0}
.p-rank .name{font-size:14px;color:var(--t1)}
.p-rank .name small{display:block;font-family:var(--mono);font-size:12px;color:var(--t3);margin-top:4px}
.p-rank .bar{height:6px;border-radius:3px;background:var(--raised)}
.p-rank .bar span{display:block;height:6px;border-radius:3px;background:var(--bar)}
.p-rank .row.pick .bar span{background:var(--ink)}
.p-rank .row.fail .bar span{background:var(--bar-dim)}
.p-rank .val{font-variant-numeric:tabular-nums;font-size:15px;text-align:right;color:var(--t1)}
.p-rank .row.pick .val{font-weight:500}
.fail-text{color:var(--neg)}
/* ledger: the cost waterfall */
.p-ledger{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 20px}
.p-ledger .r{display:grid;grid-template-columns:1fr 160px 140px;gap:16px;align-items:center;padding:10px 0;
 border-top:1px solid var(--line);font-size:14px;color:var(--t2)}
.p-ledger .r:first-child{border-top:0}
.p-ledger .r.total{color:var(--t1);font-weight:500;border-top:1px solid var(--line2)}
.p-ledger .amt{text-align:right;font-variant-numeric:tabular-nums;color:var(--t1)}
.p-ledger .bar{height:6px;border-radius:3px;background:var(--raised)}
.p-ledger .bar span{display:block;height:6px;border-radius:3px;background:var(--bar)}
/* tables */
.p-tablewrap{overflow:auto;border:1px solid var(--line);border-radius:12px;background:var(--card);margin:0 0 16px}
.p-table{border-collapse:collapse;width:100%;font-size:13px}
.p-table th{position:sticky;top:0;background:var(--raised);font-weight:500;color:var(--t2);text-align:left;
 padding:10px 12px;border-bottom:1px solid var(--line);white-space:nowrap}
.p-table td{padding:10px 12px;border-bottom:1px solid var(--line);color:var(--t1);vertical-align:top}
.p-table tr:last-child td{border-bottom:0}
.p-table .num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.p-table tr.hl td{background:var(--ink-soft)}
.p-table td.ink{color:var(--ink);font-weight:500}
.p-table td.nw{white-space:nowrap}
/* back-test pairs */
.p-bt{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;margin:0 0 16px}
.p-bt .rows{display:grid;grid-template-columns:48px 1fr 120px 150px;gap:8px 16px;align-items:center;margin-top:12px}
.p-bt .w{font-family:var(--mono);font-size:12px;color:var(--t3)}
.p-bt .bar{height:6px;border-radius:3px;background:var(--raised)}
.p-bt .bar span{display:block;height:6px;border-radius:3px;background:var(--ink)}
.p-bt .share{font-size:13px;color:var(--t1);text-align:right;font-variant-numeric:tabular-nums}
.p-bt .cagr{font-family:var(--mono);font-size:12px;color:var(--t3);text-align:right}
.p-facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px;background:var(--card);border:1px solid var(--line);
 border-radius:12px;padding:8px 20px;margin:0 0 16px}
.p-facts div{padding:12px 0;border-bottom:1px solid var(--line)}
.p-facts dt{font-size:12px;color:var(--t3);margin:0 0 4px}
.p-facts dd{font-size:14px;color:var(--t1);margin:0;font-variant-numeric:tabular-nums}
.p-side{font-size:13px;color:var(--t2)}
.p-side .brand{font-size:16px;font-weight:500;color:var(--t1);line-height:22px;margin:0 0 4px}
.p-side .tag{font-size:12px;color:var(--t3);margin:0 0 24px}
.p-side .status{display:flex;gap:8px;align-items:flex-start;color:var(--t1);font-size:13px;margin:8px 0 4px}
.p-side .status .dot{margin-top:6px}
.p-side .mono{font-family:var(--mono);font-size:12px;color:var(--t3);line-height:18px}
@media (max-width: 1100px){.p-stats{grid-template-columns:repeat(2,minmax(0,1fr))}
 .p-facts{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
"""


# ------------------------------------------------------------------ data helpers
def rj(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def lakh(x):
    if x is None:
        return "-"
    return f"₹{x / 1e7:,.2f} Cr" if abs(x) >= 1e7 else f"₹{x / 1e5:,.1f} L"


def inr(x):
    if x is None:
        return "-"
    n = f"{abs(int(round(x)))}"
    if len(n) > 3:   # Indian grouping: 12,34,567
        head, tail = n[:-3], n[-3:]
        n = ",".join([head[max(0, i - 2):i] for i in range(len(head), 0, -2)][::-1]) + "," + tail
    return ("-" if x < 0 else "") + "₹" + n


def pct(x, d=1):
    return "-" if x is None else f"{x * 100:.{d}f}%"


def years(m):
    return "-" if m is None else f"{m / 12:.1f} years"


e = html.escape


def plain(sid: str) -> str:
    """Strategy id -> short plain name."""
    return PLAIN.get(sid, sid.replace("_", " ")).split(" (")[0]


def plain_text(t: str) -> str:
    """Replace strategy ids inside a sentence with plain names."""
    t = re.sub(r"\b(" + "|".join(PLAIN) + r")\b",
               lambda m: "staying put" if m.group(1) == "stay" else plain(m.group(1)).lower(), t)
    return t[:1].upper() + t[1:]


@st.cache_data
def fund_names() -> dict:
    f = yaml.safe_load((ROOT / "products" / "funds.yaml").read_text(encoding="utf-8")) or {}
    f = f.get("funds", f)
    out = {}
    for k, v in f.items():
        if isinstance(v, dict) and v.get("name"):
            n = re.sub(r"\s*-\s*Growth$", "", v["name"])
            out[k] = re.sub(r"\s+-\s+", ", ", n).replace(", Direct", ", direct").replace(", Regular", ", regular")
    return out


def show(markup: str, where=st):
    where.html(markup)


def card_table(rows: list[dict], num: tuple = (), hl=None, max_h: int | None = None, ink_cells=None, where=st,
               nowrap: tuple = ()):
    """A table with the ledger look: muted header, right-aligned tabular numbers, hairline rows."""
    if not rows:
        return
    cols = list(rows[0])
    head = "".join(f'<th class="{"num" if c in num else ""}">{e(str(c))}</th>' for c in cols)
    body = []
    for i, r in enumerate(rows):
        tds = []
        for c in cols:
            cls = ("num " if c in num else "") + ("ink " if ink_cells and (i, c) in ink_cells else "") + \
                  ("nw" if c in nowrap else "")
            tds.append(f'<td class="{cls.strip()}">{e(str(r[c]))}</td>')
        body.append(f'<tr class="{"hl" if hl is not None and hl(r) else ""}">{"".join(tds)}</tr>')
    style = f' style="max-height:{max_h}px"' if max_h else ""
    show(f'<div class="p-tablewrap"{style}><table class="p-table"><thead><tr>{head}</tr></thead>'
         f'<tbody>{"".join(body)}</tbody></table></div>', where)


def heading(title: str, sub: str = "", where=st):
    show(f'<div class="p-h">{e(title)}</div>' + (f'<div class="p-hsub">{e(sub)}</div>' if sub else ""), where)


def axis_cfg(chart):
    return (chart.configure_view(strokeWidth=0)
            .configure_axis(labelFont=MONO, labelFontSize=12, labelColor=T3, titleFont=SANS, titleFontSize=12,
                            titleColor=T3, titleFontWeight=400, gridColor=GRID, domain=False, tickColor=GRID,
                            tickSize=4, labelPadding=8)
            .configure_legend(disable=True))


def fan_chart(ink_name: str, ink_fan: dict, grey_name: str, grey_fan: dict | None, mark_age: float | None):
    """Wealth fan: grey = the comparison (usually stay), ink = the recommendation. Band P10-P90, solid median,
    dashed P10, and a marker on each P10 at the objective age."""
    frames = []
    for name, f, role in ((grey_name, grey_fan, "grey"), (ink_name, ink_fan, "ink")):
        if f is None:
            continue
        frames.append(pd.DataFrame({"age": f["age"], "p10": [v / 1e7 for v in f["p10"]],
                                    "p50": [v / 1e7 for v in f["p50"]], "p90": [v / 1e7 for v in f["p90"]],
                                    "who": name, "role": role}))
    df = pd.concat(frames)
    top = float(df.p50.max()) * 1.5          # P90 runs off the top; the decision lives in the lower half
    clipped = bool(df.p90.max() > top)
    x = alt.X("age:Q", title="Age", scale=alt.Scale(nice=False, zero=False), axis=alt.Axis(tickCount=8, grid=False))
    y_axis = alt.Axis(title=None, format=",.1f", labelExpr="'₹' + datum.label + ' Cr'", tickCount=5)
    y_scale = alt.Scale(domain=[0, top], nice=False, clamp=False) if clipped else alt.Scale(zero=True)
    layers = []
    for role, col, soft, wide in (("grey", PENCIL, PENCIL_SOFT, 1.5), ("ink", INK, INK_SOFT, 2.25)):
        d = df[df.role == role]
        if d.empty:
            continue
        base = alt.Chart(d)
        layers += [
            base.mark_area(color=soft, opacity=1, clip=True).encode(x=x, y=alt.Y("p10:Q", axis=y_axis, scale=y_scale),
                                                                   y2="p90:Q"),
            base.mark_line(color=col, strokeWidth=wide, clip=True).encode(x=x, y=alt.Y("p50:Q", scale=y_scale)),
            base.mark_line(color=col, strokeWidth=1.25, strokeDash=[4, 3], clip=True).encode(
                x=x, y=alt.Y("p10:Q", scale=y_scale)),
        ]
    tip = [alt.Tooltip("who:N", title="Plan"), alt.Tooltip("age:Q", title="Age", format=".1f"),
           alt.Tooltip("p10:Q", title="P10, ₹ Cr", format=",.2f"), alt.Tooltip("p50:Q", title="Median, ₹ Cr", format=",.2f"),
           alt.Tooltip("p90:Q", title="P90, ₹ Cr", format=",.2f")]
    layers.append(alt.Chart(df).mark_rule(opacity=0).encode(x=x, tooltip=tip))
    if mark_age is not None:
        layers.append(alt.Chart(pd.DataFrame({"age": [mark_age]})).mark_rule(color=MARK, strokeWidth=1).encode(x=x))
        at = df.loc[(df.age - mark_age).abs() < 0.26].groupby("role").first().reset_index()
        at["lbl"] = at.p10.map(lambda v: lakh(v * 1e7))
        for role, col, dy in (("grey", PENCIL, 14), ("ink", INK, -12)):
            a = at[at.role == role]
            if a.empty:
                continue
            layers.append(alt.Chart(a).mark_point(filled=True, size=40, color=col, opacity=1).encode(x=x, y="p10:Q"))
            layers.append(alt.Chart(a).mark_text(align="right", dx=-8, dy=dy, font=MONO, fontSize=12, color=col)
                          .encode(x=x, y="p10:Q", text="lbl:N"))
    return axis_cfg(alt.layer(*layers).properties(height=320)), clipped


# ------------------------------------------------------------------ sidebar
st.html(CSS)
LABELS = {"p0": "P0 Pune investor, new regime", "p0_old": "P0 Pune investor, old regime", "a": "A Student, 19",
          "b_ops": "B Teacher, 43, old pension", "b_nps": "B Teacher, 43, NPS", "c": "C Real-estate entrepreneur, 36",
          "d": "D Retired entrepreneur, 60", "e": "E VC partner, 40"}
show('<div class="p-side"><div class="brand">Portfolio Transition Intelligence</div>'
     '<div class="tag">Should this household switch, what, and when. IITGN Finance Club capstone; an educational '
     'model, not investment advice</div></div>', st.sidebar)

batches = sorted([p for p in RUNS.glob("*") if p.is_dir()], key=lambda p: p.stat().st_mtime, reverse=True) \
    if RUNS.exists() else []
if not batches:
    st.info("No runs yet. In a terminal: `python run.py --all`, or `python run.py --persona p0 --quick` for a fast one")
    st.stop()
latest = (RUNS / "LATEST").read_text().strip() if (RUNS / "LATEST").exists() else batches[0].name
names = [b.name for b in batches]
batch = st.sidebar.selectbox("Run", names, index=names.index(latest) if latest in names else 0)
bdir = RUNS / batch
found = [p.name for p in bdir.iterdir() if p.is_dir()]
cases = [c for c in LABELS if c in found] + sorted(c for c in found if c not in LABELS)
want = st.query_params.get("case")
case = st.sidebar.radio("Cases", cases, index=cases.index(want) if want in cases else 0,
                        format_func=lambda c: LABELS.get(c, c))
d = bdir / case
a1, a5, a6, a7 = rj(d / "a1_intake.output.json"), rj(d / "a5_cost_engine.output.json"), \
    rj(d / "a6_back_tester.output.json"), rj(d / "a7_monte_carlo.output.json")
a8, a9, a10 = rj(d / "a8_persona_and_strategy.output.json"), rj(d / "a9_recommender.output.json"), \
    rj(d / "a10_auditor.output.json")
addons, man = rj(d / "addons.output.json"), rj(d / "run_manifest.json")
persona = a1["persona"]
card = a9["card"]
pick = a9["pick"]
FN = fund_names()
HN = {h["id"]: h["name"] for h in a1["holdings"]}


def hname(i: str) -> str:
    return HN.get(i) or FN.get(i) or FN.get(i.removeprefix("pi_")) or i


_IDS = sorted(set(HN) | set(FN), key=len, reverse=True)
_ID_RE = re.compile(r"\b(?:pi_)?(" + "|".join(map(re.escape, _IDS)) + r")\b") if _IDS else None


def names_in(t: str) -> str:
    """Holding ids and fund keys inside agent text -> readable names."""
    t = str(t).replace(" -> ", " → ").replace("->", "→")
    return _ID_RE.sub(lambda m: hname(m.group(1)), t) if _ID_RE else t


nw = len(a10["warnings"])
show(f'<div class="p-side" style="margin-top:24px">'
     f'<div class="status"><span class="dot {"pos" if a10["passed"] else "neg"}"></span>'
     f'<span>Audit {"passed" if a10["passed"] else "failed"}</span></div>'
     f'<div class="mono">{a10["checks_run"]} checks · {nw} warning{"s" if nw != 1 else ""}<br>'
     f'{e(man["rulebook"].removesuffix(".yaml").replace("tax_", "Tax rules "))} · {man["paths"]:,} paths · '
     f'seed {man["seed"]}</div></div>', st.sidebar)

# ------------------------------------------------------------------ page header
show(f'<div class="p-head"><div class="p-meta">{e(batch)} / {e(case)} · valued {e(str(a1["as_of"]))}</div>'
     f'<h1 class="p-title">{e(persona["name"])}</h1><p class="p-sub">{e(persona["short"])}</p></div>')
if not a10["passed"]:
    show(f'<div class="p-notice"><span class="dot neg"></span><span>Audit failed: {len(a10["failures"])} checks did not '
         f'pass. Read the Audit tab before using any number</span></div>')

tabs = st.tabs(["Recommendation", "Inputs", "Costs", "Back-test", "Retirement", "Strategies", "Add-ons", "Audit",
                "Thinking logs"])

# ------------------------------------------------------------------ Recommendation
with tabs[0]:
    s, p = card["stay"], card[pick]
    rival = a9.get("rival")
    comp = "stay" if pick != "stay" else (rival if rival in card else None)
    c = card[comp] if comp else None
    left, right = st.columns([3, 1], vertical_alignment="bottom")
    show(f'<div class="p-label">Recommendation</div><div class="p-verdict-name">{e(plain(pick))}</div>'
         f'<p class="p-verdict-note">{e(names_in(p["note"]))}</p>', left)
    if (d / "proposal.pdf").exists():
        right.download_button("Download the client proposal", (d / "proposal.pdf").read_bytes(),
                              file_name=f"proposal_{case}.pdf", mime="application/pdf", type="primary",
                              width="stretch")

    age = p["objective_age"]

    def pair(a_, b_, fmt):
        if a_ is None or fmt(a_) == fmt(b_):
            return f'<div class="p-pair"><span class="to">{e(fmt(b_))}</span></div>'
        return (f'<div class="p-pair"><span class="from">{e(fmt(a_))}</span><span class="arrow">→</span>'
                f'<span class="to">{e(fmt(b_))}</span></div>')

    if pick != "stay":
        rel = (p["objective"] - s["objective"]) / abs(s["objective"]) if s["objective"] else None
        w_chg = f'<b>{"+" if rel >= 0 else ""}{rel * 100:.1f}%</b> vs staying as you are' if rel is not None else ""
        r_pts = (p["ruin_prob"] - s["ruin_prob"]) * 100
        r_chg = f'<b>{abs(r_pts):.1f} points {"lower" if r_pts < 0 else "higher"}</b> vs staying' if abs(r_pts) >= 0.05 \
            else "same as staying"
        w_pair, r_pair = pair(s["objective"], p["objective"], lakh), pair(s["ruin_prob"], p["ruin_prob"], pct)
    else:
        w_pair, r_pair = pair(None, p["objective"], lakh), pair(None, p["ruin_prob"], pct)
        w_chg = (f'best switch: <b>{lakh(c["objective"])}</b>' if c else "nothing beats it")
        r_chg = (f'best switch: <b>{pct(c["ruin_prob"])}</b>' if c else "")
    be = p.get("break_even_months_vs_stay")
    be_txt = "-" if pick == "stay" else (years(be) if be is not None else "never")
    show(f'''<div class="p-stats">
      <div class="p-stat"><div class="p-label">Wealth at {age:g}, weak markets (P10)</div>{w_pair}
        <div class="p-chg">{w_chg}</div></div>
      <div class="p-stat"><div class="p-label">Chance of running out by 90</div>{r_pair}
        <div class="p-chg">{r_chg}</div></div>
      <div class="p-stat"><div class="p-label">Tax paid today</div>{pair(None, p["tax_today"], inr)}
        <div class="p-chg">cash cost today <b>{inr(p["cash_cost_today"])}</b></div></div>
      <div class="p-stat"><div class="p-label">Break-even vs staying</div>
        <div class="p-pair"><span class="to">{e(be_txt)}</span></div>
        <div class="p-chg">{"nothing to win back" if pick == "stay" else "after tax on both sides"}</div></div></div>''')

    if a9.get("sustainable_spending"):
        show(f'<div class="p-notice"><span class="dot neg"></span><span>No strategy keeps the chance of running out '
             f'within the limit. Spending about <b>{inr(a9["sustainable_spending"])}</b> a year (today\'s rupees) '
             f'would; the plan assumes {inr(persona["retirement_spending_today"])}. No product switch closes that '
             f'gap</span></div>')

    main, side = st.columns([2, 1], gap="large")
    with main.container(border=True):
        heading("Financial wealth over life, after exit tax", "Today's rupees, 20,000 simulated futures per plan"
                if man["paths"] == 20000 else f"Today's rupees, {man['paths']:,} simulated futures per plan")
        grey = plain(comp) if comp else ""
        ch, clipped = fan_chart(plain(pick), p["fan"], grey, c["fan"] if c else None, age)
        show(f'<div class="p-key"><span><i></i>{e(plain(pick))}</span>' +
             (f'<span><i class="pencil"></i>{e(grey)}</span>' if comp else "") +
             f'<span class="note">band P10 to P90{" (runs off the top)" if clipped else ""} · solid median · '
             f'dashed P10</span></div>')
        st.altair_chart(ch, width="stretch")
    with side.container(border=True):
        heading("Why this pick")
        show('<ul class="p-list">' + "".join(f'<li><span class="dot"></span><span>{e(plain_text(w))}</span></li>'
                                              for w in a9["why"]) + "</ul>")
    with side.container(border=True):
        heading("What could change the answer")
        items = []
        th = a9.get("thresholds") or {}
        if a9["flips"]:
            items.append(("warn", "Changes under " + "; ".join(PRETTY.get(f, f) for f in a9["flips"])))
        else:
            items.append(("pos", "Holds under every sensitivity tested: equity ±2%, inflation ±1%, active-fund alpha "
                                 "±1%, retirement ±3 years, LTCG 15%, slab +5 points, a new seed"))
        if a9.get("near_ties"):
            items.append(("", "Close call, within the 2% tie band, under " +
                          "; ".join(PRETTY.get(f, f) for f in a9["near_ties"])))
        if th.get("alpha") is not None:
            items.append(("", f"If the active fund beats the index by more than {pct(th['alpha'], 2)} a year before "
                              f"fees, staying put wins"))
        if th.get("alpha_keep_manager") is not None:
            items.append(("", f"Above {pct(th['alpha_keep_manager'], 2)} a year, keep the same fund in its direct "
                              f"plan instead of moving to the index"))
        if th.get("equity_shift") is not None:
            items.append(("", f"The pick changes if equity returns are {pct(abs(th['equity_shift']), 2)} a year "
                              f"{'lower' if th['equity_shift'] < 0 else 'higher'} than assumed"))
        show('<ul class="p-list">' + "".join(f'<li><span class="dot {k}"></span><span>{e(t)}</span></li>'
                                              for k, t in items) + "</ul>")

# ------------------------------------------------------------------ Inputs
with tabs[1]:
    heading("Holdings", f"{len(a1['holdings'])} holdings worth {inr(a1['total_value'])} in all")
    KIND = {"fd": "fixed deposit", "epf": "EPF", "ppf": "PPF", "nps": "NPS", "gold_physical": "physical gold"}
    card_table([{"Holding": h["name"], "Type": KIND.get(h["product_type"], h["product_type"].replace("_", " ")),
                 "Value": inr(h["value"]), "Advisor proposes": h["proposal"]["action"].replace("_", " "),
                 "Into": ", ".join(FN.get(t["fund_key"], t["fund_key"]) for t in h["proposal"]["targets"]) or "-",
                 "Locked": "yes" if h["locked"] else ""} for h in a1["holdings"]], num=("Value",))
    heading("Household")
    inc = persona.get("income") or {}
    risk = persona.get("risk") or {}
    facts = [("Age", f"{persona['age']:g}"), ("City", persona.get("city", "-")),
             ("Work", persona.get("occupation", "-")), ("Tax regime", persona.get("regime", "-")),
             ("Income a year", inr(sum(v for v in inc.values() if isinstance(v, (int, float))))),
             ("Expenses a year", inr(persona.get("expenses_annual"))),
             ("Saves a month", inr(persona.get("monthly_saving"))),
             ("Retires at", f"{persona['retirement_age']:g}"),
             ("Plans to live to", f"{persona['life_expectancy']:g}"),
             ("Spending in retirement", inr(persona.get("retirement_spending_today")) + " a year, today's ₹"),
             ("Risk of running out allowed", pct(risk.get("ruin_limit"), 0)),
             ("Liquid reserve wanted", f"{risk.get('liquidity_months', 0):g} months")]
    show('<dl class="p-facts">' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(str(v))}</dd></div>" for k, v in facts) + "</dl>")
    if persona.get("advisor_note"):
        show(f'<div class="p-notice"><span class="dot"></span><span><b>The advisor\'s proposal.</b> '
             f'{e(persona["advisor_note"])}</span></div>')
    with st.expander("All persona fields"):
        st.json({k: v for k, v in persona.items() if k != "notes"}, expanded=False)

# ------------------------------------------------------------------ Costs
with tabs[2]:
    if a5["holding_ids"]:
        wf = a5["waterfall"]
        gross = wf[0][1]
        cost = -sum(v for _, v in wf[1:-1])
        show(f'''<div class="p-stats three" style="margin-top:0">
          <div class="p-stat"><div class="p-label">Cost of the advisor's switch today</div>
            <div class="p-pair"><span class="to">{inr(cost)}</span></div>
            <div class="p-chg"><b>{pct(cost / gross if gross else None)}</b> of {inr(gross)} switched</div></div>
          <div class="p-stat"><div class="p-label">Break-even, the naive way</div>
            <div class="p-pair"><span class="to">{f"{a5['naive_break_even_years']:.1f} years" if a5["naive_break_even_years"] else "never"}</span></div>
            <div class="p-chg">one-time cost ÷ yearly fee saving</div></div>
          <div class="p-stat"><div class="p-label">Break-even, after all taxes</div>
            <div class="p-pair"><span class="to">{years(a5["liquidation_break_even_months"]) if a5["liquidation_break_even_months"] is not None else "not within 30 years"}</span></div>
            <div class="p-chg">the stayer pays most of the same tax later</div></div></div>''')
        heading("Where the money goes", "The advisor's full switch, at today's prices")
        mx = max((abs(v) for _, v in wf[1:-1]), default=1) or 1
        rows = []
        for i, (lab, v) in enumerate(wf):
            total = i in (0, len(wf) - 1)
            bar = "" if total else f'<div class="bar"><span style="width:{abs(v) / mx * 100:.1f}%"></span></div>'
            lab = lab.replace("Net invested in PI", "Net invested in the new holdings")
            rows.append(f'<div class="r{" total" if total else ""}"><span>{e(lab)}</span>{bar or "<span></span>"}'
                        f'<span class="amt">{inr(v)}</span></div>')
        show('<div class="p-ledger">' + "".join(rows) + "</div>")
        st.write("")
        heading("Holding by holding", "Switch minus stay, if you cashed out in that year, after every tax on both sides")
        per = a5["per_holding"]
        card_table([{"Holding": hname(h), "Break-even": years(v["break_even_months"]) if v["break_even_months"]
                     else "never", "Switch minus stay at the decision horizon": inr(v["advantage_at_decision"]),
                     "Verdict": "switch" if v["switch_worth_it"] else "keep"} for h, v in per.items()],
                   num=("Switch minus stay at the decision horizon",))
        lines = []
        for h, v in per.items():
            for t, (a_, b_) in enumerate(zip(v["stay_path"], v["switch_path"])):
                lines.append({"year": t, "gap": (b_ - a_) / 1e5, "holding": hname(h)})
        if lines:
            ld = pd.DataFrame(lines)
            hs = list(dict.fromkeys(ld.holding))
            pal = [INK, "#e0a050", "#4fb8a8", PENCIL, "#c9b28a", "#d4d4d8"][:len(hs)]
            ch = alt.layer(
                alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(color=ZERO, strokeWidth=1).encode(y="y:Q"),
                alt.Chart(ld).mark_line(strokeWidth=2).encode(
                    x=alt.X("year:Q", title="Years from today", axis=alt.Axis(grid=False, tickCount=10)),
                    y=alt.Y("gap:Q", title=None, axis=alt.Axis(labelExpr="'₹' + datum.label + ' L'", tickCount=5)),
                    color=alt.Color("holding:N", scale=alt.Scale(domain=hs, range=pal)),
                    tooltip=[alt.Tooltip("holding:N", title="Holding"), alt.Tooltip("year:Q", title="Year"),
                             alt.Tooltip("gap:Q", title="Switch minus stay, ₹ L", format=",.2f")])).properties(height=280)
            with st.container(border=True):
                show('<div class="p-key">' + "".join(f'<span><i style="background:{c_}"></i>{e(h)}</span>'
                                                      for h, c_ in zip(hs, pal)) +
                     '<span class="note">above the line: the switch is ahead</span></div>')
                st.altair_chart(axis_cfg(ch), width="stretch")
        sr = a5["sale_rows"]
        if sr:
            heading("Sales, one row per lot", f"{len(sr)} lots")
            card_table([{"Event": r.get("event_id", ""), "Bought": r.get("buy_date", ""),
                         "Days held": r.get("holding_days", ""), "Tax type": r.get("classification", ""),
                         "Sale value": inr(r.get("sale_value")), "Cost": inr(r.get("cost_of_acquisition")),
                         "Gain": inr(r.get("gain")), "Exemption used": inr(r.get("exemption_used")),
                         "Tax": inr(r.get("tax"))} for r in sr], nowrap=("Bought",),
                       num=("Days held", "Sale value", "Cost", "Gain", "Exemption used", "Tax"), max_h=420)
    else:
        show('<div class="p-notice"><span class="dot"></span><span>Nothing to switch for this case</span></div>')

# ------------------------------------------------------------------ Back-test
with tabs[3]:
    heading("Rolling back-test on real NAVs", "Every start month, net of costs: how often did the proposed fund beat "
                                              "the one held? Synthetic history, where used, is shown in the table")
    rows = []
    for hid, pr in a6["pairs"].items():
        ws = [(w, s_) for w, s_ in pr["windows"].items() if s_]
        if not ws:
            continue
        inner = "".join(
            f'<span class="w">{e(w)}y</span><div class="bar"><span style="width:{s_["switch_won_share"] * 100:.1f}%">'
            f'</span></div><span class="share">{pct(s_["switch_won_share"], 0)} of {s_["n_windows"]}</span>'
            f'<span class="cagr">{pct(s_["median_cagr_ci"])} → {pct(s_["median_cagr_pi"])}</span>' for w, s_ in ws)
        show(f'<div class="p-bt"><div class="p-h">{e(hname(hid))} → {e(names_in(pr["pi"]).replace(" 100%", ""))}</div>'
             f'<div class="p-hsub" style="margin:0">Share of windows the switch won · median yearly return, held → '
             f'proposed</div><div class="rows">{inner}</div></div>')
        for w, s_ in ws:
            rows.append({"Holding": hname(hid), "Window": f"{w}y", "Windows": s_["n_windows"],
                         "Median return, held": pct(s_["median_cagr_ci"]),
                         "Median return, proposed": pct(s_["median_cagr_pi"]),
                         "Switch won": pct(s_["switch_won_share"], 0), "Median advantage": pct(s_["median_advantage"]),
                         "Synthetic share": pct(s_["synthetic_share"], 0)})
    if rows:
        card_table(rows, num=("Windows", "Median return, held", "Median return, proposed", "Switch won",
                              "Median advantage", "Synthetic share"))
    else:
        show('<div class="p-notice"><span class="dot"></span><span>No market-traded holding to back-test for this '
             'case</span></div>')

# ------------------------------------------------------------------ Retirement
with tabs[4]:
    heading("Real after-tax financial wealth, today's rupees", "P10 is a bad decade, P50 the middle outcome")
    ages = list(next(iter(card.values()))["ages"])
    rows = []
    for n, c_ in card.items():
        r = {"Plan": plain(n)}
        for a_ in ages:
            r[f"P10 at {float(a_):g}"] = lakh(c_["ages"][a_]["p10"])
            r[f"P50 at {float(a_):g}"] = lakh(c_["ages"][a_]["p50"])
        r["Running out by 90"] = pct(c_["ruin_prob"])
        rows.append(r)
    card_table(rows, num=tuple(k for k in rows[0] if k != "Plan"), hl=lambda r: r["Plan"] == plain(pick))
    choice = st.selectbox("Plan to compare with staying as you are", list(card), index=list(card).index(pick),
                          format_func=plain)
    with st.container(border=True):
        heading(f"{plain(choice)} vs staying as you are", f"{a7['paths']:,} paths, joint 12-month block bootstrap of "
                f"{a7['history']['start']} to {a7['history']['end']} returns, shifted to the return assumptions in "
                f"settings.yaml")
        ch, clipped = fan_chart(plain(choice), card[choice]["fan"], "Stay as you are",
                                None if choice == "stay" else card["stay"]["fan"], card[choice]["objective_age"])
        show(f'<div class="p-key"><span><i></i>{e(plain(choice))}</span>' +
             ('' if choice == "stay" else '<span><i class="pencil"></i>Stay as you are</span>') +
             f'<span class="note">band P10 to P90{" (runs off the top)" if clipped else ""} · solid median · '
             f'dashed P10</span></div>')
        st.altair_chart(ch, width="stretch")

# ------------------------------------------------------------------ Strategies
with tabs[5]:
    heading(f"Every plan, ranked by wealth at {card[pick]['objective_age']:g} in a bad decade",
            "The pick also has to pass three gates: chance of running out, liquid reserve, life cover")
    ranked = sorted(card.items(), key=lambda kv: kv[1]["objective"], reverse=True)
    top = max(1.0, max(c_["objective"] for _, c_ in ranked))
    out = []
    for n, c_ in ranked:
        fails = [g.replace("_", " ") for g in ("ruin", "liquidity", "life_cover") if not c_["gates"][g]]
        ci = c_.get("objective_ci95")
        meta = (f"running out {pct(c_['ruin_prob'])} · {c_['liquidity_months']:.1f} months liquid · tax today "
                f"{inr(c_['tax_today'])}")
        fail = f' · <span class="fail-text">fails {", ".join(fails)}</span>' if fails else ""
        cls = "pick" if n == pick else ("fail" if fails else "")
        out.append(f'<div class="row {cls}"><div class="name">{e(plain(n))}{" · the pick" if n == pick else ""}'
                   f'<small>{e(meta)}{fail}</small></div>'
                   f'<div class="bar"><span style="width:{max(0, c_["objective"]) / top * 100:.1f}%"></span></div>'
                   f'<div class="val">{lakh(c_["objective"])}'
                   f'{f"<small style=\'display:block;font-family:var(--mono);font-size:12px;color:var(--t3);white-space:nowrap;margin-top:4px\'>{lakh(ci[0])} to {lakh(ci[1])}</small>" if ci else ""}'
                   f'</div></div>')
    with st.container(border=True):
        show('<div class="p-rank">' + "".join(out) + "</div>")
    st.write("")
    heading("Details")
    card_table([{"Plan": plain(n), "Wealth at 80, P10": lakh(c_["objective"]), "Running out": pct(c_["ruin_prob"]),
                 "Months liquid": f"{c_['liquidity_months']:.1f}", "Life cover after": lakh(c_["cover_after"]),
                 "Tax today": inr(c_["tax_today"]),
                 "Gates": "pass" if c_["gates"]["all"] else
                 "fails " + ", ".join(k.replace("_", " ") for k in ("ruin", "liquidity", "life_cover")
                                      if not c_["gates"][k]),
                 "What it does": names_in(c_["note"])} for n, c_ in card.items()],
               num=("Wealth at 80, P10", "Running out", "Months liquid", "Life cover after", "Tax today"),
               hl=lambda r: r["Plan"] == plain(pick))
    heading("Sensitivity", "Wealth at 80 (P10) for each plan when one assumption moves; the pick under that change "
                           "is in ink")
    names_ = list(card)
    srows, inks = [], set()
    for i, (k, v) in enumerate(a9["sensitivity"].items()):
        r = {"Change": PRETTY.get(k, k), "Advice": {"same": "same", "flip": "changes", "near_tie": "close call"}
             .get(v.get("kind"), v.get("kind", ""))}
        for n in names_:
            r[plain(n)] = lakh(v["objectives"].get(n))
            if n == v["pick"]:
                inks.add((i, plain(n)))
        srows.append(r)
    card_table(srows, num=tuple(plain(n) for n in names_), ink_cells=inks)

# ------------------------------------------------------------------ Add-ons
with tabs[6]:
    heading("1. Tax-smart exit calendar", "When each piece moves, and why that date")
    cal = a8.get("calendar") or []
    if cal:
        card_table([{"Date": r.get("date", ""), "Financial year": r.get("fy", ""), "Holding": hname(r.get("holding", "")),
                     "What": names_in(r.get("what", "")), "Value": inr(r.get("value")), "Gain": inr(r.get("gain")),
                     "Tax": inr(r.get("tax")), "Why then": names_in(r.get("why", ""))} for r in cal],
                   num=("Value", "Gain", "Tax"), max_h=420, nowrap=("Date",))
        show(f'<div class="p-notice"><span class="dot ink"></span><span>Tax on the calendar <b>{inr(a8["calendar_tax"])}'
             f'</b> vs <b>{inr(a8["all_today_tax"])}</b> to sell the same lots today, at today\'s prices</span></div>')
    else:
        show('<div class="p-notice"><span class="dot"></span><span>Nothing passes the selective test, so there is no '
             'calendar</span></div>')
    heading("2. Old vs new regime")
    rc = addons.get("regime_compare")
    if rc:
        st.markdown(names_in(rc["table"]))
        show('<ul class="p-list">' + "".join(f'<li><span class="dot"></span><span>{e(n)}</span></li>'
                                              for n in map(names_in, rc["notes"])) + "</ul>")
    else:
        show('<div class="p-notice"><span class="dot"></span><span>Not run for this case</span></div>')
    heading("3. Advisor commission meter", "What the person selling the switch earns, before and after")
    cm = addons["commission_meter"]
    st.markdown(names_in(cm["table"]))
    show('<ul class="p-list">' + "".join(f'<li><span class="dot"></span><span>{e(n)}</span></li>'
                                          for n in map(names_in, cm["notes"])) + "</ul>")
    st.write("")
    heading("4. Client proposal", "One page, in plain words")
    if (d / "proposal.png").exists():
        st.image(str(d / "proposal.png"), width=600)
    if (d / "proposal.pdf").exists():
        st.download_button("Download proposal.pdf", (d / "proposal.pdf").read_bytes(), file_name=f"proposal_{case}.pdf",
                           key="dl2")

# ------------------------------------------------------------------ Audit
with tabs[7]:
    ok = a10["passed"]
    show(f'<div class="p-notice"><span class="dot {"pos" if ok else "neg"}"></span><span>Audit '
         f'{"passed" if ok else "failed"}: {a10["checks_run"]} checks, {len(a10["failures"])} failed, {nw} '
         f'warning{"s" if nw != 1 else ""}</span></div>')

    def audit_rows(items):
        return [{"Check": w.get("check", ""), "Expected": w.get("expected", ""), "Got": w.get("got", ""),
                 "Agent": w.get("agent", ""), "Field": w.get("field", "")} for w in items]
    if a10["failures"]:
        heading("Failed checks")
        card_table(audit_rows(a10["failures"]))
    if a10["warnings"]:
        heading("Warnings")
        card_table(audit_rows(a10["warnings"]))
    heading("Tax rules used and not yet checked against the Act's text")
    show(f'<p class="p-sub" style="margin:0 0 16px">{e(", ".join(a10["rules_unverified"]) or "none")}</p>')
    with st.expander("Run manifest: data versions, settings, seed"):
        st.json(man, expanded=False)

# ------------------------------------------------------------------ Thinking logs
with tabs[8]:
    logs = sorted(d.glob("*.thinking.md"), key=lambda q: (int(re.match(r"a(\d+)", q.name).group(1))
                                                         if re.match(r"a(\d+)", q.name) else 99, q.name))
    which = st.selectbox("Agent", [q.name for q in logs],
                         format_func=lambda n: n.removesuffix(".thinking.md").replace("_", " ").capitalize())
    with st.container(border=True):
        st.markdown((d / which).read_text(encoding="utf-8"))
