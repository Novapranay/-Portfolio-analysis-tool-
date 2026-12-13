"""Streamlit front end. Reads a finished run from runs/<batch>/<case>/ ;
every number shown comes from an agent's output JSON (nothing is recomputed
here, so the app can never disagree with the audited results).

    streamlit run app.py
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
RUNS = ROOT / "runs"

st.set_page_config(page_title="Portfolio Transition Intelligence", layout="wide")


def rj(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def lakh(x):
    if x is None:
        return "-"
    return f"₹{x / 1e7:,.2f} Cr" if abs(x) >= 1e7 else f"₹{x / 1e5:,.1f} L"


def inr(x):
    if x is None:
        return "-"
    s = f"{abs(x):,.0f}"
    # Indian grouping
    n = f"{abs(int(round(x)))}"
    if len(n) > 3:
        head, tail = n[:-3], n[-3:]
        head = ",".join([head[max(0, i - 2):i] for i in range(len(head), 0, -2)][::-1])
        s = f"{head},{tail}"
    return ("-" if x < 0 else "") + "₹" + s


def pct(x, d=1):
    return "-" if x is None else f"{x * 100:.{d}f}%"


# ------------------------------------------------------------------ sidebar
st.sidebar.title("Portfolio Transition Intelligence")
st.sidebar.caption("IITGN Finance Club capstone. Educational model, not investment advice.")
batches = sorted([p for p in RUNS.glob("*") if p.is_dir()], key=lambda p: p.stat().st_mtime, reverse=True) \
    if RUNS.exists() else []
if not batches:
    st.info("No runs yet. In a terminal: `python run.py --all` (or `python run.py --persona p0 --quick`).")
    st.stop()
latest = (RUNS / "LATEST").read_text().strip() if (RUNS / "LATEST").exists() else batches[0].name
names = [b.name for b in batches]
batch = st.sidebar.selectbox("Run batch", names, index=names.index(latest) if latest in names else 0)
bdir = RUNS / batch
cases = sorted([p.name for p in bdir.iterdir() if p.is_dir()])
labels = {"p0": "P0 Pune investor (new regime)", "p0_old": "P0 Pune investor (old regime)", "a": "A Student, 19",
          "b_ops": "B Teacher, 43 (OPS, likely)", "b_nps": "B Teacher, 43 (NPS, comparison)",
          "c": "C Real-estate entrepreneur, 36", "d": "D Retired entrepreneur, 60", "e": "E VC partner, 40"}
case = st.sidebar.radio("Persona / case", cases, format_func=lambda c: labels.get(c, c))
d = bdir / case
a1, a5, a6, a7 = rj(d / "a1_intake.output.json"), rj(d / "a5_cost_engine.output.json"), \
    rj(d / "a6_back_tester.output.json"), rj(d / "a7_monte_carlo.output.json")
a8, a9, a10 = rj(d / "a8_persona_and_strategy.output.json"), rj(d / "a9_recommender.output.json"), \
    rj(d / "a10_auditor.output.json")
addons, man = rj(d / "addons.output.json"), rj(d / "run_manifest.json")
persona = a1["persona"]
card = a9["card"]
pick = a9["pick"]

if not a10["passed"]:
    st.error(f"AUDIT FAILED: {len(a10['failures'])} checks failed. See the Audit tab before using any number.")
st.sidebar.markdown(f"**Audit:** {'✅ passed' if a10['passed'] else '❌ failed'} "
                    f"({a10['checks_run']} checks, {len(a10['warnings'])} warnings)")
st.sidebar.caption(f"Rulebook {man['rulebook']} v{man['rulebook_version']} · {man['paths']:,} paths · seed {man['seed']}")

tabs = st.tabs(["Recommendation", "Inputs", "Costs", "Back-test", "Retirement", "Strategies", "Add-ons", "Audit",
                "Thinking logs"])

# ------------------------------------------------------------------ Recommendation
with tabs[0]:
    st.header(f"{persona['name']}")
    st.caption(persona["short"])
    st.subheader(f"Recommendation: {pick.replace('_', ' ')}")
    for w in a9["why"]:
        st.markdown(f"- {w}")
    s, p = card["stay"], card[pick]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(f"P10 wealth at {p['objective_age']:g} (today's ₹)", lakh(p["objective"]),
              delta=lakh(p["objective"] - s["objective"]) + " vs stay")
    c2.metric("Chance of running out by 90", pct(p["ruin_prob"]), delta=pct(p["ruin_prob"] - s["ruin_prob"]),
              delta_color="inverse")
    c3.metric("Tax paid today", inr(p["tax_today"]))
    be = p.get("break_even_months_vs_stay")
    c4.metric("Break-even vs stay", f"{be / 12:.1f} y" if be is not None else ("-" if pick == "stay" else "never"))
    if (d / "figures" / "fan.png").exists():
        st.image(str(d / "figures" / "fan.png"))
    if a9["flips"]:
        st.warning(f"The answer changes under: {', '.join(a9['flips'])}.")
    else:
        st.success("The pick holds under every sensitivity tested.")
    if a9.get("sustainable_spending"):
        st.error(f"No strategy keeps the chance of running out within the limit. Spending of about "
                 f"{inr(a9['sustainable_spending'])} a year (today's rupees) would; the plan assumes "
                 f"{inr(persona['retirement_spending_today'])}.")
    TH = {"alpha": "active-fund alpha (before fees) at which staying beats the pick",
          "equity_shift": "shift in the equity return assumption",
          "alpha_keep_manager": "alpha (before fees) at which keeping the same funds in direct plans beats the index"}
    for k, v in (a9.get("thresholds") or {}).items():
        st.markdown(f"- Flip point, {TH.get(k, k)}: **{pct(v, 2) if v is not None else 'none in the tested range'}**")
    if (d / "proposal.pdf").exists():
        st.download_button("Download the one-page client proposal (PDF)", (d / "proposal.pdf").read_bytes(),
                           file_name=f"proposal_{case}.pdf", mime="application/pdf")

# ------------------------------------------------------------------ Inputs
with tabs[1]:
    st.subheader("Holdings")
    rows = [{"id": h["id"], "name": h["name"], "type": h["product_type"], "value": h["value"],
             "locked": h["locked"], "proposal": h["proposal"]["action"],
             "to": ", ".join(t["fund_key"] for t in h["proposal"]["targets"])} for h in a1["holdings"]]
    st.dataframe(pd.DataFrame(rows), width="stretch")
    st.metric("Total", inr(a1["total_value"]))
    st.subheader("Persona")
    st.json({k: v for k, v in persona.items() if k not in ("notes",)}, expanded=False)

# ------------------------------------------------------------------ Costs
with tabs[2]:
    st.subheader("The advisor's switch: cash costs today")
    if a5["holding_ids"]:
        st.dataframe(pd.DataFrame([{"step": a, "amount": inr(v)} for a, v in a5["waterfall"]]), hide_index=True)
        if (d / "figures" / "waterfall.png").exists():
            st.image(str(d / "figures" / "waterfall.png"))
        st.markdown(f"**Naive break-even:** {a5['naive_break_even_years']:.1f} years" if a5["naive_break_even_years"]
                    else "**Naive break-even:** never")
        st.markdown(f"**Liquidation basis:** {a5['liquidation_break_even_months'] / 12:.1f} years"
                    if a5["liquidation_break_even_months"] is not None else "**Liquidation basis:** not within 30 years")
        st.caption("Naive = one-time cost ÷ yearly fee saving. Liquidation basis = first month in which 'switch, then "
                   "cash out' beats 'stay, then cash out' after ALL taxes on both sides. Only the second is honest: "
                   "most of the tax you pay to switch, the stayer pays later anyway.")
        per = pd.DataFrame([{"holding": h, "break-even (y)": (v["break_even_months"] / 12) if v["break_even_months"]
                             else None, "switch minus stay at horizon": inr(v["advantage_at_decision"]),
                             "verdict": "switch" if v["switch_worth_it"] else "keep"}
                            for h, v in a5["per_holding"].items()])
        st.dataframe(per, hide_index=True)
        if (d / "figures" / "breakeven.png").exists():
            st.image(str(d / "figures" / "breakeven.png"))
        st.subheader("Sales, one row per lot")
        sr = pd.DataFrame(a5["sale_rows"])
        if len(sr):
            cols = [c for c in ["event_id", "buy_date", "holding_days", "classification", "sale_value",
                                "cost_of_acquisition", "gain", "exemption_used", "tax"] if c in sr.columns]
            st.dataframe(sr[cols], hide_index=True)
    else:
        st.info("Nothing to switch for this persona.")

# ------------------------------------------------------------------ Back-test
with tabs[3]:
    st.subheader("Rolling back-test on real NAVs")
    if (d / "figures" / "backtest.png").exists():
        st.image(str(d / "figures" / "backtest.png"))
    rows = []
    for hid, pr in a6["pairs"].items():
        for w, s_ in pr["windows"].items():
            if s_:
                rows.append({"holding": hid, "now": pr["ci"], "proposed": pr["pi"], "window": f"{w}y",
                             "windows": s_["n_windows"], "median CAGR now": pct(s_["median_cagr_ci"]),
                             "median CAGR proposed": pct(s_["median_cagr_pi"]),
                             "switch won": pct(s_["switch_won_share"], 0),
                             "median advantage": pct(s_["median_advantage"]),
                             "synthetic share": pct(s_["synthetic_share"], 0)})
    st.dataframe(pd.DataFrame(rows), hide_index=True)

# ------------------------------------------------------------------ Retirement
with tabs[4]:
    st.subheader("Monte Carlo: real after-tax financial wealth (today's rupees)")
    rows = []
    for n, c in card.items():
        r = {"strategy": n}
        for a, v in c["ages"].items():
            r[f"P10 @{float(a):g}"] = lakh(v["p10"])
            r[f"P50 @{float(a):g}"] = lakh(v["p50"])
        r["ruin"] = pct(c["ruin_prob"])
        rows.append(r)
    st.dataframe(pd.DataFrame(rows), hide_index=True)
    choice = st.selectbox("Fan chart for", list(card), index=list(card).index(pick))
    f = card[choice]["fan"]
    st.line_chart(pd.DataFrame({"P10": f["p10"], "P50": f["p50"], "P90": f["p90"]}, index=[round(x, 1) for x in f["age"]]))
    st.caption(f"{a7['paths']:,} paths, joint 12-month block bootstrap of {a7['history']['start']} to "
               f"{a7['history']['end']} returns, shifted to the capital market assumptions in settings.yaml.")

# ------------------------------------------------------------------ Strategies
with tabs[5]:
    if (d / "figures" / "strategies.png").exists():
        st.image(str(d / "figures" / "strategies.png"))
    st.dataframe(pd.DataFrame([{"strategy": n, "objective": lakh(c["objective"]), "ruin": pct(c["ruin_prob"]),
                                "liquidity (months)": round(c["liquidity_months"], 1),
                                "life cover after": lakh(c["cover_after"]), "tax today": inr(c["tax_today"]),
                                "gates": "pass" if c["gates"]["all"] else
                                ", ".join(k for k in ("ruin", "liquidity", "life_cover") if not c["gates"][k]),
                                "note": c["note"]} for n, c in card.items()]), hide_index=True)
    st.subheader("Sensitivity")
    st.dataframe(pd.DataFrame([{"change": k, "pick": v["pick"], **{n: lakh(o) for n, o in v["objectives"].items()}}
                               for k, v in a9["sensitivity"].items()]), hide_index=True)

# ------------------------------------------------------------------ Add-ons
with tabs[6]:
    st.subheader("1. Tax-smart exit calendar")
    cal = a8.get("calendar") or []
    if cal:
        st.dataframe(pd.DataFrame(cal), hide_index=True)
        st.markdown(f"Tax on the calendar **{inr(a8['calendar_tax'])}** vs selling the same lots today "
                    f"**{inr(a8['all_today_tax'])}** (today's prices).")
    else:
        st.info("Nothing passes the selective test, so there is no calendar.")
    st.subheader("2. Old vs new regime")
    rc = addons.get("regime_compare")
    if rc:
        st.markdown(rc["table"])
        for n in rc["notes"]:
            st.markdown(f"- {n}")
    else:
        st.info("Regime comparison not run for this persona.")
    st.subheader("3. Advisor commission meter")
    cm = addons["commission_meter"]
    st.markdown(cm["table"])
    for n in cm["notes"]:
        st.markdown(f"- {n}")
    st.subheader("4. Client proposal")
    if (d / "proposal.png").exists():
        st.image(str(d / "proposal.png"), width=560)
    if (d / "proposal.pdf").exists():
        st.download_button("Download proposal.pdf", (d / "proposal.pdf").read_bytes(), file_name=f"proposal_{case}.pdf")

# ------------------------------------------------------------------ Audit
with tabs[7]:
    st.subheader("Audit" + (" passed" if a10["passed"] else " FAILED"))
    if a10["failures"]:
        st.dataframe(pd.DataFrame(a10["failures"]).astype(str), hide_index=True)
    st.markdown(f"{a10['checks_run']} checks; {len(a10['warnings'])} warnings.")
    if a10["warnings"]:
        st.dataframe(pd.DataFrame(a10["warnings"]).astype(str), hide_index=True)
    st.markdown("**Tax rules used and not yet verified against the Act text:** " +
                (", ".join(a10["rules_unverified"]) or "none"))
    st.json(man, expanded=False)

# ------------------------------------------------------------------ Thinking logs
with tabs[8]:
    logs = sorted(d.glob("*.thinking.md"), key=lambda p: (len(p.name.split("_")[0]), p.name))
    which = st.selectbox("Agent", [p.name for p in logs])
    st.markdown((d / which).read_text(encoding="utf-8"))
