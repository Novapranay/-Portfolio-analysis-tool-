"""A11 Reporter: figures, a markdown report and the one-page client proposal
PDF, all built ONLY from audited output JSON (every number traces to a field).
The Streamlit app (app.py) reads the same files.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .common import ThinkingLog, inr, lakh, md_table, pct  # noqa: E402

C_STAY, C_PICK, C_ADV = "#6b7280", "#2563eb", "#d97706"


def _age(ages: dict, a) -> dict:
    """Age keys become strings after a JSON round trip ('80.0'); look up by value."""
    for k, v in ages.items():
        if abs(float(k) - float(a)) < 1e-9:
            return v
    return {}


PLAIN = {"stay": "Stay as you are", "advisor_full_switch": "The advisor's full switch",
         "new_money_only": "Keep what you have; send new savings to the new plan",
         "selective_switch": "Switch only what pays for itself", "tax_smart": "Tax-smart switch (exit calendar)",
         "chunked": "Switch in chunks", "same_fund_direct": "Same funds, direct plans (keep the managers)"}


def _kind(e: dict) -> str:
    w = e["what"].lower()
    return "young" if "young" in w else "tranche" if "high-gain" in w else "now" if "long-term lots" in w else w


def group_calendar(events: list[dict]) -> list[str]:
    """Collapse the exit calendar into one line per holding and kind of step (a client reads 4 lines,
    not 20). Each line: when, which holding, how much, why."""
    import datetime as _dt
    groups: dict = {}
    for e in events:
        groups.setdefault((e["holding"], _kind(e)), []).append(e)
    out = []
    for (hid, kind), es in sorted(groups.items(), key=lambda kv: str(kv[1][0]["date"])):
        d0, d1 = str(es[0]["date"]), str(es[-1]["date"])
        val = sum(e["value"] for e in es)
        name = hid.removeprefix("ci_").replace("_", " ")
        f = lambda d: _dt.date.fromisoformat(d).strftime("%b %Y")
        when = _dt.date.fromisoformat(d0).strftime("%d %b %Y") if len(es) == 1 else f"{f(d0)} to {f(d1)}"
        if kind == "young":
            why = (f"{len(es)} young lots, each switched once it is over a year old "
                   "(avoids 20% short-term tax and the exit load)")
        elif kind == "tranche":
            why = (f"{len(es)} tranches of high-gain lots, one per financial year, each using that year's "
                   "₹1.25 lakh exemption")
        else:
            why = f"{es[0]['what']}: {es[0]['why']}"
        out.append(f"{when}: {name} ({inr(val)}): {why}.")
    return out


def _save(fig, path: Path):
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def fig_waterfall(a5: dict, path: Path):
    """Costs are a few % of the value switched, so they get their own scale: a horizontal bar per cost
    (₹ thousand), with the gross and net amounts in the title. A 0-to-gross axis would hide them."""
    wf = a5["waterfall"]
    gross, net = wf[0][1], wf[-1][1]
    costs = [(lab, -v) for lab, v in wf[1:-1]]
    fig, ax = plt.subplots(figsize=(8, 0.6 + 0.45 * len(costs) + 0.9))
    y = list(range(len(costs)))[::-1]
    ax.barh(y, [c / 1e3 for _, c in costs], color="#dc2626")
    top = max([c for _, c in costs] + [1.0]) / 1e3
    for yi, (lab, c) in zip(y, costs):
        ax.text(c / 1e3 + top * 0.01, yi, f"{inr(c)}  ({c / gross * 100:.2f}% of value)", va="center", fontsize=8)
    ax.set_yticks(y, [lab for lab, _ in costs], fontsize=9)
    ax.set_xlim(0, top * 1.45)
    ax.set_xlabel("₹ thousand")
    total = gross - net
    ax.set_title(f"Cost of the advisor's switch: {inr(total)} of {inr(gross)} ({total / gross * 100:.1f}%)\n"
                 f"{inr(net)} is actually reinvested", fontsize=10)
    return _save(fig, path)


def fig_fan(card: dict, pick: str, path: Path):
    fig, ax = plt.subplots(figsize=(8, 4))
    for name, col in (("stay", C_STAY), (pick, C_PICK)):
        f = card[name]["fan"]
        ages = f["age"]
        ax.fill_between(ages, [x / 1e7 for x in f["p10"]], [x / 1e7 for x in f["p90"]], color=col, alpha=0.15)
        ax.plot(ages, [x / 1e7 for x in f["p50"]], color=col, label=f"{name} (median, band = P10-P90)")
        ax.plot(ages, [x / 1e7 for x in f["p10"]], color=col, ls="--", lw=0.8)
    ax.set_xlabel("Age")
    ax.set_ylabel("₹ crore, today's rupees, after exit tax")
    ax.set_title("Financial wealth over life: stay vs recommendation")
    ax.legend(fontsize=8)
    return _save(fig, path)


def fig_strategies(card: dict, pick: str, path: Path):
    names = list(card)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    vals = [card[n]["objective"] / 1e5 for n in names]
    cols = [C_PICK if n == pick else (C_STAY if card[n]["gates"]["all"] else "#fca5a5") for n in names]
    ax.barh(names, vals, color=cols)
    for i, n in enumerate(names):
        tag = "" if card[n]["gates"]["all"] else "  fails: " + ", ".join(
            k for k in ("ruin", "liquidity", "life_cover") if not card[n]["gates"][k])
        ax.text(vals[i], i, f" {lakh(card[n]['objective'])}  ruin {pct(card[n]['ruin_prob'], 1)}{tag}",
                va="center", fontsize=7)
    ax.set_xlabel(f"P10 real after-tax wealth at {next(iter(card.values()))['objective_age']:g} (₹ lakh)")
    ax.set_title("Strategies compared (blue = recommended, red = fails a gate)")
    ax.invert_yaxis()
    return _save(fig, path)


def fig_backtest(a6: dict, path: Path):
    """Share of start months in which the switch beat staying, per holding and window. Every bar is
    labelled, so a 0% (the switch never won) is visible rather than a missing bar."""
    pairs = a6["pairs"]
    if not pairs:
        return None
    wins = ["1", "3", "5", "10"]
    fig, ax = plt.subplots(figsize=(8, 4.4))
    w = 0.8 / max(1, len(pairs))
    for j, (hid, p) in enumerate(pairs.items()):
        for i, win in enumerate(wins):
            s = p["windows"].get(win) or p["windows"].get(int(win)) if isinstance(p["windows"], dict) else None
            x = i + j * w
            if not s:
                ax.text(x, 1, "n/a", ha="center", fontsize=6, color="#6b7280")
                continue
            y = s["switch_won_share"] * 100
            short = hid.removeprefix("ci_").replace("_", " ")
            tgt = ", ".join(t.split(" ")[0].replace("_", " ") for t in p["pi"].split(" + "))
            ax.bar(x, max(y, 0.6), width=w, color=f"C{j}", label=f"{short} → {tgt}" if i == 0 else None)
            ax.text(x, y + 1.5, f"{y:.0f}%", ha="center", fontsize=6)
    ax.set_xticks([i + 0.4 - w / 2 for i in range(4)], ["1 year", "3 years", "5 years", "10 years"])
    ax.set_ylim(0, 112)
    ax.set_ylabel("% of start months the switch won")
    ax.axhline(50, color="k", lw=0.5)
    ax.set_title("Back-test on real NAVs: how often would switching have paid?", fontsize=10)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False)
    return _save(fig, path)


def fig_breakeven(a5: dict, path: Path):
    """Switch minus stay, both cashed out with every tax paid, against years. The naive break-even
    (cost ÷ fee saving) is drawn too, to show how far off it is."""
    st, sw = a5["paths_yearly"]["stay"], a5["paths_yearly"]["switch"]
    diff = [(b - a) / 1e5 for a, b in zip(st, sw)]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.plot(range(len(diff)), diff, color=C_ADV, lw=2, label="switch minus stay, after all exit taxes")
    ax.axhline(0, color="k", lw=0.6)
    be = a5["liquidation_break_even_months"]
    nv = a5["naive_break_even_years"]
    if be is not None:
        ax.axvline(be / 12, color=C_PICK, lw=1.2, label=f"liquidation break-even: {be / 12:.1f} y")
    if nv:
        ax.axvline(nv, color="#6b7280", ls="--", lw=1.2, label=f"naive break-even (cost ÷ fee saving): {nv:.1f} y")
    ax.set_xlabel("Years from today")
    ax.set_ylabel("₹ lakh (nominal)")
    ax.set_title("Advisor's switch: when does it pay for itself?" +
                 (f"  Honest answer: {be / 12:.1f} years" if be is not None else "  It never does (30 years)"),
                 fontsize=10)
    ax.legend(fontsize=7)
    return _save(fig, path)


def proposal_pdf(case: dict, path: Path):
    """Add-on 4: one-page client proposal (A4)."""
    p, rec, card = case["persona"], case["a9"], case["a9"]["card"]
    pick = rec["pick"]
    stay = card["stay"]
    pk = card[pick]
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.07, 0.96, "Portfolio switch proposal", fontsize=18, weight="bold")
    import textwrap
    fig.text(0.07, 0.94, f"{p['name']}  |  valuation {case['as_of']}  |  case {case['case_id']}",
             fontsize=8.5, color="#374151")
    fig.text(0.07, 0.926, p["short"][:130], fontsize=8, color="#374151")
    fig.text(0.07, 0.895, f"Recommendation: {PLAIN.get(pick, pick)}", fontsize=14, weight="bold", color=C_PICK)
    y = 0.872
    import re as _re
    def plain(t):
        return _re.sub(r"\b(" + "|".join(PLAIN) + r")\b", lambda m: PLAIN[m.group(1)].split(" (")[0].lower(), t)
    for w in rec["why"]:
        for k, line in enumerate(textwrap.wrap(plain(w), 120)[:3]):
            fig.text(0.07 if k == 0 else 0.083, y, ("• " if k == 0 else "") + line, fontsize=8)
            y -= 0.015
    if rec.get("sustainable_spending"):
        msg = (f"Warning: no strategy keeps the chance of running out within the limit. Spending about "
               f"{inr(rec['sustainable_spending'])} a year (today's rupees) instead of "
               f"{inr(p['retirement_spending_today'])} would. The fix is spending or income, not a product switch.")
        for k, line in enumerate(textwrap.wrap(msg, 115)):
            fig.text(0.07, y, line, fontsize=8, color="#b91c1c", weight="bold")
            y -= 0.015
    a5 = case["a5"]
    SHORT = {"stay": "Stay", "advisor_full_switch": "Advisor's switch", "new_money_only": "New money only",
             "selective_switch": "Selective switch", "tax_smart": "Tax-smart switch", "chunked": "In chunks",
             "same_fund_direct": "Same funds, direct"}
    rows = [["", "Stay", SHORT.get(pick, pick)],
            ["Cash cost to switch today", "₹0", inr(pk["cash_cost_today"])],
            ["  of which tax today", "₹0", inr(pk["tax_today"])],
            ["Break-even vs stay", "-", f"{pk['break_even_months_vs_stay'] / 12:.1f} years"
             if pk.get("break_even_months_vs_stay") is not None else "never"]]
    for a in list(pk["ages"])[:4]:
        rows.append([f"Wealth at {float(a):g}: P10 / median (today's ₹)",
                     f"{lakh(stay['ages'][a]['p10'])} / {lakh(stay['ages'][a]['p50'])}",
                     f"{lakh(pk['ages'][a]['p10'])} / {lakh(pk['ages'][a]['p50'])}"])
    rows += [["Chance of running out by 90", pct(stay["ruin_prob"], 1), pct(pk["ruin_prob"], 1)],
             ["Liquid money (months of expenses)", f"{stay['liquidity_months']:.1f}", f"{pk['liquidity_months']:.1f}"],
             ["Life cover", lakh(stay["cover_after"]), lakh(pk["cover_after"])]]
    ax = fig.add_axes([0.07, 0.56, 0.86, y - 0.57])
    ax.axis("off")
    t = ax.table(cellText=rows, loc="upper left", colWidths=[0.46, 0.27, 0.27])
    t.auto_set_font_size(False)
    t.set_fontsize(8.5)
    t.scale(1, 1.35)
    for j in range(3):
        t[0, j].set_text_props(weight="bold")
    ax2 = fig.add_axes([0.1, 0.33, 0.83, 0.2])
    for name, col in (("stay", C_STAY), (pick, C_PICK)):
        f = card[name]["fan"]
        ax2.fill_between(f["age"], [x / 1e7 for x in f["p10"]], [x / 1e7 for x in f["p90"]], color=col, alpha=0.15)
        ax2.plot(f["age"], [x / 1e7 for x in f["p50"]], color=col, label=name)
    ax2.set_ylabel("₹ crore (today's)", fontsize=8)
    ax2.set_xlabel("Age", fontsize=8)
    ax2.tick_params(labelsize=7)
    ax2.legend(fontsize=7)
    ax2.set_title("Wealth after exit tax: median and P10-P90 band", fontsize=9)
    y = 0.29
    fig.text(0.07, y, "What to do, in order", fontsize=10, weight="bold")
    y -= 0.02
    import textwrap
    ev = case.get("calendar_events")
    steps = group_calendar(ev) if ev and rec["pick"] == "tax_smart" else (case.get("calendar_steps") or [])
    import re
    steps = [re.sub(r"\bci_(\w+)", lambda m: m.group(1).replace("_", " "), x) for x in steps]
    for s in steps[:7]:
        for k, line in enumerate(textwrap.wrap(s, 125)):
            fig.text(0.07 if k == 0 else 0.085, y, ("• " if k == 0 else "") + line, fontsize=7.5)
            y -= 0.015
    kept = [h.removeprefix("ci_").replace("_", " ") for h, v in (case["a5"].get("per_holding") or {}).items()
            if not v["switch_worth_it"]]
    if kept and rec["pick"] not in ("stay", "advisor_full_switch", "chunked"):
        fig.text(0.07, y, f"• Keep as is: {', '.join(kept)} (switching does not pay back on an after-tax basis).",
                 fontsize=7.5)
        y -= 0.015
    if len(steps) > 7:
        fig.text(0.07, y, f"… {len(steps) - 7} more steps: see the exit calendar in report.md.", fontsize=7.5)
        y -= 0.015
    y -= 0.008
    fig.text(0.07, y, "What could change the answer", fontsize=10, weight="bold")
    y -= 0.02
    flips = rec.get("flips") or []
    th = rec.get("thresholds") or {}
    PRETTY = {"alpha +1%": "the active fund beating the index by 1% a year", "alpha -1%": "the active fund lagging by 1%",
              "equity -2%": "equity returns 2% lower", "equity +2%": "equity returns 2% higher",
              "inflation +1%": "inflation 1% higher", "inflation -1%": "inflation 1% lower",
              "retire 3y earlier": "retiring 3 years earlier", "retire 3y later": "retiring 3 years later",
              "LTCG 15%": "LTCG tax rising to 15%", "slab +5 pts": "slab rates 5 points higher", "seed 43": "a new random seed"}
    txt = ("Holds under every sensitivity tested (equity ±2%, inflation ±1%, active-fund alpha ±1%, retirement ±3 years, "
           "LTCG 15%, slab +5 points, a new random seed)." if not flips else
           "Changes under: " + "; ".join(PRETTY.get(f, f) for f in flips) + ".")
    sentences = [txt]
    if th.get("alpha") is not None:
        sentences.append(f"If the active fund beats the index by more than {pct(th['alpha'], 2)} a year (before fees), "
                         f"staying put is better than this plan.")
    if th.get("alpha_keep_manager") is not None:
        sentences.append(f"If it beats the index by more than {pct(th['alpha_keep_manager'], 2)} a year (before fees), "
                         f"keep the same fund in its direct plan instead of moving to the index.")
    if th.get("equity_shift") is not None:
        sentences.append(f"The pick changes if equity returns are {pct(abs(th['equity_shift']), 2)} a year "
                         f"{'lower' if th['equity_shift'] < 0 else 'higher'} than assumed.")
    for sent in sentences:
        for k, line in enumerate(textwrap.wrap(sent, 125)):
            fig.text(0.07, y, line, fontsize=7.5)
            y -= 0.015
    fig.text(0.07, 0.04, "Educational model, not investment advice. Assumptions, data sources and every agent's reasoning "
             "are in the run folder (thinking logs). Synthetic or derived data is labelled there.", fontsize=7,
             color="#6b7280", wrap=True)
    fig.text(0.07, 0.025, f"Audit: {'PASSED' if case['audit']['passed'] else 'FAILED'} "
             f"({case['audit']['checks_run']} checks, {len(case['audit']['failures'])} failed, "
             f"{len(case['audit']['warnings'])} warnings).", fontsize=7, color="#6b7280")
    fig.savefig(path)
    fig.savefig(path.with_suffix(".png"), dpi=110)      # preview for slides and the app
    plt.close(fig)
    return path


def run(case: dict, run_dir: Path, run_id: str):
    log = ThinkingLog("A11", "Reporter", run_id)
    fig_dir = Path(run_dir) / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    log.input("Audited outputs of A1-A10 for this case.")
    if not case["audit"]["passed"]:
        log.warn("AUDIT FAILED: the report is written but stamped as failed. Fix the failed checks first.")
    figs = {}
    if case["a5"]["holding_ids"]:
        figs["waterfall"] = fig_waterfall(case["a5"], fig_dir / "waterfall.png")
        figs["breakeven"] = fig_breakeven(case["a5"], fig_dir / "breakeven.png")
    figs["fan"] = fig_fan(case["a9"]["card"], case["a9"]["pick"], fig_dir / "fan.png")
    figs["strategies"] = fig_strategies(case["a9"]["card"], case["a9"]["pick"], fig_dir / "strategies.png")
    b = fig_backtest(case["a6"], fig_dir / "backtest.png")
    if b:
        figs["backtest"] = b
    pdf = proposal_pdf(case, Path(run_dir) / "proposal.pdf")
    log.step(f"Wrote {len(figs)} figures and the one-page proposal `{pdf.name}`.")
    # ---- report.md
    rec = case["a9"]
    card = rec["card"]
    lines = [f"# {case['persona']['name']}: {rec['pick']}", "",
             f"Case `{case['case_id']}` | regime {case['regime']} | valuation {case['as_of']} | "
             f"audit **{'PASSED' if case['audit']['passed'] else 'FAILED'}**", "",
             "## Recommendation", ""] + [f"- {w}" for w in rec["why"]] + ["",
             "## Strategies", "",
             md_table(["Strategy", "P10 at 80", "Median at 80", "Ruin", "Liquidity (m)", "Tax today", "Gates"],
                      [[n, lakh(c["objective"]), lakh(_age(c["ages"], c["objective_age"]).get("p50")),
                        pct(c["ruin_prob"], 1), f"{c['liquidity_months']:.1f}", inr(c["tax_today"]),
                        "pass" if c["gates"]["all"] else "fail"] for n, c in card.items()]), "",
             "![strategies](figures/strategies.png)", "", "![fan](figures/fan.png)", ""]
    if "waterfall" in figs:
        a5 = case["a5"]
        lines += ["## The advisor's switch: what it costs", "",
                  md_table(["Step", "Amount"], [[a, inr(v)] for a, v in a5["waterfall"]]), "",
                  f"Naive break-even {a5['naive_break_even_years']:.1f} years; " if a5["naive_break_even_years"] else
                  "Naive break-even: never; ",
                  (f"liquidation basis {a5['liquidation_break_even_months'] / 12:.1f} years."
                   if a5["liquidation_break_even_months"] is not None else "liquidation basis: never within 30 years."),
                  "", "![waterfall](figures/waterfall.png)", "", "![breakeven](figures/breakeven.png)", ""]
    if "backtest" in figs:
        lines += ["## Back-test", "", "![backtest](figures/backtest.png)", ""]
    for k in ("regime_cmp", "commission"):
        if case.get(k):
            lines += [f"## {'Old vs new regime' if k == 'regime_cmp' else 'Advisor commission meter'}", "",
                      case[k]["table"], ""] + [f"- {n}" for n in case[k]["notes"]] + [""]
    if case.get("calendar_md"):
        lines += ["## Tax-smart exit calendar", "", case["calendar_md"], ""]
    lines += ["## Sensitivity", "", ("Holds under every sensitivity." if not rec["flips"]
                                     else f"Changes under: {', '.join(rec['flips'])}."), ""]
    for k, v in (rec.get("thresholds") or {}).items():
        lines.append(f"- Flip point for {k}: {pct(v, 2) if v is not None else 'none in the tested range'}")
    lines += ["", "## Thinking logs", ""] + [f"- [{f}]({f})" for f in case["log_files"]]
    (Path(run_dir) / "report.md").write_text("\n".join(lines), encoding="utf-8")
    log.output("`report.md`, `proposal.pdf` and `figures/` written; every number comes from the output JSON files.")
    return log
