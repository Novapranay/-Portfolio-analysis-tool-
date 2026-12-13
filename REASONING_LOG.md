# Reasoning and decision log

This is the running log of every modelling decision, assumption and open question, so you can check the
reasoning behind each number. D1-D12 come from the approved planning doc (Reasoning and Decision Log);
D13 onwards were made while building, each with the reason and the alternative rejected.

Each run also writes one `*.thinking.md` per agent in `runs/<batch>/<case>/`, with its inputs, its
assumptions, its steps, its checks (PASS/FAIL) and a validation checklist for you to tick by hand.

## Decisions from the planning doc

| # | Decision | Choice | Why | Rejected |
|---|---|---|---|---|
| D1 | What an "agent" is | Deterministic Python module with typed input/output and a thinking log | Money figures must be reproducible and checkable by hand | LLM agents doing the maths |
| D2 | Where tax rules live | YAML rulebook per tax year, each rule with a source and a status | Rules change every Budget; a file edit is safer than a code edit | Rates hard-coded in functions |
| D3 | Tax year | FY 2026-27 (Income-tax Act, 2025) main; FY 2025-26 kept for comparison | The switch happens in FY 2026-27 | FY 2025-26 only |
| D4 | Unit of tax calculation | Each purchase lot (each SIP instalment) | Exit load and holding period are per instalment | One cost basis per fund |
| D5 | Index benchmark | Nifty 50 Total Return Index | The price index ignores dividends (~1-1.5% a year) | Price index |
| D6 | Monte Carlo engine | Block bootstrap of monthly returns; Student-t as a check | Keeps crashes, fat tails, correlations | Normal returns only |
| D7 | Paths | **20,000** (brief: at least 2,000; planning doc said 5,000) | Measured: at 5,000 paths the P10 at 80 for the 19-year-old moved ±5-6% between seeds (61-year horizon, very wide spread). At 20,000 it is about half that, and each run takes seconds. Every objective now carries a 95% Monte Carlo interval, and the seed check compares against that error | 2,000 / 5,000 |
| D8 | Withdrawal rule | Inflation-adjusted fixed spending from retirement (guardrails variant: **not built yet**, see open items) | Easy to explain | US 4% rule |
| D9 | Lost guarantees | Valued explicitly and replaced with a priced term plan | A switch that drops life cover is not comparable otherwise | Ignoring insurance |
| D10 | Partial switches | A fixed menu of strategies, not an optimiser | Each strategy fits in one sentence | Numerical optimiser |
| D11 | Front end | Streamlit | Matches your skills | Excel |
| D12 | Regime for P0 | New regime main; old regime run alongside (case `p0_old`) | New is the default; old matters for 80C | One regime only |

## Decisions made while building

