"""A3 Market Data: fetches, cleans and caches every price and rate series,
and marks anything it had to fill in.

Sources (all free; see the Architecture doc)
* MFapi.in  - daily NAV history for each scheme in products/funds.yaml.
* NSE       - Nifty 50 Total Return Index. NSE blocks scripted downloads, so
              drop the CSV into data/raw/nse/ by hand. Without it, a TRI
              *proxy* is built from a second Nifty 50 index fund with its
              TER added back (labelled "derived").
* RBI DBIE  - CPI. Drop a CSV into data/raw/rbi/ by hand. Without it, the
              World Bank's copy of India's CPI inflation (annual) is used and
              spread evenly over the months of each year.

NAV basics: a fund's NAV is the price of one unit. It is published after
the fund has already taken its fee (TER), so NAV growth is the return the
investor actually gets before tax. "Growth" option NAVs include dividends;
"IDCW" options drop on payout days and must not be used.

Synthetic data rule: when a series starts too late (e.g. a gold ETF launched
in 2016), earlier months are filled from a proxy's returns adjusted for the
TER difference, and every such month carries ``is_synthetic = True``.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from .common import ROOT, ThinkingLog, load_yaml, md_table, pct, save_json

MFAPI = "https://api.mfapi.in/mf/{code}"


# ---------------------------------------------------------------- fetching
def fetch_mfapi(code: int, cache_dir: Path, max_age_days: int, offline: bool, log: ThinkingLog | None = None):
    """Return (daily NAV DataFrame, meta dict). Uses the cache when fresh or offline."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    pq, mj = cache_dir / f"{code}.parquet", cache_dir / f"{code}.meta.json"
    fresh = False
    if pq.exists() and mj.exists():
        meta = json.loads(mj.read_text(encoding="utf-8"))
        age = (dt.date.today() - dt.date.fromisoformat(meta["download_date"])).days
        fresh = age <= max_age_days
    if pq.exists() and (fresh or offline):
        return pd.read_parquet(pq), json.loads(mj.read_text(encoding="utf-8"))
    try:
        r = requests.get(MFAPI.format(code=code), timeout=60)
        r.raise_for_status()
        payload = r.json()
        rows = payload["data"]
        df = pd.DataFrame(rows)
        df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df = df.sort_values("date").reset_index(drop=True)[["date", "nav"]]
        meta = {"code": code, "scheme_name": payload["meta"].get("scheme_name"),
                "scheme_category": payload["meta"].get("scheme_category"),
                "fund_house": payload["meta"].get("fund_house"),
                "download_date": dt.date.today().isoformat(),
                "sha256": hashlib.sha256(r.content).hexdigest()[:16],
                "url": MFAPI.format(code=code), "rows": len(df)}
        df.to_parquet(pq, index=False)
        mj.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        return df, meta
    except Exception as e:  # network down: fall back to cache, loudly
        if pq.exists():
            if log:
                log.warn(f"MFapi download failed for {code} ({e}); used cached copy from "
                         f"{json.loads(mj.read_text())['download_date']}.")
            return pd.read_parquet(pq), json.loads(mj.read_text(encoding="utf-8"))
        raise


def fetch_worldbank_cpi(url: str, cache: Path, offline: bool) -> tuple[dict[int, float], dict]:
    cache.parent.mkdir(parents=True, exist_ok=True)
    if cache.exists() and (offline or (dt.date.today() - dt.date.fromtimestamp(cache.stat().st_mtime)).days < 30):
        payload = json.loads(cache.read_text(encoding="utf-8"))
    else:
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            payload = r.json()
            cache.write_text(json.dumps(payload), encoding="utf-8")
        except Exception:
            payload = json.loads(cache.read_text(encoding="utf-8"))
    rows = payload[1]
    meta = {"source": "World Bank FP.CPI.TOTL.ZG (India CPI inflation, annual %)", "url": url,
            "last_updated": payload[0].get("lastupdated"),
            "download_date": dt.date.fromtimestamp(cache.stat().st_mtime).isoformat()}
    return {int(r["date"]): r["value"] / 100 for r in rows if r["value"] is not None}, meta


