"""A10 Auditor: nothing reaches the report unaudited.

It gathers every check every agent ran (each ThinkingLog records them), adds
its own cross-agent checks, and fails the run LOUDLY if any check with
severity "fail" did not pass. Warnings are listed but do not stop the run.

Its own checks
* catalogue bounds: every fund's TER between 0% and 3% (a 10% TER is a typo);
* reconciliation: money switched = money invested + every cost (all strategies);
* the recommended strategy passes its gates (unless none does);
* the Monte Carlo history is not mostly synthetic (< 50% per driver);
* which tax rules this run actually used, and which are still 'to_verify'.
"""
from __future__ import annotations

from pathlib import Path

from .common import ThinkingLog, md_table, pct, save_json


def audit_catalogue(funds: dict) -> list[dict]:
    out = []
    for k, f in funds.items():
        ok = 0.0 <= f["ter"] <= 0.03
        out.append({"check": f"{k}: TER within 0%-3%", "expected": "0%-3%", "got": pct(f["ter"], 2), "passed": ok,
                    "severity": "fail", "field": f"funds.{k}.ter"})
    return out


def run(logs: list[ThinkingLog], funds: dict, book, a7_out: dict | None, a8_built: dict | None, a9_out: dict | None,
        run_id: str, run_dir: Path | None):
    log = ThinkingLog("A10", "Auditor", run_id)
    log.input(f"Checks from {len(logs)} agent logs: {', '.join(l.code for l in logs)}.")
    for c in audit_catalogue(funds):
        log.check(c["check"], c["expected"], c["got"], c["passed"], severity=c["severity"], field=c["field"])
    if a8_built:
        for name, s in a8_built["strategies"].items():
            sw = s["switch"]
            if sw:
                t = sw["totals"]
                diff = t["gross"] - t["net"] - (t["exit_load"] + t["tax"] + t["penalty"] + t["buyback"] + t["stt"] + t["stamp"])
                log.check(f"{name}: gross = net + loads + tax + penalty + buy-back + STT + stamp", "0", f"{diff:.2f}",
                          abs(diff) < 0.01, field=f"{name}.switch.totals")
    if a9_out:
        card = a9_out["card"]
        pick = a9_out["pick"]
        any_pass = any(c["gates"]["all"] for c in card.values())
        log.check("Recommended strategy passes every gate", "pass", "pass" if card[pick]["gates"]["all"] else "FAIL",
                  card[pick]["gates"]["all"] or not any_pass, field="recommendation.gates")
        if not any_pass:
            log.warn("No strategy passes every gate for this persona; the recommendation is the least-bad option.")
    if a7_out:
        for d, sh in a7_out["history"]["synthetic_share"].items():
            log.check(f"Monte Carlo history for {d} mostly real data", "< 50% synthetic", pct(sh, 0), sh < 0.5,
                      severity="warn", field=f"history.{d}")
    used = sorted(book.used)
    tv = [r for r in used if book.status_of(r) != "verified"]
    log.section("Tax rules used in this run", md_table(["Rule", "Times used", "Status"],
                                                       [[r, book.used[r], book.status_of(r)] for r in used]))
    if tv:
        log.warn(f"{len(tv)} of the {len(used)} tax rules used are not yet verified against the Act text: "
                 f"{', '.join(tv)}. Results depend on them.")

    checks, fails, warns = [], [], []
    for l in logs + [log]:
        for c in l.checks:
            c = {**c, "agent": l.code}
            checks.append(c)
            if not c["passed"]:
                (fails if c["severity"] == "fail" else warns).append(c)
    rows = [[l.code, sum(1 for c in l.checks), sum(1 for c in l.checks if c["passed"]),
             sum(1 for c in l.checks if not c["passed"] and c["severity"] == "fail"),
             sum(1 for c in l.checks if not c["passed"] and c["severity"] != "fail")] for l in logs + [log]]
    log.section("Checks by agent", md_table(["Agent", "Checks", "Passed", "Failed", "Warnings"], rows))
    if fails:
        log.section("FAILED CHECKS", md_table(["Agent", "Check", "Expected", "Got", "Field"],
                                              [[c["agent"], c["check"], c["expected"], c["got"], c.get("field")]
                                               for c in fails]))
    if warns:
        log.section("Warnings", md_table(["Agent", "Check", "Expected", "Got"],
                                         [[c["agent"], c["check"], c["expected"], c["got"]] for c in warns]))
    passed = not fails
    log.output(("AUDIT PASSED" if passed else "**AUDIT FAILED**") +
               f": {len(checks)} checks, {len(fails)} failed, {len(warns)} warnings.")
    report = {"passed": passed, "checks_defined": len(checks), "checks_run": len(checks), "failures": fails,
              "warnings": warns, "checks": checks, "rules_used": {r: book.used[r] for r in used},
              "rules_unverified": tv}
    if run_dir is not None:
        save_json(Path(run_dir) / "a10_auditor.output.json", report)
    return report, log