| # | Decision | Choice | Why | Rejected |
|---|---|---|---|---|
| D13 | SIP lots when only the total cost is known | Equal monthly instalments over the stated SIP dates, with one constant growth rate solved by bisection so lots add up exactly to today's value and cost | Gives each lot a realistic date and gain; reconciles to the rupee | One lump sum at the average date |
| D14 | Break-even | Report **both** naive (cost ÷ yearly fee saving) and liquidation basis (both sides cashed out, all taxes paid); decide on the second. Break-even = the month from which the switch **stays** ahead for the rest of the 30-year horizon | The tax paid to switch is mostly tax the stayer pays later anyway; naive overstates the cost. "First month ahead" gave P0's gold a 1-month break-even although the ETF ends ₹1 lakh behind | Naive only; first crossing |
| D15 | Tax of a sale | Tax(base income + sale) − tax(base income), with the ₹1.25 lakh exemption shared per FY in date order | Captures slabs, surcharge (capped at 15% on equity gains), marginal relief, cess and the rebate in one place | Flat 12.5% |
| D16 | Monte Carlo means | Historical shape (bootstrap), long-run means shifted to the assumptions in `config/settings.yaml` | 2010-2026 returns were one draw of history; the means are a choice you can see and change | Raw history |
| D17 | Strategies | stay, advisor full switch, new money only, selective switch (per-holding break-even), tax-smart (exit calendar + harvesting), chunked (B), same funds in direct plans (D33). Selective and tax-smart send new savings to the direct plan of the advisor's proposal; same-funds-direct keeps today's savings direction in direct plans | Each is one sentence a client understands | More variants |
| D18 | Active fund return | Index + historical residual (de-meaned) + alpha; alpha 0 in the base case, ±1% sensitivity, and the flip point found by bisection | Most Indian large-cap active funds lag the index after fees (SPIVA); we cannot know which ones will win | Use the fund's own past alpha |
| D19 | Persona B pension | Two cases: OPS (likely, after the Nov 2026 MP High Court order) and NPS (comparison) | Pranay confirmed he joined before 2005 (Q14) | One scenario |
| D20 | Fair comparison | Same money out of pocket in every strategy: a surrendered policy's premium is invested instead (minus the term premium); a maturing policy's payout goes to the direct plan of the proposed fund | Otherwise a strategy can win just by spending less or investing more | Ignoring premiums |
| D21 | Future tax rules | Today's rules, with slabs and the ₹1.25 lakh exemption rising with inflation (rates computed on today's-rupee incomes) | Frozen nominal slabs over 45 years would push everyone into 30% | Frozen nominal slabs |
| D22 | Wealth measure | After-tax liquidation value of financial assets in today's rupees; house/plot reported separately | Stay keeps unrealised gains (deferred tax); comparing gross values would flatter it | Gross value |
| D23 | Endowment surrender cost | Cash cost = none beyond the surrender value; shortfall vs the PV of the paid-up value and the forfeited bonuses are shown as non-cash costs; the projections include the bonuses "stay" keeps | Avoids counting lost bonuses twice | Subtracting lost bonuses in the waterfall |
| D24 | Our own strategies | Use direct plans and keep the persona's liquidity reserve in a liquid fund; the advisor's strategies use exactly what was proposed | A recommendation must pass its own gates by construction | Copying the advisor's regular plans |
| D25 | Liquidity gate | Measured after every switch planned in the next 2 years, not on day one | A plan must not look liquid just by moving the FD in month 6 | Day-one liquidity |
| D26 | Market data clean-up | One-day NAV ratios near a power of 10 are unit splits / face-value changes and are rescaled; real jumps are only flagged | HDFC Liquid (×100, Aug 2015), SBI Gold ETF (÷100, Jan 2022) and Gold BeES (÷100, Dec 2019) would otherwise show ±99% returns | Dropping the rows |
| D27 | Base income for marginal rates | Persona income **plus** interest the current FDs/NSC/SCSS/savings earn | D's ₹1.8 crore of FDs pays ~₹13.5 lakh a year; ignoring it showed a 0% rate | Salary only |
| D28 | Grandfathering in projections | Stay's cost basis for tax = grandfathered cost (31 Jan 2018 value) for pre-Feb-2018 lots | Otherwise "stay" pays too much tax and the switch looks better | Original cost |
| D29 | No strategy passes the ruin gate | Pick the strategy with the lowest ruin among those that keep liquidity and life cover, and solve for the spending that would pass | The honest answer for D is "spend less", not "buy product X" | Fewest failed gates |
| D30 | Tax rate in the wealth measure | Unrealised gains are valued as if drawn down at the pace of one year's retirement spending, on top of that age's base income (P0 retired: 13% on equity gains, ~0% on debt gains under the ₹12 lakh rebate; working: 13% and 31.2%) | Tried twice before settling: (1) the next-rupee rate (0% for a retiree) made equity wealth jump at 60 and flattered "stay"; (2) "all cashed out in one year" (₹25 lakh of gains) taxed a retiree's debt-fund gains at 31.2% while the FD's interest was taxed at ~0%, which wrongly flipped P0's FD verdict to "never". A retiree really draws gradually | Next-rupee rate; one-year cash-out |
| D31 | What counts as a "flip" in the sensitivities | Only a change of advice: stay ↔ change, the pick failing a gate its rival passes, or the pick falling more than the 2% tie band behind. A close variant edging ahead inside the tie band is reported as a near-tie | Counting near-ties made the 19-year-old's answer look fragile when the advice (switch to direct plans) never changed | Any change of pick |
| D32 | Fat-tail (Student-t) check | Compare the best strategy by the same rule as the decision (ruin limit first, then wealth, ties within 2%) | Comparing wealth alone flagged D, whose decision is made on the chance of running out | Highest wealth only |
| D33 | A "keep the manager" option | New strategy `same_fund_direct`: the tax-smart plan, except each regular-plan fund (fee gap ≥ 0.25%) moves to its own direct plan instead of the proposed index fund. A9 finds the alpha at which it beats the index | The back-test showed PPFAS Flexi Cap beat the Nifty 50 by ~4.8% a year and ICICI Large Cap by ~2%; the advisor's index switch is a bet that this stops. Without this option the menu forced a choice between paying the trail and betting against the manager | Only the advisor's targets |