def load_nse_tri(raw_dir: Path) -> pd.Series | None:
    """Parse a manually downloaded NSE Nifty 50 TRI CSV if one is present."""
    files = sorted(raw_dir.glob("*.csv"))
    for f in files:
        if "tri" not in f.name.lower() and "total" not in f.name.lower():
            continue
        df = pd.read_csv(f)
        dcol = next(c for c in df.columns if "date" in c.lower())
        vcol = next((c for c in df.columns if "total" in c.lower() or "tri" in c.lower() or "close" in c.lower()), None)
        if vcol is None:
            continue
        s = pd.Series(pd.to_numeric(df[vcol].astype(str).str.replace(",", ""), errors="coerce").values,
                      index=pd.to_datetime(df[dcol], dayfirst=True, errors="coerce")).dropna().sort_index()
        return s
    return None


def load_rbi_cpi(raw_dir: Path) -> pd.Series | None:
    """Parse a manually exported RBI DBIE CPI CSV (columns: date, index) if present."""
    f = raw_dir / "cpi.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f)
    return pd.Series(df.iloc[:, 1].values, index=pd.to_datetime(df.iloc[:, 0])).sort_index()


# ---------------------------------------------------------------- cleaning
def clean_daily(df: pd.DataFrame, max_gap: int, jump: float) -> tuple[pd.Series, dict]:
    """Business-day calendar; forward-fill holidays only; flag long gaps and big jumps."""
    s = df.drop_duplicates("date").set_index("date")["nav"].astype(float)
    neg = int((s <= 0).sum())
    s = s[s > 0]
    idx = pd.bdate_range(s.index.min(), s.index.max())
    s2 = s.reindex(idx)
    missing = s2.isna()
    # length of each run of missing business days
    runs = (missing != missing.shift()).cumsum()[missing]
    run_len = runs.value_counts()
    long_gaps = [(str(runs[runs == k].index[0].date()), int(n)) for k, n in run_len.items() if n > max_gap]
    s2 = s2.ffill()
    # Unit splits / face-value changes: a one-day ratio close to a power of 10
    # (x100, /100, x10 ...) is a change in what "one unit" means, not a return.
    # Older NAVs are rescaled so the series is continuous. Real market jumps
    # (e.g. +17% on 18-May-2009, election results) are kept and only flagged.
    splits = []
    ratio = s2 / s2.shift()
    for d, r in ratio[(ratio > 5) | (ratio < 0.2)].items():
        k = round(np.log10(r))
        if k != 0 and abs(np.log10(r) - k) < 0.03:
            factor = 10.0 ** k
            s2.loc[s2.index < d] *= factor
            splits.append((str(d.date()), f"x{factor:g}"))
    rets = s2.pct_change()
    jumps = [(str(d.date()), float(r)) for d, r in rets[rets.abs() > jump].items()]
    return s2, {"negative_navs_dropped": neg, "long_gaps": long_gaps, "jumps": jumps,
                "splits_adjusted": splits, "holiday_fills": int(missing.sum())}


def monthly(s: pd.Series) -> pd.Series:
    return s.resample("ME").last()


# ---------------------------------------------------------------- the store
class PriceStore:
    """Monthly NAVs (month-end) for every series, a synthetic-flag table, CPI."""

    def __init__(self, nav: pd.DataFrame, synthetic: pd.DataFrame, cpi: pd.DataFrame, info: dict):
        self.nav, self.synthetic, self.cpi, self.info = nav, synthetic, cpi, info

    def returns(self, keys: list[str] | None = None) -> pd.DataFrame:
        cols = keys or list(self.nav.columns)
        return self.nav[cols].pct_change()

    def save(self, cache_dir: Path) -> dict:
        p = {"nav": cache_dir / "price_store_monthly_nav.parquet",
             "synthetic": cache_dir / "price_store_monthly_synthetic.parquet",
             "cpi": cache_dir / "price_store_monthly_cpi.parquet"}
        self.nav.to_parquet(p["nav"])
        self.synthetic.to_parquet(p["synthetic"])
        self.cpi.to_parquet(p["cpi"])
        return {k: str(v.relative_to(ROOT)) for k, v in p.items()}


def cagr(s: pd.Series, start=None, end=None) -> float:
    s = s.dropna()
    if start is not None:
        s = s[s.index >= start]
    if end is not None:
        s = s[s.index <= end]
    if len(s) < 2:
        return float("nan")
    yrs = (s.index[-1] - s.index[0]).days / 365.25
    return (s.iloc[-1] / s.iloc[0]) ** (1 / yrs) - 1


