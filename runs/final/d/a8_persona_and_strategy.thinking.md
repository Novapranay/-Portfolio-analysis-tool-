# A8 Persona and Strategy · run `final/d` · 2026-12-14

## 1. Inputs received
- Persona d (60, retired, family-business pay, FD-heavy, withdrawals start now); regime new.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).

## 3. Reasoning steps
1. ci_fd: 10% goes to a liquid fund instead of icici_baf_direct, to keep 12 months of expenses (₹18,36,000) liquid.
2. Exit calendar tax ₹0 vs selling the same lots today ₹0 (+ exit loads ₹0, FD penalties ₹1,80,000 avoided), at today's prices.
3. same_fund_direct: like tax_smart, but ci_equity_regular (icici_largecap_regular) -> icici_largecap_direct. Keeps the manager (and any alpha); saves only the trail commission. Comparing it with tax_smart isolates the bet on the manager's future alpha.
4. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 120.0 months of expenses; life cover ₹22.3 L -> ₹22.3 L.
5. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_fd, ci_lic, ci_equity_regular, ci_gold_physical; cash cost today ₹6,33,899; liquidity after 0.0 months of expenses; life cover ₹22.3 L -> ₹0.0 L.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_fd; cash cost today ₹1,80,891; liquidity after 12.1 months of expenses; life cover ₹22.3 L -> ₹22.3 L.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: none; cash cost today ₹0; liquidity after 12.2 months of expenses; life cover ₹22.3 L -> ₹22.3 L.
8. **same_fund_direct**: Tax-smart plan, but regular-plan funds move to their own direct plan (ci_equity_regular -> icici_largecap_direct) instead of the proposed fund. Switches today: ci_equity_regular; cash cost today ₹1,48,279; liquidity after 12.2 months of expenses; life cover ₹22.3 L -> ₹22.3 L.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: money in = money out at the switch | gross = net + costs | ok | PASS |
| advisor_full_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| selective_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| tax_smart: money in = money out at the switch | gross = net + costs | ok | PASS |
| same_fund_direct: money in = money out at the switch | gross = net + costs | ₹0 | PASS |

## 5. Output summary
- (none)

## 6. Warnings and open issues
- Even after the reserve, liquid money is ₹0 short of 12 months.

## Selective switch: which holdings pass (direct-plan targets, liquidation basis)
| Holding | Break-even | Switch minus stay at 10 y | Switch? |
|---|---|---|---|
| ci_fd | 0.5 y | ₹73,50,262 | yes |
| ci_lic | never | -₹6,33,188 | no |
| ci_equity_regular | never | -₹12,77,536 | no |
| ci_gold_physical | never | -₹1,62,094 | no |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-06-13 | 2027-28 | ci_fd | FD at maturity | ₹1,80,00,000 | ₹0 | ₹0 | waiting 6 months avoids the 1.0% penalty |

## Strategy scorecard (d)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹44.7 L | 80.3% | 120.0 | ₹22.3 L | ₹0 | ruin |
| advisor_full_switch | ₹8.8 L | 46.1% | 0.0 | ₹0.0 L | ₹6,33,899 | ruin liquidity |
| selective_switch | ₹44.5 L | 33.8% | 12.1 | ₹22.3 L | ₹1,80,891 | ruin |
| tax_smart | ₹47.1 L | 33.2% | 12.2 | ₹22.3 L | ₹0 | ruin |
| same_fund_direct | ₹49.7 L | 32.0% | 12.2 | ₹22.3 L | ₹1,48,279 | ruin |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
