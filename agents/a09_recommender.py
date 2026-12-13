"""A9 Recommender: applies the outcome rule from the Reasoning doc, then
stress-tests the answer.

The rule ("best overall outcome", settings.yaml -> outcome_rule)
1. Gates: drop any strategy that fails ruin, liquidity or life cover.
2. Objective: rank the rest on P10 real after-tax financial wealth at 80
   (the 10th-percentile future: "how bad is a bad outcome?").
3. Materiality: a switch must beat "stay" by at least 3% on the objective.
   Smaller gains are inside model error and do not justify the hassle,
   taxes paid today and the risk that assumptions are wrong.
4. Tie band: strategies within 2% of the best count as tied; prefer the one
   that breaks even sooner, then the one that pays less tax today.
5. Dominance check: the pick must not be worse than another eligible
   strategy on every metric at once.

Sensitivity: the recommendation is re-run with equity returns ±2%,
inflation ±1%, active-fund alpha ±1%, retirement ±3 years, LTCG at 15%,
slab rates +5 points and a different random seed. A bisection then finds
the exact active-fund alpha (and equity return) at which the answer flips.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from .a07_montecarlo import checkpoint_ages, run_plan, summarize
from .common import ThinkingLog, inr, lakh, md_table, pct, save_json
from .engine import Returns, cma_log_returns, simulate


def strategy_break_even(built: dict, settings: dict) -> dict:
    """Deterministic months until each strategy's after-tax wealth stays ahead of 'stay'."""
    cma = settings["cma"]
    s0 = built["strategies"]["stay"]
    ret = Returns(1, constant=cma_log_returns(cma, cma["active_alpha"]))
    base = simulate(s0["plan"], s0["hh"], ret, record_monthly=True).monthly_liq_nominal[0]
    out = {"stay": 0}
    for name, s in built["strategies"].items():
        if name == "stay":
            continue
        path = simulate(s["plan"], s["hh"], ret, record_monthly=True).monthly_liq_nominal[0]
        n = min(len(path), len(base))
        behind = np.where(path[1:n] < base[1:n] - 1e-6)[0]
        out[name] = 1 if len(behind) == 0 else (int(behind[-1]) + 2 if behind[-1] + 2 < n else None)
    return out


def choose(card: dict, be: dict, rule: dict) -> tuple[str, list[str]]:
    why = []
    elig = {n: c for n, c in card.items() if c["gates"]["all"]}
    if not elig:
        # liquidity and life cover are hard limits; among strategies that keep them, take the lowest ruin
        hard = [n for n in card if card[n]["gates"]["liquidity"] and card[n]["gates"]["life_cover"]]
        pool = hard or list(card)
        best = min(pool, key=lambda n: (sum(not v for k, v in card[n]["gates"].items() if k != "all"),
                                        card[n]["ruin_prob"], -card[n]["objective"]))
        why.append(f"No strategy passes every gate. Among those that keep liquidity and life cover, {best} has the "
                   f"lowest chance of running out ({pct(card[best]['ruin_prob'], 1)}). The real fix is spending "
                   f"or income, not a product switch (the sustainable spending level is reported below).")
        return best, why
    dropped = [n for n in card if n not in elig]
    if dropped:
        why.append("Failed a gate: " + ", ".join(
            f"{n} ({', '.join(k for k in ('ruin', 'liquidity', 'life_cover') if not card[n]['gates'][k])})"
            for n in dropped) + ".")
    top = max(elig, key=lambda n: elig[n]["objective"])
    obj = elig[top]["objective"]
    tied = [n for n in elig if elig[n]["objective"] >= obj - rule["tie_band"] * abs(obj)]
    if len(tied) > 1:
        tied.sort(key=lambda n: (be.get(n) if be.get(n) is not None else 10 ** 6, elig[n]["tax_today"]))
        why.append(f"Within {pct(rule['tie_band'], 0)} of the best: {', '.join(tied)}; tie broken by shorter "
                   f"break-even, then less tax today.")
        top = tied[0]
    if top != "stay" and "stay" in elig:
        st = elig["stay"]["objective"]
        need = st + rule["materiality"] * abs(st)
        if elig[top]["objective"] < need:
            why.append(f"{top} beats stay by only {pct((elig[top]['objective'] - st) / abs(st) if st else 0, 1)} "
                       f"(< {pct(rule['materiality'], 0)} materiality): stay.")
            top = "stay"
        else:
            why.append(f"{top} beats stay by {pct((elig[top]['objective'] - st) / abs(st) if st else 1, 1)} on P10 "
                       f"wealth at {elig[top]['objective_age']:g} (≥ {pct(rule['materiality'], 0)}).")
    elif top != "stay":
        why.append("Stay itself fails a gate, so a change is needed.")
    return top, why


