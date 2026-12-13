"""Runs the agents in order for one case and writes everything to
runs/<batch>/<case>/ : one *.output.json and one *.thinking.md per agent,
figures/, report.md, proposal.pdf and run_manifest.json.

A "case" = persona + tax regime (+ pension scenario for persona B).
"""
from __future__ import annotations

import datetime as dt
import json
import platform
import subprocess
from pathlib import Path

from . import (a01_intake as a1, a02_tax as a2, a03_market_data as a3, a04_products as a4, a05_costs as a5,
               a06_backtest as a6, a07_montecarlo as a7, a08_strategy as a8, a09_recommender as a9,
               a10_auditor as a10, a11_reporter as a11)
from .a02_tax import portfolio_base_incomes
from .addons.commission_meter import meter
from .addons.exit_calendar import calendar_table
from .addons.regime_compare import compare
from .common import ROOT, ThinkingLog, as_date, inr, lakh, load_settings, md_table, pct, read_json, save_json, to_jsonable
from .plans import build_household

CASES = {   # case id -> (persona, regime, pension case)
    "p0": ("p0", "new", None), "p0_old": ("p0", "old", None), "a": ("a", "new", None),
    "b_ops": ("b", "new", "ops"), "b_nps": ("b", "new", "nps"), "c": ("c", "new", None),
    "d": ("d", "new", None), "e": ("e", "new", None),
}


def git_commit() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                              timeout=5).stdout.strip() or None
    except Exception:
        return None