## Assumptions (change them in the YAML files)

| Area | Value | File | Status |
|---|---|---|---|
| Valuation date | 13 Dec 2026 | `config/settings.yaml` | fixed |
| Equity / hybrid / debt / liquid / gold / arbitrage (gross, a year) | 11.5% / 9.5% / 7.25% / 6.25% / 8% / 6.5% | `config/settings.yaml` | approximate |
| Inflation | 5% (RBI target 4% ± 2%) | `config/settings.yaml` | approximate |
| Active alpha | 0% base (history of the stand-in fund: about +2% gross) | `config/settings.yaml` | choice, tested |
| Unlisted shares (E) | 14% with +30% extra volatility | `config/settings.yaml` | approximate |
| Risk-free rate for guarantees | 6.5% | `config/settings.yaml` | approximate |
| CPI 2026 | 3.5% (World Bank has no 2026 figure yet) | `config/settings.yaml` | **synthetic**, labelled |
| Nifty 50 TRI | Derived: HDFC Nifty 50 direct NAV + its TER | A3 | **derived**, labelled; replace with the NSE file |
| Bharat Bond 2030 before 2020, Gold BeES before Nov 2016 | Back-filled from proxies, TER-adjusted | A3 | **synthetic**, labelled |
| TERs other than the brief's two | Approximate factsheet values | `products/funds.yaml` | to verify |
| Exit loads | Typical scheme values | `rules/exit_loads.yaml` | to verify |
| FD premature penalty | 1% of the deposit | personas | approximate |
| Gold buy-back / storage | 3% / ₹3,000 a year (P0) | personas | approximate |
| Term premiums, commissions | Approximate | personas, `agents/addons/commission_meter.py` | to verify |
| Persona numbers not in the brief | Marked `(assumption)` in each persona YAML | `personas/` | assumptions |

## Open questions and items

- Q2 (FY 2026-27 vs FY 2025-26 rules): both rulebooks exist; rates used here are identical, only the Act changed.
- Q4 (endowment sum assured, bonus history): assumed values reproduce the brief's ~5% (4.97%); replace with the real illustration.
- Q8 (3% materiality): kept at 3%.
- Q9 (public repo): not yet decided; nothing has been pushed.
- Q14: **answered** - B joined before 2005, so OPS is the main case and NPS the comparison.
- Guardrails withdrawal variant (D8): not built yet.
- Many tax rules are `partly_checked` / `to_verify` against the Act text; the auditor lists the ones each run used.
- NSE TRI and RBI CPI are manual downloads (see `data/raw/*/README.md`); until then the derived/World Bank series are used and labelled.

## Findings from the final run (`runs/final/RESULTS.md`, 20,000 paths)

| Case | Answer | P10 wealth at 80: stay → pick | Answer changes if |
|---|---|---|---|
| P0 (brief) | Tax-smart switch: index fund, surrender the policy, FD at maturity; **keep the gold** | ₹1.34 Cr → ₹1.83 Cr | the active fund keeps > 0.67% a year of alpha (then keep it, in the direct plan) |
| P0, old regime | Same | ₹1.34 Cr → ₹1.79 Cr | same |
| A, 19 | Tax-smart switch to the index | ₹76 L → ₹1.88 Cr | PPFAS keeps > 0.45% alpha (then PPFAS direct) |
| B, OPS | **Stay**; do not surrender the LIC policy | ₹93.2 L | never in the tested range |
| B, NPS | **Stay** | ₹58.2 L | never |
| C, 36 | Tax-smart switch of the fund; the FD move is a close call | ₹7.51 Cr → ₹9.60 Cr | inflation +1%, retire 3 years earlier or LTCG 15% (then also move the FD); alpha > 0.12% (keep PPFAS direct) |
| D, 60 | No product fix exists. Least bad: same funds in direct plans + FD on the calendar (ruin 80% → 32%) | ₹44.7 L → ₹49.7 L | spend about ₹13.3 lakh a year instead of ₹18 lakh |
| E, VC | Tax-smart switch; keep the liquid fund as is | ₹13.65 Cr → ₹18.89 Cr | the active fund keeps > 1.03% alpha |

