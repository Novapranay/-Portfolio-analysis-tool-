"""A7 Monte Carlo: thousands of possible futures, not one average.

Why paths, not averages: a 10% average return with a crash in the first
year of retirement leaves you far poorer than the same average with the
crash late (sequence risk). Only simulating whole paths shows that.

How a path is made (base model: block bootstrap, decision D7/D16)
1. Take real monthly returns, Jul-2010 to Nov-2026, for equity (Nifty 50),
   an active large-cap fund, a balanced-advantage fund, corporate bonds,
   liquid funds, gold and CPI inflation. Fees are added back so these are
   gross returns.
2. Shift each series so its long-run growth equals the capital market
   assumption in settings.yaml (history had its own luck; e.g. 2010-2026
   equity returns were not guaranteed to repeat). The ups and downs, the
   crashes and the correlations between assets stay exactly as they were.
3. Build each path by gluing together randomly chosen 12-month blocks of
   history (all assets from the SAME months, so a crash hits equity and
   gold together the way it really did).
Check model: correlated Student-t draws (fat tails, df = 5) with the same
means and covariances.

Active funds: return = index + (historical active-minus-index residual,
de-meaned so it averages zero) + alpha. Alpha is 0 in the base case:
most active large-cap funds in India have not beaten the index after fees
(SPIVA India scorecards), and we cannot know which ones will.
"""
from __future__ import annotations

import dataclasses
from pathlib import Path

import numpy as np
import pandas as pd

from .a03_market_data import PriceStore
from .a04_products import FUNDS
from .common import ThinkingLog, inr, lakh, md_table, pct, save_json
from .engine import Returns, cma_log_returns, simulate

HIST_SOURCES = {  # driver -> (series in the price store, its TER to add back)
    "equity": "uti_nifty50_regular",
    "active": "icici_largecap_regular",
    "hybrid": "hdfc_baf_regular",
    "debt": "hdfc_corpbond_regular",
    "liquid": "hdfc_liquid_regular",
    "gold": "gold_price",
}


def history_matrix(store: PriceStore, settings: dict) -> tuple[pd.DataFrame, dict]:
    """Monthly LOG returns, gross of fees, aligned, full months only."""
    start = pd.Timestamp(settings["monte_carlo"]["history_start"])
    nav = store.nav
    last_full = nav.index[-2] if store.info.get("_last_partial_month") else nav.index[-1]
    cols = {}
    for drv, key in HIST_SOURCES.items():
        ter = FUNDS[key]["ter"] if key in FUNDS else 0.0
        lr = np.log(nav[key]).diff() + np.log1p(ter) / 12
        cols[drv] = lr
    cols["inflation"] = np.log1p(store.cpi["inflation_m"])
    H = pd.DataFrame(cols)
    H = H[(H.index >= start) & (H.index <= last_full)].dropna()
    syn = store.synthetic.reindex(H.index)
    info = {"start": str(H.index[0].date()), "end": str(H.index[-1].date()), "months": len(H),
            "synthetic_share": {d: float(syn[k].mean()) for d, k in HIST_SOURCES.items() if k in syn},
            "cpi_synthetic_share": float(store.cpi["is_synthetic"].reindex(H.index).mean())}
    return H, info


def shifted(H: pd.DataFrame, cma: dict, alpha: float = 0.0, equity_shift: float = 0.0,
            inflation_shift: float = 0.0) -> tuple[np.ndarray, list[str], dict]:
    """Shift each driver's mean log-return to the assumption; residual of the active fund de-meaned."""
    tgt = cma_log_returns(cma, alpha, equity_shift, inflation_shift)
    X = {}
    raw = {}
    for d in ("equity", "hybrid", "debt", "liquid", "gold", "inflation"):
        x = H[d].values
        raw[d] = float(x.mean() * 12)
        X[d] = x - x.mean() + tgt[d]
    resid = H["active"].values - H["equity"].values
    raw["active_alpha_gross"] = float(np.expm1(resid.mean() * 12))
    X["resid"] = resid - resid.mean()
    names = list(X)
    return np.column_stack([X[n] for n in names]), names, raw


