"""A6 Back-tester: what would have happened if the investor had switched in
the past? Uses real month-end NAVs from A3.

Why rolling windows: a single start date can be lucky or unlucky (start in
March 2020 and any equity fund looks brilliant). So for each window length
(1, 3, 5, 10 years) we try EVERY possible start month and report how often
the switch won and by how much (median, worst, best).

For each pair (what you hold -> what is proposed), per window:
* CAGR of each side (compound annual growth rate)
* volatility (annualised standard deviation of monthly returns)
* maximum drawdown (worst peak-to-trough fall)
* net ending value: the switcher pays today's switching cost (as a % of
  value, from A5) at the start; both sides are cashed out at the end and pay
  capital-gains tax then.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .a03_market_data import PriceStore, cagr
from .a04_products import FUNDS, Endowment, FixedDeposit, MutualFund, PhysicalGold
from .common import ThinkingLog, inr, md_table, pct, save_json


def max_drawdown(v: np.ndarray) -> float:
    peak = np.maximum.accumulate(v)
    return float(np.min(v / peak - 1))


def series_for_ci(m, store: PriceStore, m_slab: float) -> tuple[pd.Series | None, str, float]:
    """Monthly value index for what the investor holds; returns (series, label, tax rate on gain at exit)."""
    idx = store.nav.index
    if isinstance(m, MutualFund):
        return store.nav[m.fund_key], m.fund_key, None
    if isinstance(m, FixedDeposit):   # interest taxed yearly -> post-tax compounding, nothing left to tax at exit
        r = (1 + m.rate * (1 - m_slab)) ** (1 / 12) - 1
        return pd.Series((1 + r) ** np.arange(len(idx)), index=idx), f"FD {pct(m.rate)} (post-tax)", 0.0
    if isinstance(m, PhysicalGold):
        g = store.nav["gold_price"]
        t = np.arange(len(g)) / 12
        return g * np.exp(-m.storage / m.value_today * t), "physical gold (price - storage)", None
    if isinstance(m, Endowment):
        r = (1 + m.irr) ** (1 / 12) - 1
        return pd.Series((1 + r) ** np.arange(len(idx)), index=idx), f"policy IRR {pct(m.irr, 2)} (tax-free)", 0.0
    return None, "", 0.0


def blend(store: PriceStore, targets: dict) -> tuple[pd.Series, pd.Series]:
    """Buy-and-hold blend of target funds (shares by value at the start)."""
    s = sum(store.nav[k] / store.nav[k].dropna().iloc[0] * w for k, w in targets.items())
    syn = sum(store.synthetic[k].astype(float) * w for k, w in targets.items())
    return s, syn


def run(portfolio, models: dict, store: PriceStore, a5_out: dict, hh, settings: dict, run_id: str,
        run_dir: Path | None):
    log = ThinkingLog("A6", "Back-tester", run_id)
    windows = settings["backtest"]["windows_years"]
    last_full = store.nav.index[-2] if store.info.get("_last_partial_month") else store.nav.index[-1]
    nav = store.nav[store.nav.index <= last_full]
    log.input(f"Monthly NAVs {nav.index[0].date()} to {last_full.date()} (last full month); switching cost per "
              f"holding from A5; tax rates at today's income from the household.")
    log.assume("Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted "
               "and its share reported, never hidden.")
    log.assume("Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the "
               "₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.")

    # check: index fund vs TRI
    tri = nav["nifty50_tri"]
    uti = nav["uti_nifty50_direct"]
    common = pd.concat([tri, uti], axis=1).dropna()
    gap = cagr(common.iloc[:, 0]) - cagr(common.iloc[:, 1])
    ter = FUNDS["uti_nifty50_direct"]["ter"]
    log.check("Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR", f"gap ≈ {pct(ter, 2)}",
              pct(gap, 2), abs(gap - ter) <= 0.003, field="nifty50_tri")
    log.step(f"UTI Nifty 50 direct vs Nifty 50 TRI ({common.index[0].date()} to {common.index[-1].date()}): "
             f"TRI {pct(cagr(common.iloc[:, 0]), 2)} a year, fund {pct(cagr(common.iloc[:, 1]), 2)}, gap {pct(gap, 2)} "
             f"(TER {pct(ter, 2)} + tracking error). Note the TRI here is itself derived from another index fund, so "
             f"this check is weaker than with the official NSE file.")

    r_eq = hh.r_equity[0]
    m_slab = hh.m_slab[0]
    r_ot = hh.r_other[0]
    exemption = hh.exemption_real
    pairs = {}
    summary_rows = []
    for hid, row in a5_out["rows"].items():
        m = models[hid]
        ci, ci_label, ci_tax = series_for_ci(m, store, m_slab)
        if ci is None or not row["targets"]:
            continue
        targets = {k: v / row["net"] for k, v in row["targets"].items()} if row["net"] else {}
        pi, pi_syn = blend(store, targets)
        ci = ci[ci.index <= last_full]
        pi = pi[pi.index <= last_full]
        cost_frac = row["cash_cost"] / row["gross"] if row["gross"] else 0.0
        ci_syn = store.synthetic[m.fund_key].astype(float) if isinstance(m, MutualFund) else \
            (store.synthetic["gold_price"].astype(float) if isinstance(m, PhysicalGold) else pi_syn * 0)
        ci_gain_frac = 1 - (getattr(m, "tax_cost", None) or getattr(m, "cost", m.value_today)) / m.value_today
        if isinstance(m, (FixedDeposit, Endowment)):
            ci_gain_frac = 0.0
        ci_rate = {MutualFund: r_eq if getattr(m, "tax_class", "") == "equity" else m_slab,
                   PhysicalGold: r_ot}.get(type(m), 0.0)
        pi_rates = {k: (r_eq if FUNDS[k]["tax_class"] == "equity" else
                        m_slab if FUNDS[k]["tax_class"].startswith("debt") else r_ot) for k in targets}
        pi_rate = sum(pi_rates[k] * w for k, w in targets.items())
        if isinstance(m, Endowment):
            log.assume(f"{hid}: the policy side grows at its IRR; the switch side is the surrender value invested "
                       f"as a lump sum (the yearly premium budget is left out of the back-test, it is in A7).")
        res = {"ci": ci_label, "pi": " + ".join(f"{k} {w:.0%}" for k, w in targets.items()),
               "switch_cost_frac": cost_frac, "windows": {}}
        both = pd.concat([ci.rename("ci"), pi.rename("pi")], axis=1).dropna()
        syn = (ci_syn.reindex(both.index).fillna(0) + pi_syn.reindex(both.index).fillna(0)).clip(0, 1)
        for w in windows:
            n = 12 * w
            if len(both) <= n:
                res["windows"][w] = None
                continue
            stats = []
            for s in range(0, len(both) - n):
                a = both["ci"].values[s:s + n + 1]
                b = both["pi"].values[s:s + n + 1]
                g_ci = a[-1] / a[0]
                g_pi = b[-1] / b[0]
                # cash-out values per ₹1 held today
                v = m.value_today
                ci_val = v * g_ci
                ci_gain = ci_val - v * (1 - ci_gain_frac)
                ex = exemption if ci_rate == r_eq else 0.0
                ci_net = ci_val - max(0.0, ci_gain - ex) * ci_rate
                pi_start = v * (1 - cost_frac)
                pi_val = pi_start * g_pi
                pi_gain = pi_val - pi_start
                ex_pi = exemption * sum(w_ for k, w_ in targets.items() if pi_rates[k] == r_eq)
                pi_net = pi_val - max(0.0, pi_gain - ex_pi) * pi_rate
                # break-even = first month from which the switcher STAYS ahead to the window's end
                cv = v * a / a[0]
                pv = pi_start * b / b[0]
                c_net = cv - np.maximum(0.0, cv - v * (1 - ci_gain_frac) - ex) * ci_rate
                p_net = pv - np.maximum(0.0, pv - pi_start - ex_pi) * pi_rate
                behind = np.where(p_net[1:] < c_net[1:])[0]
                be = 1 if len(behind) == 0 else (int(behind[-1]) + 2 if behind[-1] + 2 <= n else None)
                ra = np.diff(np.log(a))
                rb = np.diff(np.log(b))
                stats.append({"start": both.index[s], "cagr_ci": g_ci ** (1 / w) - 1, "cagr_pi": g_pi ** (1 / w) - 1,
                              "vol_ci": float(np.std(ra) * np.sqrt(12)), "vol_pi": float(np.std(rb) * np.sqrt(12)),
                              "mdd_ci": max_drawdown(a), "mdd_pi": max_drawdown(b), "net_ci": ci_net, "net_pi": pi_net,
                              "be": be, "syn": float(syn.values[s:s + n + 1].mean())})
            df = pd.DataFrame(stats)
            win = (df["net_pi"] > df["net_ci"]).mean()
            adv = (df["net_pi"] - df["net_ci"]) / m.value_today
            res["windows"][w] = {
                "n_windows": len(df), "first_start": str(df["start"].iloc[0].date()),
                "last_start": str(df["start"].iloc[-1].date()),
                "median_cagr_ci": float(df["cagr_ci"].median()), "median_cagr_pi": float(df["cagr_pi"].median()),
                "median_vol_ci": float(df["vol_ci"].median()), "median_vol_pi": float(df["vol_pi"].median()),
                "worst_mdd_ci": float(df["mdd_ci"].min()), "worst_mdd_pi": float(df["mdd_pi"].min()),
                "switch_won_share": float(win), "median_advantage": float(adv.median()),
                "worst_advantage": float(adv.min()), "best_advantage": float(adv.max()),
                "median_break_even_months": float(df["be"].dropna().median()) if df["be"].notna().any() else None,
                "never_broke_even_share": float(df["be"].isna().mean()), "synthetic_share": float(df["syn"].mean()),
                "latest": {"start": str(df["start"].iloc[-1].date()), "cagr_ci": float(df["cagr_ci"].iloc[-1]),
                           "cagr_pi": float(df["cagr_pi"].iloc[-1]), "advantage": float(adv.iloc[-1])}}
            ww = res["windows"][w]
            summary_rows.append([hid, f"{w}y", ww["n_windows"], pct(ww["median_cagr_ci"]), pct(ww["median_cagr_pi"]),
                                 pct(ww["worst_mdd_ci"], 0), pct(ww["worst_mdd_pi"], 0), pct(ww["switch_won_share"], 0),
                                 pct(ww["median_advantage"], 1), pct(ww["worst_advantage"], 1),
                                 f"{ww['median_break_even_months']:.0f} m" if ww["median_break_even_months"] else "-",
                                 pct(ww["synthetic_share"], 0)])
            # data sanity: a 5- or 10-year CAGR above 40% means bad data. Short windows can be real
            # (gold rose ~99% from Jan 2025 to Jan 2026), so they are only reported.
            for col in ("cagr_ci", "cagr_pi"):
                bad = df[col].abs().max()
                if w >= 5:
                    log.check(f"{hid} {w}y {col}: CAGR within ±40% (data sanity)", "≤ 40%", pct(bad, 1), bad <= 0.40,
                              field=f"{hid}.{col}")
                elif bad > 0.40:
                    log.step(f"{hid} {w}y: largest {col.split('_')[1].upper()} CAGR in any window {pct(bad, 1)} "
                             f"(real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).")
        pairs[hid] = res
        w10 = res["windows"].get(10) or res["windows"].get(5) or res["windows"].get(3)
        if w10:
            log.step(f"{hid}: {ci_label} vs {res['pi']}: the switch (after its {pct(cost_frac, 2)} cost and exit tax) "
                     f"won in {pct(w10['switch_won_share'], 0)} of {w10['n_windows']} rolling windows of the longest "
                     f"length available; median advantage {pct(w10['median_advantage'], 1)} of today's value.")
    if summary_rows:
        log.section("Rolling back-test, every start month",
                    md_table(["Holding", "Window", "Windows", "Median CAGR now", "Median CAGR proposed",
                              "Worst drawdown now", "Worst drawdown proposed", "Switch won", "Median advantage",
                              "Worst advantage", "Median break-even (stays ahead from)", "Synthetic share"], summary_rows))
    if "ci_active_largecap" in pairs or any(models[h].kind == "mutual_fund" for h in pairs):
        hid = next(h for h in pairs if models[h].kind == "mutual_fund")
        w = pairs[hid]["windows"].get(10) or pairs[hid]["windows"].get(5)
        if w:
            log.warn(f"Honest result for {hid}: over {w['n_windows']} rolling windows the switch won only "
                     f"{pct(w['switch_won_share'], 0)} of the time. The stand-in active fund is one of the better "
                     f"large-cap funds (survivorship: we picked a fund that still exists and did well). Most active "
                     f"large-cap funds lag the index (SPIVA India), which is why A7 uses zero alpha as the base case "
                     f"and tests ±1%.") if w["switch_won_share"] < 0.5 else None
    log.output(f"Back-test for {len(pairs)} holdings saved to `a6_back_tester.output.json`.")
    out = {"pairs": pairs, "index_vs_tri_gap": gap, "last_full_month": str(last_full.date())}
    if run_dir is not None:
        save_json(Path(run_dir) / "a6_back_tester.output.json", out)
    return out, log
