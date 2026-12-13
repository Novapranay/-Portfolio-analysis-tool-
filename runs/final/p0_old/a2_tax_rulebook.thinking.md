# A2 Tax Rulebook · run `final/p0_old` · 2026-12-14

## 1. Inputs received
- Rulebook `tax_FY2026-27.yaml` version 2026-12-13.1 (sha 2bdbeb20ab6261c8); comparison rulebook `tax_FY2025-26.yaml`.
- Persona p0: regime under test = **old**, age 45, income salary ₹30,00,000.

## 2. Assumptions made
- Sales in later financial years (FY 2027-28 onwards) are taxed with these same rules. That is an assumption: every Budget can change them. *(set in `rules/tax_FY2026-27.yaml`)*
- Losses are not set off across categories (no persona sells at a loss in the base case).
- New-regime marginal relief on the ₹12 lakh rebate is applied to slab tax only.
- Base income for marginal rates = persona income + interest the current FDs/NSC/SCSS/savings earn this year (₹70,000); interest is slab income every year.

## 3. Reasoning steps
1. Ran 15 hand-worked cases from `tests/tax_cases.csv` through `annual_tax`; 15 match to the rupee.
2. Brief hand case (₹9,00,000 long-term equity gain, salary ₹30 lakh): FY 2026-27 tax ₹1,00,750; FY 2025-26 rulebook gives ₹1,00,750. Budget 2026 changed no rate used here, so the two agree; what changed is the Act (1961 -> 2025).
3. Persona's yearly tax today: new regime ₹4,97,640, old regime ₹6,92,640 (old-regime deductions counted: ₹1,75,000).
4. Marginal rates now (tax on the next ₹10,000, incl. surcharge and cess): slab 31.2%, stcg_equity 20.8%, ltcg_equity 13.0%, ltcg_other 13.0%.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Tax case T01 | ₹1,00,750 | ₹1,00,750 | PASS |
| Tax case T02 | ₹0 | ₹0 | PASS |
| Tax case T03 | ₹78,000 | ₹78,000 | PASS |
| Tax case T04 | ₹10,400 | ₹10,400 | PASS |
| Tax case T05 | ₹20,800 | ₹20,800 | PASS |
| Tax case T06 | ₹0 | ₹0 | PASS |
| Tax case T07 | ₹9,750 | ₹9,750 | PASS |
| Tax case T08 | ₹6,70,800 | ₹6,70,800 | PASS |
| Tax case T09 | ₹52,000 | ₹52,000 | PASS |
| Tax case T10 | ₹22,65,120 | ₹22,65,120 | PASS |
| Tax case T11 | ₹93,34,812 | ₹93,34,812 | PASS |
| Tax case T12 | ₹62,400 | ₹62,400 | PASS |
| Tax case T13 | ₹11,75,200 | ₹11,75,200 | PASS |
| Tax case T14 | ₹39,000 | ₹39,000 | PASS |
| Tax case T15 | ₹0 | ₹0 | PASS |
| Hand case ₹9L LTCG = ₹1,00,750 | ₹1,00,750 | ₹1,00,750 | PASS |
| Surcharge on equity gains at most 15% | <= 14.95% | 13.00% | PASS |

## 5. Output summary
- `TaxBook` object handed to A4-A9; rates above saved in `a2_tax_rulebook.output.json`.

## 6. Warnings and open issues
- 27 of 27 rules are not yet 'verified' against the Act text (status counts: {'to_verify': 16, 'partly_checked': 11}). Results are only as good as these rules; the auditor lists the ones each run actually used.