class Scenario:
    """Generates monthly log-returns for every driver, for P paths."""

    def __init__(self, H: pd.DataFrame, cma: dict, paths: int, months: int, seed: int, model: str = "bootstrap",
                 block: int = 12, alpha: float = 0.0, equity_shift: float = 0.0, inflation_shift: float = 0.0,
                 unlisted_extra_vol: float = 0.30, df: int = 5, zero_vol: bool = False):
        self.M, self.names, self.raw = shifted(H, cma, alpha, equity_shift, inflation_shift)
        if zero_vol:
            self.M = np.tile(self.M.mean(axis=0), (len(self.M), 1))
        self.col = {n: i for i, n in enumerate(self.names)}
        self.P, self.T = paths, months
        self.rng = np.random.default_rng(seed)
        self.model = model
        self.alpha_log = np.log1p(alpha) / 12
        tg = cma_log_returns(cma, alpha, equity_shift, inflation_shift)
        self.arb_shift = tg["arbitrage"] - tg["liquid"]
        self.unl_shift = tg["unlisted"] - tg["equity"]
        self.unl_sd = 0.0 if zero_vol else unlisted_extra_vol / np.sqrt(12)
        n = len(self.M)
        if model == "bootstrap":
            nb = (months + 1) // block + 2
            starts = self.rng.integers(0, n, size=(paths, nb))
            offs = np.arange(block)
            idx = (starts[:, :, None] + offs[None, None, :]) % n      # circular blocks
            self.idx = idx.reshape(paths, -1)[:, : months + 1]
        else:
            self.mu = self.M.mean(axis=0)
            cov = np.cov(self.M.T)
            self.L = np.linalg.cholesky(cov + 1e-12 * np.eye(len(cov)))
            self.df = df
        self.noise_unl = None

    def __call__(self, t: int) -> dict:
        if self.model == "bootstrap":
            X = self.M[self.idx[:, t]]
        else:
            z = self.rng.standard_normal((self.P, len(self.names)))
            chi = self.rng.chisquare(self.df, size=self.P)
            scale = np.sqrt((self.df - 2) / chi)[:, None]
            X = self.mu + (z @ self.L.T) * scale
        c = self.col
        out = {n: X[:, c[n]] for n in ("equity", "hybrid", "debt", "liquid", "gold", "inflation")}
        out["equity_active"] = out["equity"] + X[:, c["resid"]] + self.alpha_log
        out["arbitrage"] = out["liquid"] + self.arb_shift
        e = self.rng.standard_normal(self.P) * self.unl_sd if self.unl_sd else 0.0
        out["unlisted"] = out["equity"] + self.unl_shift + e - (self.unl_sd ** 2) / 2 * 0
        return out


def run_plan(plan, hh, H, settings, paths: int, seed: int, model: str = "bootstrap", overrides: dict | None = None,
             zero_vol: bool = False, ages: list | None = None):
    o = overrides or {}
    cma = settings["cma"]
    alpha = o.get("alpha", cma.get("active_alpha", 0.0))
    sc = Scenario(H, cma, paths, hh.T, seed, model, settings["monte_carlo"]["block_months"], alpha,
                  o.get("equity_shift", 0.0), o.get("inflation_shift", 0.0), cma["unlisted_extra_vol"],
                  settings["monte_carlo"]["student_t_df"], zero_vol)
    ages = ages or checkpoint_ages(hh)
    return simulate(plan, hh, Returns(paths, sampler=sc), checkpoint_ages=ages), sc


def checkpoint_ages(hh) -> list:
    a = sorted({float(hh.retirement_age), 60.0, 70.0, 80.0, 90.0})
    return [x for x in a if hh.age <= x <= hh.end_age]


def summarize(res, hh, objective_age: float, pctl: int) -> dict:
    out = {"ages": {}, "ruin_prob": float((res.ruin_month >= 0).mean())}
    for a in res.ages:
        w = res.wealth_real[a]
        out["ages"][a] = {"p10": float(np.percentile(w, 10)), "p50": float(np.percentile(w, 50)),
                          "p90": float(np.percentile(w, 90)), "mean": float(w.mean()),
                          "gross_p50": float(np.percentile(res.gross_real[a], 50)),
                          "property_p50": float(np.percentile(res.property_real[a], 50))}
    oa = objective_age if objective_age in res.wealth_real else max(res.ages)
    out["objective_age"] = oa
    w = np.sort(res.wealth_real[oa])
    out["objective"] = float(np.percentile(w, pctl))
    # Monte Carlo error of a percentile: the 95% interval of the order statistic
    # (rank n·p ± 1.96·sqrt(n·p·(1-p))). Shrinks with sqrt(paths); wide for long horizons.
    n, q = len(w), pctl / 100
    h = 1.96 * np.sqrt(n * q * (1 - q))
    lo, hi = int(max(0, np.floor(n * q - h))), int(min(n - 1, np.ceil(n * q + h)))
    out["objective_ci95"] = [float(w[lo]), float(w[hi])]
    out["objective_se"] = float((w[hi] - w[lo]) / (2 * 1.96))
    rm = res.ruin_month[res.ruin_month >= 0]
    out["median_ruin_age"] = float(hh.age + np.median(rm) / 12) if len(rm) else None
    out["fees_real_p50"] = float(np.median(res.fees_real))
    out["commission_real_p50"] = float(np.median(res.commission_real))
    out["tax_real_p50"] = float(np.median(res.tax_real))
    out["fan"] = {"age": res.yearly_age, **res.yearly_pct}
    return out