def run_case(case_id: str, batch_dir: Path, store, store_out, store_log, settings: dict, paths: int | None = None,
             seed: int | None = None, quick: bool = False, echo=print) -> dict:
    pid, regime, pension = CASES[case_id]
    run_dir = Path(batch_dir) / case_id
    run_dir.mkdir(parents=True, exist_ok=True)
    rid = f"{Path(batch_dir).name}/{case_id}"
    as_of = as_date(settings["as_of"])
    echo(f"[{case_id}] A1 intake")
    pf, l1 = a1.run(pid, as_of, rid, run_dir)
    if regime != pf.persona.regime:
        pf.persona.regime = regime
    book, o2, l2 = a2.run(pf, settings, rid, run_dir, regime)
    save_json(run_dir / "a3_market_data.output.json", store_out)
    echo(f"[{case_id}] A4-A6 products, costs, back-test")
    models, ctx, o4, l4 = a4.run(pf, book, settings, rid, run_dir, regime)
    sw, o5, l5 = a5.run(pf, models, ctx, book, settings, rid, run_dir, regime)
    hh = build_household(pf, book, regime, settings, portfolio_base_incomes(pf).other_slab, pension)
    o6, l6 = a6.run(pf, models, store, o5, hh, settings, rid, run_dir)
    echo(f"[{case_id}] A8 strategies")
    built, l8 = a8.run(pf, models, ctx, book, settings, rid, run_dir, regime, o5, pension)
    echo(f"[{case_id}] A7 Monte Carlo")
    plans = {n: s["plan"] for n, s in built["strategies"].items()}
    hhs = {n: s["hh"] for n, s in built["strategies"].items()}
    res, raw, H, o7, l7 = a7.run(pf, plans, hhs, store, settings, rid, run_dir, paths, seed, quick)
    card = a8.scorecard(pf, built, res, rid, run_dir, l8, case_id)
    save_json(run_dir / "a8_persona_and_strategy.output.json",
              {"selective": built["selective"], "keep_reasons": built["keep_reasons"], "card": card,
               "calendar": [{k: v for k, v in e.items() if k != "lots"} for e in built["calendar"]["events"]],
               "calendar_tax": built["calendar"]["tax_calendar"], "all_today_tax": built["calendar"]["tax_all_today"]})
    echo(f"[{case_id}] A9 recommender + sensitivities")
    rebuild = lambda o: a8.build_strategies(pf, models, ctx, book, settings, regime, o5, pension,
                                            ThinkingLog("A8", "rebuild", rid), o)
    o9, l9 = a9.run(pf, built, card, H, settings, rid, run_dir, rebuild=rebuild, quick=quick)
    # add-ons
    adv = built["strategies"]["advisor_full_switch"]["switch"]
    regime_cmp = None
    if pf.persona.compare_regimes:
        other = "old" if regime == "new" else "new"
        sw_other = a5.switch_today(pf, models, book, other, o5["holding_ids"])
        regime_cmp = compare(pf, book, adv if regime == "new" else sw_other, sw_other if regime == "new" else adv)
    comm = meter(pf, models, adv, card)
    cal = built["strategies"]["tax_smart"].get("calendar")
    steps = [f"{e['date']}: {e['holding']} - {e['what']} ({inr(e['value'])}): {e['why']}" for e in cal["events"]] \
        if cal and o9["pick"] == "tax_smart" else \
        [f"Switch today: {', '.join(h.removeprefix('ci_').replace('_', ' ') for h in card[o9['pick']]['switch_ids']) or 'nothing'}"
         ", into direct plans (see the strategy table for the targets)."]
    if o9["pick"] in ("stay", "new_money_only"):
        steps = ["Keep existing holdings." + (" Send new savings to the proposed direct plans."
                                              if o9["pick"] == "new_money_only" else "")]
    logs = [l1, l2, store_log, l4, l5, l6, l7, l8, l9]
    echo(f"[{case_id}] A10 audit")
    audit, l10 = a10.run(logs, a4.FUNDS, book, o7, built, o9, rid, run_dir)
    log_files = [l.write(run_dir).name for l in logs + [l10]]
    case = {"case_id": case_id, "persona": json.loads(json.dumps(to_jsonable(pf.persona))), "regime": regime,
            "pension_case": pension, "as_of": str(as_of), "a5": read_json(run_dir / "a5_cost_engine.output.json"),
            "a6": read_json(run_dir / "a6_back_tester.output.json"), "a9": read_json(run_dir / "a9_recommender.output.json"),
            "audit": {"passed": audit["passed"], "checks_run": audit["checks_run"], "failures": audit["failures"],
                      "warnings": audit["warnings"]},
            "regime_cmp": regime_cmp, "commission": comm, "calendar_steps": steps,
            "calendar_md": calendar_table(cal) if cal else "",
            "calendar_events": json.loads(json.dumps(to_jsonable(cal["events"]))) if cal else [],
            "log_files": log_files + ["a11_reporter.thinking.md"]}
    save_json(run_dir / "case.json", case)      # lets `python run.py --report-only <dir>` redraw without re-running
    echo(f"[{case_id}] A11 report")
    l11 = a11.run(case, run_dir, rid)
    l11.write(run_dir)
    summary = {"case_id": case_id, "persona": pid, "regime": regime, "pension_case": pension, "pick": o9["pick"],
               "why": o9["why"], "audit_passed": audit["passed"], "failures": len(audit["failures"]),
               "warnings": len(audit["warnings"]), "flips": o9["flips"], "thresholds": o9["thresholds"],
               "objective": {n: c["objective"] for n, c in card.items()},
               "ruin": {n: c["ruin_prob"] for n, c in card.items()},
               "regime_cmp": {k: v for k, v in (regime_cmp or {}).items() if k != "table"},
               "commission": {k: v for k, v in comm.items() if k != "table"}}
    save_json(run_dir / "summary.json", summary)
    save_json(run_dir / "addons.output.json", {"regime_compare": regime_cmp, "commission_meter": comm,
                                                "calendar_steps": steps})
    manifest = {"case": case_id, "created": dt.datetime.now().isoformat(timespec="seconds"), "git_commit": git_commit(),
                "python": platform.python_version(), "rulebook": o2["rulebook"], "rulebook_version": o2["version"],
                "rulebook_sha": o2["sha"], "paths": o7["paths"], "seed": o7["seed"], "quick": quick,
                "data": {k: {"download_date": v.get("download_date"), "sha256": v.get("sha256")}
                         for k, v in store_out["series"].items() if isinstance(v, dict) and "download_date" in v},
                "settings": settings}
    save_json(run_dir / "run_manifest.json", manifest)
    return summary


def rebuild_report(run_dir: Path) -> Path:
    """Redraw figures, report.md and proposal.pdf for a finished case from its saved outputs
    (no Monte Carlo). Uses case.json if present, otherwise rebuilds the case from the agent JSONs."""
    run_dir = Path(run_dir)
    if (run_dir / "case.json").exists():
        case = read_json(run_dir / "case.json")
    else:
        from .addons.exit_calendar import calendar_table
        a1o, a8o, a10o = (read_json(run_dir / f) for f in
                          ("a1_intake.output.json", "a8_persona_and_strategy.output.json", "a10_auditor.output.json"))
        ad, man = read_json(run_dir / "addons.output.json"), read_json(run_dir / "run_manifest.json")
        summ = read_json(run_dir / "summary.json")
        case = {"case_id": summ["case_id"], "persona": a1o["persona"], "regime": summ["regime"],
                "pension_case": summ["pension_case"], "as_of": str(man["settings"]["as_of"]),
                "a5": read_json(run_dir / "a5_cost_engine.output.json"),
                "a6": read_json(run_dir / "a6_back_tester.output.json"),
                "a9": read_json(run_dir / "a9_recommender.output.json"),
                "audit": {k: a10o[k] for k in ("passed", "checks_run", "failures", "warnings")},
                "regime_cmp": ad["regime_compare"], "commission": ad["commission_meter"],
                "calendar_steps": ad["calendar_steps"],
                "calendar_md": calendar_table({"events": a8o["calendar"]}) if a8o.get("calendar") else "",
                "calendar_events": a8o.get("calendar") or [],
                "log_files": sorted(p.name for p in run_dir.glob("*.thinking.md"))}
        save_json(run_dir / "case.json", case)
    l11 = a11.run(case, run_dir, run_dir.parent.name)
    l11.write(run_dir)
    return run_dir / "report.md"