## Hand-worked cases
| Case | What it tests | Expected | Got |  |
|---|---|---|---|---|
| T01 | Brief hand case: 9L equity LTCG on top of 30L salary | ₹1,00,750 | ₹1,00,750 | PASS |
| T02 | New regime: taxable income exactly 12L is fully rebated | ₹0 | ₹0 | PASS |
| T03 | New regime: taxable 13L | ₹78,000 | ₹78,000 | PASS |
| T04 | New regime marginal relief just above 12L | ₹10,400 | ₹10,400 | PASS |
| T05 | Rebate never reduces STCG tax | ₹20,800 | ₹20,800 | PASS |
| T06 | Student: unused basic exemption absorbs STCG | ₹0 | ₹0 | PASS |
| T07 | Student: big LTCG partly absorbed by shortfall | ₹9,750 | ₹9,750 | PASS |
| T08 | Old regime salaried 30L with 80C and 80D | ₹6,70,800 | ₹6,70,800 | PASS |
| T09 | Old regime senior: pension plus FD interest with 80TTB | ₹52,000 | ₹52,000 | PASS |
| T10 | New regime business 80L: 10% surcharge | ₹22,65,120 | ₹22,65,120 | PASS |
| T11 | New regime 2.5Cr salary: 25% surcharge on slab but 15% cap on LTCG | ₹93,34,812 | ₹93,34,812 | PASS |
| T12 | Debt-fund gain at slab on top of 30L salary | ₹62,400 | ₹62,400 | PASS |
| T13 | Marginal relief at the 50L surcharge threshold | ₹11,75,200 | ₹11,75,200 | PASS |
| T14 | Gold long-term gain at 12.5% (no exemption) | ₹39,000 | ₹39,000 | PASS |
| T15 | Old regime rebate at 5L taxable | ₹0 | ₹0 | PASS |