def run(portfolio, strategies: dict, hh_for: dict, store: PriceStore, settings: dict, run_id: str,
        run_dir: Path | None, paths: int | None = None, seed: int | None = None, quick: bool = False):
    """strategies: {name: Plan}; hh_for: {name: Household}. Returns per-strategy summaries."""
    log = ThinkingLog("A7", "Monte Carlo", run_id)
    mc = settings["monte_carlo"]
    paths = paths or mc["paths"]
    seed = mc["seed"] if seed is None else seed
    cma = settings["cma"]
    rule = settings["outcome_rule"]
    H, hinfo = history_matrix(store, settings)
    M, names, raw = shifted(H, cma)
    log.input(f"{len(strategies)} strategies for {portfolio.persona.id}; {paths:,} paths, seed {seed}, model "
              f"{mc['model']} ({mc['block_months']}-month blocks); history {hinfo['start']} to {hinfo['end']} "
              f"({hinfo['months']} months).")
    log.assume(f"Long-run gross returns (settings.yaml): equity {pct(cma['equity'])}, hybrid {pct(cma['hybrid'])}, "
               f"debt {pct(cma['debt'])}, liquid {pct(cma['liquid'])}, gold {pct(cma['gold'])}, inflation "
               f"{pct(cma['inflation'])}; active alpha {pct(cma['active_alpha'])}.", "config/settings.yaml (cma)")
    log.assume("Tax slabs and the ₹1.25 lakh exemption rise with inflation (rates computed on today's-rupee incomes).")
    log.assume("Retirement withdrawals are taken pro-rata from every liquid holding, grossed up for the tax on the "
               "gain inside each rupee sold. A path is 'ruined' when liquid money cannot pay the month's spending.")
    log.assume("Wealth is reported AFTER the tax you would pay if you cashed everything out, in today's rupees, "
               "excluding the house/plot (property is reported separately).")
    vol = pd.DataFrame(M, columns=names).std() * np.sqrt(12)
    hist_rows = [[d, pct(np.expm1(raw[d]), 1) if d in raw else "-", pct(np.expm1(M[:, i].mean() * 12), 1),
                  pct(vol[d], 1)] for i, d in enumerate(names)]
    log.section("Return drivers: history vs what the simulation uses",
                md_table(["Driver", "Historical growth a year (gross)", "Simulated (shifted)", "Volatility"], hist_rows))
    log.step(f"Historical active-fund alpha (ICICI large cap, gross of its fee, vs Nifty 50): "
             f"{pct(raw['active_alpha_gross'], 2)} a year over {hinfo['start'][:4]}-{hinfo['end'][:4]}. The base case "
             f"uses {pct(cma['active_alpha'])}; A9 tests ±1% and finds the alpha at which the answer flips.")
    corr = pd.DataFrame(M, columns=names).corr().round(2)
    log.section("Correlations kept by the bootstrap", md_table([""] + names,
                                                               [[n] + list(corr.loc[n]) for n in names]))
    if hinfo["cpi_synthetic_share"] > 0:
        log.warn(f"{pct(hinfo['cpi_synthetic_share'], 1)} of the inflation history is synthetic (2026 fill).")

    results, raw_results = {}, {}
    for name, plan in strategies.items():
        hh = hh_for[name]
        res, _ = run_plan(plan, hh, H, settings, paths, seed)
        s = summarize(res, hh, rule["objective_age"], rule["objective_percentile"])
        results[name] = s
        raw_results[name] = res
        for a, v in s["ages"].items():
            log.check(f"{name}: percentiles ordered at {a:g}", "P10 ≤ P50 ≤ P90",
                      f"{lakh(v['p10'])} ≤ {lakh(v['p50'])} ≤ {lakh(v['p90'])}", v["p10"] <= v["p50"] <= v["p90"],
                      field=f"{name}.wealth")
    rows = []
    for name, s in results.items():
        r = [name] + [f"{lakh(s['ages'][a]['p10'])} / {lakh(s['ages'][a]['p50'])}" for a in s["ages"]] + \
            [pct(s["ruin_prob"], 1)]
        rows.append(r)
    first = next(iter(results.values()))
    log.section("Real after-tax financial wealth, P10 / P50 (today's rupees)",
                md_table(["Strategy"] + [f"age {a:g}" for a in first["ages"]] + ["Chance of running out"], rows))

    # --- check 1: zero volatility reproduces the deterministic projection ----------
    base_name = "stay" if "stay" in strategies else next(iter(strategies))
    hh = hh_for[base_name]
    zres, _ = run_plan(strategies[base_name], hh, H, settings, 20, seed, zero_vol=True)
    dres = simulate(strategies[base_name], hh, Returns(1, constant=cma_log_returns(cma, cma["active_alpha"])),
                    checkpoint_ages=checkpoint_ages(hh))
    oa = first["objective_age"]
    z = float(np.median(zres.wealth_real[oa]))
    d = float(dres.wealth_real[oa][0])
    log.check("Zero volatility: median = deterministic projection", lakh(d), lakh(z),
              abs(z - d) <= 0.001 * max(1.0, abs(d)), field="engine")
    # --- check 2: seed stability -------------------------------------------------------
    if not quick:
        for name in list(strategies)[:3]:
            res2, _ = run_plan(strategies[name], hh_for[name], H, settings, paths, mc["check_seed"])
            s2 = summarize(res2, hh_for[name], rule["objective_age"], rule["objective_percentile"])
            a, b = results[name]["objective"], s2["objective"]
            rel = abs(a - b) / max(abs(a), 1.0)
            results[name]["objective_seed43"] = b
            # two independent estimates differ by sqrt(2)·SE on average; flag beyond 3 sigma (or 2% if tighter)
            tol = max(0.02, 3 * np.sqrt(2) * results[name]["objective_se"] / max(abs(a), 1.0))
            log.check(f"{name}: objective stable across seeds (42 vs 43)", f"within {pct(tol, 1)} (3x MC error)",
                      pct(rel, 2), rel <= tol, severity="warn", field="monte_carlo.paths")
        # --- check 3: Student-t model ---------------------------------------------------------
        trows = []
        for name in list(strategies):
            rt, _ = run_plan(strategies[name], hh_for[name], H, settings, max(1000, paths // 3), seed, model="student_t")
            st = summarize(rt, hh_for[name], rule["objective_age"], rule["objective_percentile"])
            results[name]["student_t"] = {"objective": st["objective"], "ruin_prob": st["ruin_prob"]}
            trows.append([name, lakh(results[name]["objective"]), lakh(st["objective"]), pct(results[name]["ruin_prob"], 1),
                          pct(st["ruin_prob"], 1)])
        log.section("Check model: Student-t (fat tails) vs bootstrap",
                    md_table(["Strategy", "Objective (bootstrap)", "Objective (Student-t)", "Ruin (bootstrap)",
                              "Ruin (Student-t)"], trows))
        # same logic as the decision rule: among strategies within the ruin limit, highest objective
        # (anything within the tie band counts as a tie); if none is within the limit, lowest ruin
        lim, band = portfolio.persona.risk.ruin_limit, rule["tie_band"]

        def best(get):
            ok = [n for n in results if get(n)["ruin_prob"] <= lim]
            if not ok:
                low = min(get(n)["ruin_prob"] for n in results)
                return {n for n in results if get(n)["ruin_prob"] <= low + 0.01}, "lowest ruin (none within limit)"
            top = max(get(n)["objective"] for n in ok)
            return {n for n in ok if get(n)["objective"] >= top - band * abs(top)}, "highest objective"
        bb, how_b = best(lambda n: results[n])
        bt, how_t = best(lambda n: results[n]["student_t"])
        log.check("Best strategy (by the decision rule, ties within the band) agrees under the Student-t model",
                  " / ".join(sorted(bb)) + f" ({how_b})", " / ".join(sorted(bt)) + f" ({how_t})", bool(bb & bt),
                  severity="warn", field="monte_carlo.model")
    log.output(f"Summaries for {len(results)} strategies -> `a7_monte_carlo.output.json`.")
    out = {"paths": paths, "seed": seed, "history": hinfo, "drivers_raw": raw,
           "results": results}
    if run_dir is not None:
        save_json(Path(run_dir) / "a7_monte_carlo.output.json", out)
    return results, raw_results, H, out, log