def run_batch(case_ids: list[str], paths=None, seed=None, offline=False, quick=False, batch_name=None, echo=print):
    settings = load_settings()
    batch = batch_name or dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    batch_dir = ROOT / "runs" / batch
    batch_dir.mkdir(parents=True, exist_ok=True)
    echo(f"Batch {batch}: A3 market data ({'offline' if offline else 'online'})")
    store, store_out, store_log = a3.build_store(settings, batch, None, offline=offline)
    out = {}
    for c in case_ids:
        out[c] = run_case(c, batch_dir, store, store_out, store_log, settings, paths, seed, quick, echo)
    # merge with an earlier run of the same batch, so re-running one case keeps the others
    prev = read_json(batch_dir / "batch_summary.json") if (batch_dir / "batch_summary.json").exists() else {}
    prev.update(out)
    save_json(batch_dir / "batch_summary.json", prev)
    write_results_md(batch_dir)
    (ROOT / "runs" / "LATEST").write_text(batch, encoding="utf-8")
    return batch_dir, out


LABELS = {"p0": "P0 Pune investor, new regime", "p0_old": "P0 Pune investor, old regime", "a": "A Student, 19",
          "b_ops": "B Teacher, 43, old pension", "b_nps": "B Teacher, 43, NPS", "c": "C Real-estate entrepreneur, 36",
          "d": "D Retired entrepreneur, 60", "e": "E VC partner, 40"}


def write_results_md(batch_dir: Path) -> Path:
    """One page with every case's answer, from the saved outputs (works on any finished batch)."""
    batch_dir = Path(batch_dir)
    rows, notes = [], []
    order = list(LABELS)
    for d in sorted((p for p in batch_dir.iterdir() if (p / "a9_recommender.output.json").exists()),
                    key=lambda p: order.index(p.name) if p.name in order else len(order)):
        a9, a10 = read_json(d / "a9_recommender.output.json"), read_json(d / "a10_auditor.output.json")
        card, pick = a9["card"], a9["pick"]
        st, pk = card["stay"], card[pick]
        ci = pk.get("objective_ci95")
        rows.append([LABELS.get(d.name, d.name), pick, lakh(st["objective"]), lakh(pk["objective"]),
                     f"{lakh(ci[0])} to {lakh(ci[1])}" if ci else "-",
                     f"{pct(st['ruin_prob'], 1)} → {pct(pk['ruin_prob'], 1)}", inr(pk["tax_today"]),
                     ", ".join(a9["flips"]) or "none",
                     "PASS" if a10["passed"] else "FAIL", str(len(a10["warnings"]))])
        if a9.get("sustainable_spending"):
            notes.append(f"- **{LABELS.get(d.name, d.name)}**: no strategy meets the ruin limit; sustainable spending is "
                         f"about {inr(a9['sustainable_spending'])} a year (today's rupees).")
        th = {k: v for k, v in (a9.get("thresholds") or {}).items() if v is not None}
        if th:
            notes.append(f"- **{LABELS.get(d.name, d.name)}** flip points: " +
                         ", ".join(f"{ {'alpha': 'alpha vs stay', 'equity_shift': 'equity shift', 'alpha_keep_manager': 'alpha at which keeping the manager beats the index'}.get(k, k)} {pct(v, 2)}"
                                   for k, v in th.items()))
    man = read_json(next(batch_dir.glob("*/run_manifest.json")))
    text = "\n".join([
        f"# Results: batch `{batch_dir.name}`", "",
        f"{man['paths']:,} Monte Carlo paths per strategy, seed {man['seed']}, rulebook {man['rulebook']}, "
        f"valuation {man['settings']['as_of']}. Objective = P10 real after-tax financial wealth at 80 "
        "(today's rupees). Educational model, not investment advice.", "",
        md_table(["Case", "Pick", "Stay: P10 at 80", "Pick: P10 at 80", "Pick: 95% MC interval",
                  "Chance of running out (stay → pick)", "Tax today", "Answer changes under", "Audit", "Warnings"],
                 rows), "", "## Notes", ""] + notes + ["",
        "Each case folder has `report.md`, `proposal.pdf`, `figures/` and one `*.thinking.md` per agent."])
    out = batch_dir / "RESULTS.md"
    out.write_text(text, encoding="utf-8")
    return out