## Rules in the rulebook
| Rule id | What | Status | 1961 section | Source |
|---|---|---|---|---|
| NR_SLABS | New regime slab rates (default regime). Income here = taxable income after the standard de | partly_checked | 115BAC | https://www.business-standard.com/budget/news/budget-2026-ltcg-tax-rates-unchanged-for-fy27-fm-sitharaman-126020100424_1.html |
| NR_STD_DEDUCTION | Standard deduction from salary or employer pension, new regime | partly_checked | 16(ia) | https://www.hdfc.bank.in/blogs/union-budget/budget-2026-27-income-tax-act-2026-tax-slabs-stt |
| NR_REBATE | Rebate (old 87A) in the new regime: tax on slab income is nil when total income is up to 1 | partly_checked | 87A | https://www.hdfc.bank.in/blogs/union-budget/budget-2026-27-income-tax-act-2026-tax-slabs-stt |
| OR_SLABS | Old regime slab rates by age (60-79 = senior, 80+ = super senior) | partly_checked | First Schedule | https://newsable.asianetnews.com/amp/business/income-tax-slabs-fy-2026-27-new-and-old-regime-rates-after-budget-2026-articleshow-qfyug0k |
| OR_STD_DEDUCTION | Standard deduction from salary or employer pension, old regime | partly_checked | 16(ia) | https://cleartax.in/s/income-tax-slabs |
| OR_REBATE | Rebate (old 87A) in the old regime: up to 12,500 when total income is up to 5 lakh. Not av | to_verify | 87A |  |
| OR_DEDUCTION_CAPS | Caps on the common old-regime deductions (Chapter VI-A and house property) | to_verify | 80C, 80CCD(1B), 80D, 80TTA, 80TTB, 24(b) |  |
| SURCHARGE | Surcharge on income tax for high incomes. Rate depends on total income. New regime is capp | to_verify | Finance Act, Part I of First Schedule | https://cleartax.in/s/income-tax-surcharge |
| CESS | Health and Education Cess on (tax + surcharge) | partly_checked |  | https://www.hdfc.bank.in/blogs/union-budget/budget-2026-27-income-tax-act-2026-tax-slabs-stt |
| CG_EQUITY_LT | LTCG on listed equity shares and equity-oriented funds (65%+ in Indian equity) held more t | partly_checked | 112A | https://www.business-standard.com/budget/news/budget-2026-ltcg-tax-rates-unchanged-for-fy27-fm-sitharaman-126020100424_1.html |
| CG_EQUITY_ST | STCG on listed equity shares and equity-oriented funds held 12 months or less | partly_checked | 111A | https://www.hdfc.bank.in/blogs/union-budget/budget-2026-27-income-tax-act-2026-tax-slabs-stt |
| CG_GRANDFATHER | Equity bought before 1 Feb 2018: cost = higher of actual cost and (lower of FMV on 31 Jan  | to_verify | 112A(2), 55(2)(ac) |  |
| CG_BASIC_EXEMPTION_SHORTFALL | Resident individuals: if income other than STCG 111A / LTCG 112A is below the basic exempt | to_verify | 111A(1) proviso, 112A(4) |  |
| CG_DEBT_SPECIFIED | 'Specified mutual funds' (more than 65% in debt and money-market instruments) bought on or | to_verify | 50AA | https://cleartax.in/s/debt-mutual-funds-taxation |
| CG_DEBT_OLD | Debt funds bought before 1 April 2023: LTCG after 24 months at 12.5% without indexation; e | to_verify | 112 |  |
| CG_GOLD_ETF | Gold ETF (listed units): LTCG after 12 months at 12.5% without indexation; else slab. No 1 | to_verify | 112 |  |
| CG_GOLD_FOF | Gold fund-of-funds (not 'specified' from 1 April 2025): LTCG after 24 months at 12.5%; els | to_verify | 112, 50AA as amended by Finance Act 2024 |  |
| CG_GOLD_PHYSICAL | Physical gold (coins, bars, jewellery): LTCG after 24 months at 12.5% without indexation;  | to_verify | 112 |  |
| CG_UNLISTED | Unlisted shares (startup stakes): LTCG after 24 months at 12.5% without indexation; else s | to_verify | 112 |  |
| FD_INTEREST | Bank FD interest is taxed every year at slab rate as it accrues, even if not paid out | partly_checked | 56, 145 | https://cleartax.in/s/fixed-deposit-tax |
| INSURANCE_PAYOUT | Maturity or surrender proceeds of a life policy are tax-free if the yearly premium is at m | to_verify | 10(10D), 80C(5) |  |
| PPF_EPF | PPF fully tax-free (EEE). EPF interest tax-free except on employee contributions above 2.5 | to_verify | 10(11), 10(12) |  |
| NPS_EXIT_GOVT | NPS exit at superannuation for government subscribers: up to 60% lump sum (tax-free), at l | partly_checked | 10(12A) | https://www.businesstoday.in/personal-finance/retirement-planning/story/pfrda-eases-nps-exit-rules-for-non-government-subscribers-lowers-mandatory-annuity-to-20-507010-2025-12-17 |
| NPS_EXIT_NONGOVT | NPS exit for non-government subscribers (PFRDA, Dec 2025): up to 80% lump sum, at least 20 | partly_checked |  | https://www.businesstoday.in/personal-finance/retirement-planning/story/pfrda-eases-nps-exit-rules-for-non-government-subscribers-lowers-mandatory-annuity-to-20-507010-2025-12-17 |
| GOVT_PENSION | Pension from a former employer (incl. state old pension scheme) is taxed as salary; standa | to_verify | 17(1)(ii), 16(ia) |  |
| STAMP_DUTY_MF | Stamp duty on mutual fund purchases (not on redemption) | to_verify |  | https://www.amfiindia.com/ |
| STT_EQUITY_MF | Securities Transaction Tax on redemption of equity-oriented fund units | to_verify |  |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Hand case: ₹9,00,000 long-term gain gives ₹1,00,750 (12.5% on ₹7,75,000 plus cess).
- [ ] The ₹1.25 lakh exemption is used at most once per financial year.
- [ ] A debt fund lot bought after 1 April 2023 is taxed at slab, not 12.5%.
- [ ] One case matches the Income Tax Department calculator (https://www.incometax.gov.in/iec/foportal/income-tax-calculator).
- [ ] Every rule used shows Verified in the Reasoning doc's rules table.