What a judge should take away (each is in the thinking logs with its numbers):

- **The naive break-even is misleading.** P0's switch costs ₹1.65 lakh (₹1.39 lakh of it tax). Naive: 8.7 years. Liquidation basis: 5 months, because the stayer owes most of that tax later anyway.
- **The index switch is a bet against the manager, and history says the managers won.** In every 10-year window since 2013, ICICI Large Cap (regular) beat the Nifty 50 index fund and PPFAS Flexi Cap beat it by about 4.8% a year. The base case still uses zero future alpha (SPIVA India: most active funds lag; these two are survivors), so the advice depends on that assumption. The tool reports the alpha at which keeping the same fund in its direct plan wins: 0.67% (P0), 0.45% (A), 1.03% (E). The honest advice: **leave the regular plan either way**, and pick index vs direct-active by how much you believe in the manager.
- **Some proposed switches never pay:** physical gold → gold ETF (the ETF's 0.8% fee exceeds the 0.6% locker cost); E's liquid regular → direct (0.1% fee saving vs slab tax now); surrendering B's and D's LIC policies (they return 7.2% and 18% tax-free from here because the bonuses come at maturity, even though the back-test, which cannot see that, favours switching).
- **Low-bracket investors should be careful with "FD → hybrid fund".** B's income is under the ₹12 lakh rebate, so his FD interest is effectively tax-free; at the P10 objective a sure 7% beats a volatile hybrid. The advisor's regular-plan proposal fails the liquidity gate too.
- **D's problem is spending, not products.** ₹18 lakh a year from about ₹2.8 crore of mostly FD money runs out in 80% of futures. The best product mix cuts that to 32%; only spending about ₹13.3 lakh a year meets the 5% limit.
- **The regime does not change P0's answer.** Both regimes tax his next rupee at 31.2% and 80C is already full without the policy; the new regime saves him ₹1.95 lakh a year in income tax.

Limits we know about:
- Zero alpha is a choice, not a fact; the flip points show how much it matters.
- The Nifty 50 TRI and gold price are derived from fund NAVs until the NSE/RBI files are added; two back-filled series are synthetic (labelled).
- Return assumptions are approximate; ±2% equity and ±1% inflation sensitivities are reported.
- Tax rules marked `to_verify` in the rulebook have not been checked against the Act's text.
- Withdrawals are fixed in real terms; the guardrails variant (D8) is not built.
- One ICICI BAF NAV of zero (2007) is dropped with a warning; it is the only audit warning left in every case.

## Build log

- 13 Dec 2026: rulebooks (FY 2026-27, FY 2025-26), 15 hand-worked tax cases, A1-A11, engine, add-ons (exit calendar, regime comparison, commission meter, proposal PDF), Streamlit app, runner.
- Bugs found by the checks and fixed: unit splits in three NAV series (D26); interest missing from the base income (D27); grandfathering missing in stay's projection (D28); an FD sold mid-year left its accrued-interest tax behind as a negative balance; liquidity measured on day one (D25); the tax-smart plan kept the FD's interest in its tax base for life after moving the FD; after-tax wealth jumped at retirement because the one-shot cash-out was taxed at a retiree's 0% next-rupee rate (D30).
- 14 Dec 2026: Monte Carlo raised to 20,000 paths with 95% intervals (D7); break-even redefined as "stays ahead" (D14); near-ties no longer called flips (D31); the fat-tail check uses the decision rule (D32); the wealth-measure tax rate settled on drawdown pace (D30); new "same funds, direct plans" strategy and the keep-the-manager flip point (D33). Final run: all 8 cases pass the audit.
