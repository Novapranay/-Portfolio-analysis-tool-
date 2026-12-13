# Portfolio Transition Intelligence

*IITGN Finance Club ("Annuity") capstone, India edition. Educational model, **not investment advice**.*

An advisor tells an investor: "sell your old products and move into my new ones." This tool answers the question
an honest advisor should ask first: **is the switch worth it, after every cost, tax and lost guarantee, and in
which futures does it go wrong?** It works on six investors (the brief's Pune investor plus five personas), under
the FY 2026-27 tax rules (Income-tax Act, 2025), on real fund NAVs.

## Quick start

```bash
pip install -r requirements.txt
python -m pytest -q                              # 47 tests, about a minute
python run.py --persona p0 --quick               # one investor, fast (a few minutes)
python run.py --all                              # all 8 cases, 20,000 paths each (long: run it once)
streamlit run app.py                             # browse the latest run
```

The first run downloads NAVs from MFapi.in into `data/cache/` (no API key). After that, `--offline` uses the cache.
Each run writes `runs/<batch>/<case>/` and points `runs/LATEST` at it.

The dashboard reads those files and recomputes nothing, so it always shows the audited numbers. Open one case directly with `?case=d` (any case id) on its address. Its look follows the [unslop](https://github.com/heydamir/unslop) design guide by Damir Sokolovsky (@heydamir, CC BY 4.0): neutral surfaces, one ink accent, IBM Plex type, and every key figure shown as "stay → recommendation". The design notes are at the top of `app.py`; the theme is in `.streamlit/config.toml`.

## The cases

| Case | Who | Main question |
|---|---|---|
| `p0` | Brief's Pune investor, 45, 30% slab, new regime | Advisor's full switch: active fund → index, endowment → hybrid, FD → target-maturity, gold → ETF |
| `p0_old` | Same, old tax regime | Does the regime change the answer? |
| `a` | Student, 19 | Small sums, a long horizon, regular → direct plans |
| `b_ops` | MP government teacher, 43, joined before 2005: **old pension (likely)** | LIC policy and FDs, an advisor pushing regular-plan hybrids, investing in chunks |
| `b_nps` | Same teacher on **NPS** (comparison) | Does the pension change the answer? |
| `c` | Real-estate entrepreneur, 36 | Lumpy income, property-heavy, FDs |
| `d` | Retired entrepreneur, 60, family-business income | Spending from savings, ₹1.8 crore in FDs, an LIC policy maturing in 2027 |
| `e` | VC partner, 40 | Unlisted shares, high income, liquid funds |

Every number in a persona that the brief did not give is marked `(assumption)` in `personas/<id>.yaml`.

## How it works: 11 agents and an orchestrator

Each agent is a plain Python module (no AI inside: every number is reproducible and checkable by hand). It
reads typed inputs, writes `<agent>.output.json`, and writes `<agent>.thinking.md` with its inputs,
assumptions, steps, checks (PASS/FAIL) and a checklist for you to verify by hand.

| Agent | File | Job |
|---|---|---|
| A1 Intake | `agents/a01_intake.py` | Validate the persona; split SIPs into dated lots that reconcile to the rupee |
| A2 Tax | `agents/a02_tax.py` + `rules/*.yaml` | Slabs, rebate, surcharge, cess, LTCG/STCG, grandfathering, ₹1.25 lakh exemption per FY |
| A3 Market data | `agents/a03_market_data.py` | Real NAVs (MFapi.in), CPI (World Bank / RBI), Nifty TRI; cleaning, splits, synthetic labels |
| A4 Products | `agents/a04_products.py` | One model per product type: exit value, guarantees, IRR, life cover |
| A5 Costs | `agents/a05_costs.py` | Switch-today waterfall, tax per lot, naive and liquidation break-even |
| A6 Back-test | `agents/a06_backtest.py` | Every start month, 1/3/5/10-year windows: did the switch win? |
| A7 Monte Carlo | `agents/a07_montecarlo.py` + `agents/engine.py` | 20,000 paths, monthly, after tax, to age 90; block bootstrap + Student-t check |
| A8 Strategy | `agents/a08_strategy.py` | Builds 5-7 strategies per persona (incl. "same funds, direct plans") and their gates |
| A9 Recommender | `agents/a09_recommender.py` | Picks by a fixed rule; sensitivities and flip points |
| A10 Auditor | `agents/a10_auditor.py` | Re-checks totals, gates and dominance; lists unverified tax rules; pass/fail |
| A11 Reporter | `agents/a11_reporter.py` | Figures, `report.md`, one-page `proposal.pdf` |

Add-ons (`agents/addons/`): **tax-smart exit calendar**, **old vs new regime**, **advisor commission meter**, and the
**one-page client proposal**.

### The outcome rule (fixed before looking at results)

1. **Gates.** Chance of running out of money by 90 ≤ the persona's limit; liquid money ≥ the persona's months of
   expenses (after planned switches); life cover not lower than before (up to the need).
2. **Objective.** Highest P10 real after-tax wealth at 80 (the 1-in-10 bad future, in today's rupees).
3. **Materiality.** Anything other than "stay" must beat it by 3%.
4. **Tie band.** Within 2%: shorter break-even, then less tax today.
5. **Checks.** Not dominated; same answer under sensitivities, a second seed and a Student-t model.

## Where to change things

| What | File |
|---|---|
| Tax rates and rules (with sources) | `rules/tax_FY2026-27.yaml` |
| Exit loads | `rules/exit_loads.yaml` |
| Funds: scheme codes, TERs, direct twins | `products/funds.yaml` |
| Return assumptions, paths, seed, outcome rule | `config/settings.yaml` |
| Investors | `personas/*.yaml` |

## Data honesty

- **Real:** 19 MFapi.in NAV series (2006-2026); World Bank CPI to 2025.
- **Derived (labelled):** Nifty 50 TRI = HDFC Nifty 50 index fund NAV + its TER; gold price = SBI Gold ETF NAV + TER.
  Replace with the NSE/RBI files (see `data/raw/*/README.md`).
- **Synthetic (labelled):** CPI 2026 (3.5%); Bharat Bond 2030 before its launch; Gold BeES before Nov 2016.
  Every back-test window reports its synthetic share; the auditor warns when it is above zero.
- **Fixed in the data:** three unit splits (HDFC Liquid 2015, Gold BeES 2019, SBI Gold ETF 2022) and one zero NAV.

## Read next

- `REASONING_LOG.md`: every decision (D1-D33), assumption, open question and the honest findings.
- `docs/FINANCE_PRIMER.md`: the finance behind the model, in plain words.
- `runs/<batch>/RESULTS.md`: one table across all cases (pick, wealth, chance of running out, tax today, what flips it).
- `runs/LATEST` → `<case>/report.md`, `proposal.pdf` and the `*.thinking.md` logs.
- `python run.py --report-only <batch>` redraws figures, reports and proposals from a saved run without rerunning the simulation.
- Only `runs/final` (the submitted run) is committed. `python run.py --all --batch <name>` rebuilds a batch in about 30 minutes at 20,000 paths; the NAV cache (`data/cache/`) is re-downloaded from MFapi.in on the first run.
