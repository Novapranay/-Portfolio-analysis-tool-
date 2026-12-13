# A8 Persona and Strategy · run `final/a` · 2026-12-14

## 1. Inputs received
- Persona a (19, student, ₹1.5 lakh in a regular-plan fund, no income); regime new.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).

## 3. Reasoning steps
1. Exit calendar tax ₹0 vs selling the same lots today ₹0 (+ exit loads ₹1,781, FD penalties ₹0 avoided), at today's prices.
2. same_fund_direct: like tax_smart, but ci_flexi_regular (ppfas_flexi_regular) -> ppfas_flexi_direct. Keeps the manager (and any alpha); saves only the trail commission. Comparing it with tax_smart isolates the bet on the manager's future alpha.
3. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.
4. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_flexi_regular; cash cost today ₹1,790; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.
5. **new_money_only**: Keep what you own; only new savings go to the proposal. Switches today: none; cash cost today ₹0; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_flexi_regular; cash cost today ₹1,790; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: none; cash cost today ₹0; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.
8. **same_fund_direct**: Tax-smart plan, but regular-plan funds move to their own direct plan (ci_flexi_regular -> ppfas_flexi_direct) instead of the proposed fund. Switches today: none; cash cost today ₹0; liquidity after 2.0 months of expenses; life cover ₹0.0 L -> ₹0.0 L.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: money in = money out at the switch | gross = net + costs | ok | PASS |
| advisor_full_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| new_money_only: money in = money out at the switch | gross = net + costs | ok | PASS |
| selective_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| tax_smart: money in = money out at the switch | gross = net + costs | ok | PASS |
| same_fund_direct: money in = money out at the switch | gross = net + costs | ok | PASS |

## 5. Output summary
- (none)

## 6. Warnings and open issues
- (none)

## Selective switch: which holdings pass (direct-plan targets, liquidation basis)
| Holding | Break-even | Switch minus stay at 41 y | Switch? |
|---|---|---|---|
| ci_flexi_regular | 1.1 y | ₹8,88,504 | yes |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-06-16 | 2027-28 | ci_flexi_regular | 1 young lots | ₹1,06,162 | ₹6,162 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,648 | ₹148 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,639 | ₹139 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,630 | ₹130 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,622 | ₹122 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,613 | ₹113 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-12-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,604 | ₹104 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-01-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,595 | ₹95 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-02-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,587 | ₹87 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-03-05 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,579 | ₹79 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,570 | ₹70 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-05-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,562 | ₹62 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-06-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,553 | ₹53 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-07-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,544 | ₹44 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-08-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,536 | ₹36 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-09-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,527 | ₹27 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-10-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,519 | ₹19 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-11-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,510 | ₹10 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |

## Strategy scorecard (a)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹76.0 L | 6.6% | 2.0 | ₹0.0 L | ₹0 | pass |
| advisor_full_switch | ₹1.88 Cr | 1.9% | 2.0 | ₹0.0 L | ₹1,790 | pass |
| new_money_only | ₹1.82 Cr | 1.9% | 2.0 | ₹0.0 L | ₹0 | pass |
| selective_switch | ₹1.88 Cr | 1.9% | 2.0 | ₹0.0 L | ₹1,790 | pass |
| tax_smart | ₹1.88 Cr | 1.9% | 2.0 | ₹0.0 L | ₹0 | pass |
| same_fund_direct | ₹1.37 Cr | 3.2% | 2.0 | ₹0.0 L | ₹0 | pass |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