def build_store(settings: dict, run_id: str, run_dir: Path | None, offline: bool = False) -> tuple[PriceStore, dict, ThinkingLog]:
    log = ThinkingLog("A3", "Market Data", run_id)
    funds = load_yaml("products/funds.yaml")["funds"]
    dcfg = settings["data"]
    cache = ROOT / dcfg["cache_dir"]
    mf_cache = cache / "mfapi"
    as_of = pd.Timestamp(settings["as_of"])
    log.input(f"{len(funds)} schemes from `products/funds.yaml`; CPI from RBI file or World Bank; "
              f"NSE TRI file from `data/raw/nse/` if present. Valuation date {as_of.date()}.")
    log.assume(f"Holiday gaps of up to {dcfg['max_gap_bdays']} business days are forward-filled; longer gaps "
               f"are flagged, never hidden.", "config/settings.yaml (data.max_gap_bdays)")
    log.assume("Month-end NAVs are used for back-tests and the Monte Carlo (daily noise adds nothing "
               "to a multi-year decision).")

    daily, monthly_nav, info = {}, {}, {}
    rows = []
    for key, f in funds.items():
        df, meta = fetch_mfapi(f["code"], mf_cache, dcfg["mfapi_max_age_days"], offline, log)
        s, q = clean_daily(df, dcfg["max_gap_bdays"], dcfg["jump_flag"])
        s = s[s.index <= as_of]
        daily[key] = s
        m = monthly(s)
        # drop the partial current month if the series has not reached month-end
        monthly_nav[key] = m
        name = meta.get("scheme_name") or ""
        info[key] = {"source": "MFapi.in", "code": f["code"], "scheme_name": name, "plan": f["plan"],
                     "first": str(s.index[0].date()), "last": str(s.index[-1].date()), "rows": int(s.notna().sum()),
                     "latest_nav": float(s.iloc[-1]), "download_date": meta["download_date"],
                     "sha256": meta.get("sha256"), "holiday_fills": q["holiday_fills"],
                     "long_gaps": q["long_gaps"], "jumps": q["jumps"],
                     "negative_navs_dropped": q["negative_navs_dropped"], "splits_adjusted": q["splits_adjusted"],
                     "cagr_full": cagr(s), "ter": f["ter"]}
        rows.append([key, f["code"], name[:58], info[key]["first"], info[key]["last"], info[key]["rows"],
                     f"{info[key]['latest_nav']:.4f}", len(q["long_gaps"]), len(q["jumps"])])
        # name checks: Growth option, right plan
        nm = name.lower()
        ok_growth = ("growth" in nm or "cumulative" in nm or "etf" in nm or "bees" in nm) and "idcw" not in nm
        log.check(f"{key}: Growth option (not IDCW)", "Growth", name[:40], ok_growth, field=f"funds.{key}.code")
        if f["plan"] == "direct" and "etf" not in nm and "bees" not in nm:
            log.check(f"{key}: direct plan", "Direct", name[:40], "direct" in nm, field=f"funds.{key}.code")
        if f["plan"] == "regular" and "etf" not in nm:
            log.check(f"{key}: regular plan", "Regular", name[:40], "direct" not in nm, field=f"funds.{key}.code")
        log.check(f"{key}: no zero/negative NAV rows", 0, q["negative_navs_dropped"], q["negative_navs_dropped"] == 0,
                  severity="warn", field=f"{key}.nav")
        if q["negative_navs_dropped"]:
            log.warn(f"{key}: {q['negative_navs_dropped']} zero/negative NAV row(s) in the MFapi file were dropped "
                     f"as data errors (a NAV cannot be zero).")
        for d, fct in q["splits_adjusted"]:
            log.step(f"{key}: unit split / face-value change on {d} (NAV multiplied by {fct[1:]} overnight). "
                     f"Earlier NAVs rescaled by the same factor so returns are continuous; without this the "
                     f"history would show a fake one-day return of {pct(float(fct[1:]) - 1, 0)}.")
        if q["long_gaps"]:
            log.warn(f"{key}: {len(q['long_gaps'])} gap(s) longer than {dcfg['max_gap_bdays']} business days "
                     f"(first {q['long_gaps'][0]}); forward-filled and flagged.")
        if q["jumps"]:
            log.warn(f"{key}: daily moves above {pct(dcfg['jump_flag'], 0)} on {q['jumps'][:3]} - check for a "
                     f"scheme merger or data error.")
        stale = (as_of - s.index[-1]).days
        log.check(f"{key}: data reaches the valuation date", "≤ 10 days old", f"{stale} days", stale <= 10,
                  severity="warn", field=f"{key}.last")
    log.step(f"Fetched/cached {len(funds)} MFapi series (cache: `{mf_cache.relative_to(ROOT)}`).")
    log.section("Series", md_table(["Key", "Code", "Scheme", "First", "Last", "Rows", "Latest NAV",
                                    "Long gaps", "Jumps > 15%"], rows))

    nav = pd.DataFrame(monthly_nav)
    nav = nav[nav.index <= as_of + pd.offsets.MonthEnd(0)]
    synthetic = pd.DataFrame(False, index=nav.index, columns=nav.columns)

    # ---- synthetic back-fill for late starters ------------------------------
    for key, f in funds.items():
        src = f.get("synthetic_fill_from")
        if not src:
            continue
        first = nav[key].first_valid_index()
        proxy_r = nav[src].pct_change()
        adj = (funds[src]["ter"] - f["ter"]) / 12   # self has a different TER than the proxy
        idx = nav.index[nav.index < first]
        idx = idx[nav.loc[idx, src].notna()]
        val = nav.loc[first, key]
        filled = 0
        for d in reversed(idx):
            nxt = nav.index[nav.index.get_loc(d) + 1]
            r = proxy_r.loc[nxt]
            if pd.isna(r):
                break
            val = val / (1 + r + adj)
            nav.loc[d, key] = val
            synthetic.loc[d, key] = True
            filled += 1
        info[key]["synthetic_months"] = filled
        info[key]["synthetic_from"] = src
        info[key]["source"] = (f"MFapi.in from {first.date()}; SYNTHETIC before that (back-filled from {src} "
                               f"returns, TER-adjusted)")
        log.step(f"{key}: real data starts {first.date()}; {filled} earlier months filled from `{src}` "
                 f"returns adjusted for the TER difference ({pct(funds[src]['ter'] - f['ter'], 2)} a year). "
                 f"Marked is_synthetic.")

    # ---- Nifty 50 TRI: NSE file or derived proxy -----------------------------
    tri = load_nse_tri(ROOT / "data" / "raw" / "nse")
    if tri is not None:
        nav["nifty50_tri"] = monthly(tri).reindex(nav.index)
        synthetic["nifty50_tri"] = False
        info["nifty50_tri"] = {"source": "NSE CSV (data/raw/nse)", "derived": False}
        log.step("Nifty 50 TRI loaded from the NSE CSV in data/raw/nse/.")
    else:
        base = nav["hdfc_nifty50_direct"]
        t = np.arange(len(base)) / 12
        nav["nifty50_tri"] = base * np.exp(funds["hdfc_nifty50_direct"]["ter"] * t)
        synthetic["nifty50_tri"] = False  # DERIVED (not back-filled): flagged in info["derived"]
        info["nifty50_tri"] = {"source": "DERIVED: HDFC Nifty 50 Index Fund Direct NAV with its 0.20% TER added back",
                               "derived": True}
        log.warn("No NSE TRI file in data/raw/nse/: the Nifty 50 TRI is a DERIVED proxy (HDFC Nifty 50 index fund, "
                 "direct, with its TER added back). It differs from the real TRI by the fund's tracking error. "
                 "Download 'NIFTY 50 Total Returns Index' from niftyindices.com into data/raw/nse/ to replace it.")

    # ---- physical gold price proxy -------------------------------------------
    g = nav["sbi_gold_etf"]
    t = np.arange(len(g)) / 12
    nav["gold_price"] = g * np.exp(funds["sbi_gold_etf"]["ter"] * t)
    synthetic["gold_price"] = synthetic["sbi_gold_etf"]
    info["gold_price"] = {"source": "DERIVED: SBI Gold ETF NAV with its TER added back (domestic gold price proxy)",
                          "derived": True}
    log.step("Physical gold price = SBI Gold ETF NAV with its TER added back (derived; the ETF holds 99.5% gold).")

    # ---- CPI -----------------------------------------------------------------
    rbi = load_rbi_cpi(ROOT / "data" / "raw" / "rbi")
    if rbi is not None:
        cpi_m = monthly(rbi).reindex(nav.index).ffill()
        cpi = pd.DataFrame({"cpi_index": cpi_m, "inflation_m": cpi_m.pct_change(), "is_synthetic": False})
        cpi_meta = {"source": "RBI DBIE CSV (data/raw/rbi/cpi.csv)"}
        log.step("CPI loaded from the RBI DBIE export.")
    else:
        annual, cpi_meta = fetch_worldbank_cpi(dcfg["worldbank_cpi_url"], cache / "worldbank_cpi.json", offline)
        fill = settings["cma"]["inflation_2026_fill"]
        infl, synth = [], []
        for d in nav.index:
            a = annual.get(d.year)
            synth.append(a is None)
            infl.append((1 + (fill if a is None else a)) ** (1 / 12) - 1)
        cpi = pd.DataFrame({"inflation_m": infl, "is_synthetic": synth}, index=nav.index)
        cpi["cpi_index"] = (1 + cpi["inflation_m"]).cumprod()
        missing_years = sorted({d.year for d, s in zip(nav.index, synth) if s})
        log.step(f"CPI: World Bank annual India CPI inflation ({min(annual)}-{max(annual)}), spread evenly over "
                 f"each year's months.")
        if missing_years:
            log.warn(f"CPI for {missing_years} is not published yet: filled with {pct(fill)} a year "
                     f"(SYNTHETIC, `cma.inflation_2026_fill`).")
        log.assume("Monthly CPI is smooth within each year (annual data spread evenly). Put an RBI DBIE monthly "
                   "CPI export in data/raw/rbi/cpi.csv to replace it.")
    info["cpi"] = cpi_meta

    # ---- self-checks: direct vs regular twins --------------------------------
    for reg, dirk in (("icici_largecap_regular", "icici_largecap_direct"), ("ppfas_flexi_regular", "ppfas_flexi_direct"),
                      ("icici_baf_regular", "icici_baf_direct")):
        common = nav[[reg, dirk]].dropna()
        start = max(common.index[0], pd.Timestamp("2014-01-31"))
        gap = cagr(common[dirk], start) - cagr(common[reg], start)
        ter_gap = funds[reg]["ter"] - funds[dirk]["ter"]
        info[reg]["direct_minus_regular_cagr"] = gap
        info[reg]["direct_twin_window_start"] = str(start.date())
        log.check(f"{dirk} grows faster than {reg} by about the TER gap", f"{pct(ter_gap, 2)} ± 0.75%",
                  pct(gap, 2), abs(gap - ter_gap) <= 0.0075, severity="warn", field=f"funds.{reg}.ter")
        log.step(f"Direct vs regular since {start.date()}: {dirk} CAGR beats {reg} by {pct(gap, 2)} a year "
                 f"(catalogue TER gap {pct(ter_gap, 2)}). This is the commission the regular plan pays.")

    syn_share = {k: float(synthetic[k][nav[k].notna()].mean()) for k in nav.columns}
    rows = [[k, pct(v, 1), "back-filled", info.get(k, {}).get("source", "MFapi.in")[:90]]
            for k, v in syn_share.items() if v > 0]
    rows += [[k, "100%", "derived", info[k]["source"][:90]] for k in ("nifty50_tri", "gold_price")
             if info.get(k, {}).get("derived")]
    log.section("Synthetic (back-filled) and derived series", md_table(["Series", "Share of months", "Kind", "How"], rows)
                if rows else "No synthetic months.")
    for k, v in syn_share.items():
        info.setdefault(k, {})["synthetic_share"] = v

    store = PriceStore(nav, synthetic, cpi, info)
    paths = store.save(cache)
    last_day = max(pd.Timestamp(i["last"]) for k, i in info.items() if "last" in i)
    if last_day < nav.index[-1]:
        log.assume(f"The last row ({nav.index[-1].date()}) is a partial month holding NAVs up to {last_day.date()} "
                   f"(the valuation date). Back-tests end there; the Monte Carlo history uses full months only.")
    info["_last_partial_month"] = str(nav.index[-1].date()) if last_day < nav.index[-1] else None
    log.output(f"Monthly store ({nav.index[0].date()} to {nav.index[-1].date()}, {len(nav.columns)} series) saved "
               f"to `{paths['nav']}`; synthetic flags and CPI alongside.")
    out = {"as_of": str(as_of.date()), "files": paths, "series": info, "synthetic_share": syn_share,
           "first_month": str(nav.index[0].date()), "last_month": str(nav.index[-1].date())}
    if run_dir is not None:
        save_json(run_dir / "a3_market_data.output.json", out)
    return store, out, log
