# Finance primer

The finance this project uses, in plain words, with the place in the code where each idea lives.

## 1. Regular vs direct plans, and TER

Every mutual fund has two versions of the same portfolio. The **regular plan** pays the distributor (the
advisor) a yearly **trail commission** out of the fund's assets; the **direct plan** does not. The difference
shows up in the **TER** (total expense ratio), the yearly fee taken out of the NAV every day. ICICI Large Cap
regular charges about 1.6% a year, the direct plan about 0.9%; the 0.7% gap is mostly the advisor's trail.
`products/funds.yaml` lists both with a `direct_twin`; the commission meter (`agents/addons/commission_meter.py`)
uses the gap.

A fee of 0.7% a year sounds small, but over 20 years it compounds to about 13% less money.

## 2. Index funds and the TRI

An index fund buys the Nifty 50 and charges very little (0.2%). The fair yardstick is the **Total Return Index**
(TRI), which assumes dividends are reinvested; the usual price index ignores them and understates returns by
about 1-1.5% a year (decision D5). An active fund adds **alpha** (return above the index, after fees) if the
manager is good. In India most large-cap active funds lag the index after fees over 10 years (S&P SPIVA India),
which is why the model's base case uses zero alpha and reports the alpha at which the answer flips.

## 3. Capital gains tax (FY 2026-27, Income-tax Act 2025)

| What | Held | Tax |
|---|---|---|
| Equity funds (≥ 65% Indian shares) | > 12 months: long-term | 12.5% on gains above ₹1.25 lakh a year |
| Equity funds | ≤ 12 months: short-term | 20% |
| Debt funds bought after 1 Apr 2023, FDs | any | added to income, taxed at your slab |
| Gold (physical, ETF) | > 24 / 12 months | 12.5% |

Plus a 4% cess on the tax, and a **surcharge** at high incomes (capped at 15% on equity gains).

- **Per lot (D4).** A SIP buys a new lot every month, and each lot has its own date and price. Selling today
  sells old lots (long-term) and young ones (short-term, maybe with an exit load) together. `agents/a01_intake.py`
  creates the lots; `agents/a05_costs.py` taxes each one.
- **The ₹1.25 lakh exemption** is per person per financial year (April-March), shared by all equity sales in
  date order. This is why selling over several years (the exit calendar) can cut tax: each year gives a new
  ₹1.25 lakh. **Harvesting** means selling and re-buying each March just to use it.
- **Grandfathering.** For shares or equity funds bought before 1 Feb 2018, the cost is raised to the 31 Jan 2018
  value (if higher), so gains made before LTCG tax existed stay tax-free.
- **Marginal tax.** The tax caused by a sale = tax(income + sale) − tax(income). This one formula handles slabs,
  the ₹12 lakh rebate (not available on special-rate gains), surcharge and marginal relief (`agents/a02_tax.py`).

## 4. Exit loads and other switching costs

An **exit load** is a fee (often 1%) for selling within a year of buying. Plus stamp duty (0.005% on buying),
STT on equity sales, an FD's **premature withdrawal penalty** (about 1%), and the jeweller's **buy-back
discount** on physical gold. `agents/a05_costs.py` adds them up in a **waterfall**: gross value → each cost →
money actually reinvested.

## 5. Break-even, done honestly (D14)

**Naive break-even** = cost of switching ÷ yearly fee saving. It is misleading, because most of the "cost" is
capital-gains tax the stayer would also pay when they eventually sell; the switcher just pays it earlier.

**Liquidation break-even** compares two futures, each cashed out completely with all taxes paid: "switch now,
sell in month *t*" vs "stay, sell in month *t*". The first month the switch is ahead (and stays ahead) is the
honest break-even. For the brief's investor the naive figure is years; the liquidation figure is months.

## 6. Endowment policies

A traditional LIC endowment mixes a small life cover with a low-return savings plan (often 4-6% a year).
Surrendering early returns only the **surrender value**, which is usually below what the premiums would have
grown to. The model values the policy three ways (`agents/a04_products.py`): its **IRR** from today, the
**value of keeping it** (future maturity minus future premiums, discounted), and the **life cover** that
disappears, which a switch must buy back with a **term plan** (D9). Maturity proceeds are tax-free when the
premium is under 10% of the sum assured.

An important point: a policy's past is a **sunk cost**. What matters is the return *from today*. B's and D's
policies are near maturity, so their return from here is high (7% and 18%), and surrendering them would be a
mistake even though the policies were poor buys.

## 7. FDs vs debt funds

FD interest is taxed every year at your slab, even if you don't withdraw it. Since April 2023, debt-fund gains
are also taxed at your slab, but only when you sell. At a 30% slab a 7% FD keeps 4.82%. A debt fund
mainly gains from deferral and a slightly higher yield, so switching a large FD is marginal and best done at
maturity (no penalty). The exit calendar does exactly that.

## 8. Monte Carlo (D6, D7, D16)

One forecast is fragile. The model instead plays 20,000 possible futures, month by month, from today to age 90.
Each future is built by **block bootstrap**: it picks 12-month blocks of real history (2010-2026: equity, active
fund, hybrid, debt, liquid, gold and inflation together) and strings them together. That keeps real crashes and
the link between asset classes. Each series is then shifted so its long-run average matches
`config/settings.yaml`. As a check, the same is run with a Student-t model (fat tails, no history).

The model reports **percentiles**: P50 is the middle future; **P10** is a bad one (only 1 in 10 is worse). Plans
are judged on P10 because people care more about avoiding the bad case than winning the good one. **Ruin** =
the share of futures where liquid money cannot pay the month's spending before 90.

Everything is in **real** rupees (today's prices, CPI-deflated) and **after tax**: what you could spend today.

## 9. Pensions (persona B)

- **OPS** (old pension scheme): a defined benefit, 50% of the last salary for life, rising with dearness
  allowance (inflation). Very valuable. Employees who joined before 2005 may have a claim to it.
- **NPS**: defined contribution (10% employee + 14% government), invested in markets; at 60, 60% can be taken as
  a tax-free lump sum and 40% must buy an annuity (taxable).

The model runs both (D19), because B's pension changes how much risk he can take with the rest.

## 10. Old vs new tax regime

The new regime has lower slab rates and almost no deductions; the old one allows 80C (₹1.5 lakh: PPF, ELSS, LIC
premiums), 80D, home-loan interest and more. Surrendering an LIC policy loses its 80C deduction only in the
old regime. `agents/addons/regime_compare.py` computes both and the deduction at which the old regime would win.