def dominated(card: dict, pick: str, be: dict, tie_band: float) -> str | None:
    """Another eligible strategy at least as good on EVERY metric (objective within the tie band counts
    as equal: Monte Carlo noise) and strictly better on at least one."""
    p = card[pick]
    inf = 10 ** 6
    for n, c in card.items():
        if n == pick or not c["gates"]["all"]:
            continue
        tol = tie_band * abs(p["objective"])
        obj_ge, obj_gt = c["objective"] >= p["objective"] - tol, c["objective"] > p["objective"] + tol
        b_c, b_p = be.get(n) if be.get(n) is not None else inf, be.get(pick) if be.get(pick) is not None else inf
        ge = [obj_ge, c["ruin_prob"] <= p["ruin_prob"], c["tax_today"] <= p["tax_today"],
              c["liquidity_months"] >= p["liquidity_months"], b_c <= b_p]
        gt = [obj_gt, c["ruin_prob"] < p["ruin_prob"] - 0.005, c["tax_today"] < p["tax_today"] - 1,
              c["liquidity_months"] > p["liquidity_months"] + 0.1, b_c < b_p]
        if all(ge) and any(gt):
            return n
    return None


def run(portfolio, built: dict, card: dict, H, settings: dict, run_id: str, run_dir: Path | None,
        rebuild=None, quick: bool = False):
    """rebuild(overrides) -> built strategies under changed assumptions (for retirement/tax sensitivities)."""
    log = ThinkingLog("A9", "Recommender", run_id)
    rule = settings["outcome_rule"]
    mc = settings["monte_carlo"]
    persona = portfolio.persona
    log.input(f"Scorecard of {len(card)} strategies from A7/A8 for {persona.id}.")
    log.assume(f"Outcome rule: gates, then P{rule['objective_percentile']} real wealth at {rule['objective_age']}, "
               f"materiality {pct(rule['materiality'], 0)}, tie band {pct(rule['tie_band'], 0)}.",
               "config/settings.yaml (outcome_rule)")
    be = strategy_break_even(built, settings)
    for n in card:
        card[n]["break_even_months_vs_stay"] = be.get(n)
    pick, why = choose(card, be, rule)
    for w in why:
        log.step(w)
    dom = dominated(card, pick, be, rule["tie_band"])
    log.check("Recommended strategy is not dominated", "no strategy better on every metric", dom or "none",
              dom is None, field="recommendation")
    def ci(c):
        lo_hi = c.get("objective_ci95")
        return f"{lakh(lo_hi[0])} to {lakh(lo_hi[1])}" if lo_hi else "-"
    rows = [[n, lakh(c["objective"]), ci(c), pct(c["ruin_prob"], 1), f"{c['liquidity_months']:.1f}",
             inr(c["tax_today"]), f"{be[n] / 12:.1f} y" if be.get(n) is not None else "never",
             "pass" if c["gates"]["all"] else "FAIL", "◀" if n == pick else ""] for n, c in card.items()]
    log.section("Decision table", md_table(["Strategy", "Objective (P10 at 80)", "95% MC interval", "Ruin",
                                            "Liquidity", "Tax today",
                                            "Break-even vs stay", "Gates", ""], rows))

    # ---------------- sensitivities ----------------
    sens_paths = mc["sensitivity_paths"] if not quick else 300
    sens = settings["sensitivity"]
    cases = [("equity -2%", {"equity_shift": sens["equity_shift"][0]}), ("equity +2%", {"equity_shift": sens["equity_shift"][1]}),
             ("inflation -1%", {"inflation_shift": sens["inflation_shift"][0]}),
             ("inflation +1%", {"inflation_shift": sens["inflation_shift"][1]}),
             ("alpha -1%", {"alpha": sens["alpha"][0]}), ("alpha +1%", {"alpha": sens["alpha"][1]}),
             ("retire 3y earlier", {"retirement_shift": sens["retirement_age_shift"][0]}),
             ("retire 3y later", {"retirement_shift": sens["retirement_age_shift"][1]}),
             ("LTCG 15%", {"ltcg_rate": sens["ltcg_rate_shock"]}), ("slab +5 pts", {"slab_shock": sens["slab_rate_shock"]}),
             ("seed 43", {"seed": mc["check_seed"]})]
    names = list(card)
    srows, sres = [], {}
    base_pick = pick
    for label, o in cases:
        needs_rebuild = any(k in o for k in ("retirement_shift", "ltcg_rate", "slab_shock", "inflation_shift"))
        b = rebuild(o) if (needs_rebuild and rebuild) else built
        sc = {}
        for n in names:
            if n not in b["strategies"]:
                continue
            s = b["strategies"][n]
            res, _ = run_plan(s["plan"], s["hh"], H, settings, sens_paths, o.get("seed", mc["seed"]), overrides=o)
            m = summarize(res, s["hh"], rule["objective_age"], rule["objective_percentile"])
            g = dict(card[n]["gates"])
            g["ruin"] = m["ruin_prob"] <= persona.risk.ruin_limit
            g["all"] = g["ruin"] and g["liquidity"] and g["life_cover"]
            sc[n] = {**card[n], "objective": m["objective"], "ruin_prob": m["ruin_prob"], "gates": g}
        p, _ = choose(sc, be, rule)
        # a real flip changes the substance of the advice: stay <-> change, the base pick fails a gate the new
        # pick passes, or the base pick falls more than the tie band below the new pick. Otherwise it is a
        # near-tie reshuffle between close variants (same advice, different tie-break).
        kind = "same"
        if p != base_pick and base_pick in sc:
            bp_, np_ = sc[base_pick], sc[p]
            real = ((p == "stay") != (base_pick == "stay")
                    or (np_["gates"]["all"] and not bp_["gates"]["all"])
                    or bp_["objective"] < np_["objective"] - rule["tie_band"] * abs(np_["objective"]))
            kind = "flip" if real else "near_tie"
        elif p != base_pick:
            kind = "flip"
        sres[label] = {"pick": p, "kind": kind, "objectives": {n: v["objective"] for n, v in sc.items()},
                       "ruin": {n: v["ruin_prob"] for n, v in sc.items()}}
        srows.append([label, p, {"same": "same", "flip": "**FLIPS**", "near_tie": "near-tie (same advice)"}[kind]] +
                     [lakh(sc[n]["objective"]) if n in sc else "-" for n in names])
    log.section(f"Sensitivity ({sens_paths:,} paths each)", md_table(["Change", "Pick", "vs base"] + names, srows))
    flips = [l for l, v in sres.items() if v["kind"] == "flip"]
    near = [l for l, v in sres.items() if v["kind"] == "near_tie"]
    log.step("The advice holds under every sensitivity." if not flips else
             f"The advice changes under: {', '.join(flips)}. Those assumptions matter most for this persona.")
    if near:
        log.step(f"Under {', '.join(near)} a close variant edges ahead inside the {pct(rule['tie_band'], 0)} tie "
                 f"band; the advice itself (stay or change) is the same, so these are not counted as flips.")
    log.check("Advice unchanged with a different seed (43)", base_pick, sres["seed 43"]["pick"],
              sres["seed 43"]["kind"] != "flip", severity="warn", field="monte_carlo.seed")

    # ---------------- flip thresholds by bisection ----------------
    thresholds = {}
    rival = "stay" if pick != "stay" else max((n for n in card if n != "stay" and card[n]["gates"]["all"]),
                                              key=lambda n: card[n]["objective"], default=None)
    has_active = any(p.driver == "equity_active" and p.value > 0 for p in built["strategies"]["stay"]["plan"].positions)
    no_gate_pass = not any(c["gates"]["all"] for c in card.values())
    if no_gate_pass:
        log.step("Flip points are not computed: no strategy passes the gates, so the pick was made on the chance "
                 "of running out, not on wealth. The sustainable-spending figure below is the number that matters.")
    if rival and not quick and not no_gate_pass:
        bp = mc["bisection_paths"]

        def margin(o):
            """> 0 while the pick still holds against its rival."""
            def obj(s):
                r, _ = run_plan(s["plan"], s["hh"], H, settings, bp, mc["seed"], overrides=o)
                return summarize(r, s["hh"], rule["objective_age"], rule["objective_percentile"])["objective"]
            oa, ob = obj(built["strategies"][pick]), obj(built["strategies"][rival])
            mat = rule["materiality"]
            if pick != "stay":                       # rival is stay
                return (oa - (1 + mat) * ob) / max(abs(ob), 1.0)
            return ((1 + mat) * oa - ob) / max(abs(oa), 1.0)   # pick is stay, rival is a switch

        for key, lo, hi, label in ([("alpha", -0.03, 0.05, "active-fund alpha")] if has_active else []) + \
                [("equity_shift", -0.05, 0.05, "equity return shift")]:
            f_lo, f_hi = margin({key: lo}), margin({key: hi})
            if np.sign(f_lo) == np.sign(f_hi):
                thresholds[key] = None
                log.step(f"{label}: the pick holds for every value in [{pct(lo, 0)}, {pct(hi, 0)}].")
                continue
            for _ in range(9):
                mid = (lo + hi) / 2
                fm = margin({key: mid})
                if np.sign(fm) == np.sign(f_lo):
                    lo, f_lo = mid, fm
                else:
                    hi, f_hi = mid, fm
            thresholds[key] = (lo + hi) / 2
            log.step(f"**Flip point, {label}: {pct(thresholds[key], 2)}**" +
                     (f" (base case {pct(settings['cma']['active_alpha'], 1)}; see the back-test for this "
                      f"fund's past edge over the index)." if key == "alpha" else
                      " (shift on the equity assumption)."))

    # index vs keeping the manager (D33): the alpha at which the same funds in direct plans beat the index switch
    pair = {"tax_smart", "same_fund_direct"}
    if has_active and not quick and not no_gate_pass and pair <= set(card) and pick in pair:
        other = (pair - {pick}).pop()
        bp = mc["bisection_paths"]

        def gap(a):
            def obj(n):
                st_ = built["strategies"][n]
                r, _ = run_plan(st_["plan"], st_["hh"], H, settings, bp, mc["seed"], overrides={"alpha": a})
                return summarize(r, st_["hh"], rule["objective_age"], rule["objective_percentile"])["objective"]
            ts, sd = obj("tax_smart"), obj("same_fund_direct")
            return (ts - sd) / max(abs(sd), 1.0)          # > 0: the index switch is ahead
        lo, hi = -0.03, 0.06
        g_lo, g_hi = gap(lo), gap(hi)
        if np.sign(g_lo) != np.sign(g_hi):
            for _ in range(9):
                mid = (lo + hi) / 2
                gm = gap(mid)
                if np.sign(gm) == np.sign(g_lo):
                    lo, g_lo = mid, gm
                else:
                    hi, g_hi = mid, gm
            thresholds["alpha_keep_manager"] = (lo + hi) / 2
            log.step(f"**Index or keep the manager?** (whole plans compared, so where new savings go also counts) "
                     f"Keeping the same funds in direct plans beats moving to "
                     f"the index once the manager's alpha (before fees, over the index) exceeds "
                     f"{pct(thresholds['alpha_keep_manager'], 2)} a year, about the fee gap between the direct "
                     f"active plan and the index fund. Below that, the index wins.")
        else:
            thresholds["alpha_keep_manager"] = None
            log.step(f"Index vs keeping the manager: the same answer for every alpha in [{pct(lo, 0)}, {pct(hi, 0)}].")
    # ---------------- sustainable spending when the ruin gate cannot be met ----------------
    sustainable = None
    if not card[pick]["gates"]["ruin"] and not quick:
        import dataclasses
        s_ = built["strategies"][pick]
        base_sp = s_["hh"].spending_real_monthly
        lim = persona.risk.ruin_limit

        def ruin_at(sp):
            hh2 = dataclasses.replace(s_["hh"], spending_real_monthly=sp)
            r, _ = run_plan(s_["plan"], hh2, H, settings, mc["bisection_paths"], mc["seed"])
            return float((r.ruin_month >= 0).mean())
        lo, hi = 0.0, base_sp
        for _ in range(10):
            mid = (lo + hi) / 2
            if ruin_at(mid) <= lim:
                lo = mid
            else:
                hi = mid
        sustainable = lo * 12
        log.step(f"**Sustainable spending**: with {pick}, spending of about {inr(sustainable)} a year (today's rupees) "
                 f"keeps the chance of running out at or below {pct(lim, 0)}, against the planned "
                 f"{inr(base_sp * 12)}. No product switch closes that gap; spending, working longer or using the "
                 f"house (e.g. downsizing) has to.")
    reason = " ".join(why)
    log.output(f"Recommendation: **{pick}**. {reason}")
    out = {"pick": pick, "why": why, "break_even_vs_stay": be, "dominated_by": dom, "sensitivity": sres,
           "flips": flips, "near_ties": near, "thresholds": thresholds, "rival": rival, "card": card,
           "sustainable_spending": sustainable}
    if run_dir is not None:
        save_json(Path(run_dir) / "a9_recommender.output.json", out)
    return out, log
