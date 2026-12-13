# A8 Persona and Strategy · run `final/c` · 2026-12-14

## 1. Inputs received
- Persona c (36, self-employed, ₹80 lakh income, big business buffer); regime new.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).
- Life-cover gate: cover after a switch must be at least min(need ₹3.00 Cr, cover today).

## 3. Reasoning steps
1. Exit calendar tax ₹1,32,275 vs selling the same lots today ₹3,59,859 (+ exit loads ₹6,950, FD penalties ₹0 avoided), at today's prices.
2. same_fund_direct: like tax_smart, but ci_flexi_regular (ppfas_flexi_regular) -> ppfas_flexi_direct. Keeps the manager (and any alpha); saves only the trail commission. Comparing it with tax_smart isolates the bet on the manager's future alpha.
3. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 24.0 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.
4. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_flexi_regular, ci_fd, ci_gold_physical; cash cost today ₹6,00,217; liquidity after 23.8 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.
5. **new_money_only**: Keep what you own; only new savings go to the proposal. Switches today: none; cash cost today ₹0; liquidity after 24.0 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_flexi_regular; cash cost today ₹3,67,031; liquidity after 24.0 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: ci_flexi_regular; cash cost today ₹32,619; liquidity after 24.0 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.
8. **same_fund_direct**: Tax-smart plan, but regular-plan funds move to their own direct plan (ci_flexi_regular -> ppfas_flexi_direct) instead of the proposed fund. Switches today: ci_flexi_regular; cash cost today ₹32,619; liquidity after 24.0 months of expenses; life cover ₹3.00 Cr -> ₹3.00 Cr.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: money in = money out at the switch | gross = net + costs | ok | PASS |
| advisor_full_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| new_money_only: money in = money out at the switch | gross = net + costs | ok | PASS |
| selective_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| tax_smart: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| same_fund_direct: money in = money out at the switch | gross = net + costs | ₹0 | PASS |

## 5. Output summary
- (none)

## 6. Warnings and open issues
- (none)

## Selective switch: which holdings pass (direct-plan targets, liquidation basis)
| Holding | Break-even | Switch minus stay at 24 y | Switch? |
|---|---|---|---|
| ci_flexi_regular | 3.4 y | ₹72,08,508 | yes |
| ci_fd | never | ₹9,12,237 | no |
| ci_gold_physical | never | -₹13,29,252 | no |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_flexi_regular | 37 long-term lots | ₹10,36,374 | ₹3,52,678 | ₹32,558 | long-term and load-free: switch now |
| 2027-01-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹23,139 | ₹4,660 | ₹666 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹22,910 | ₹4,432 | ₹634 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹22,705 | ₹4,227 | ₹604 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_flexi_regular | 1 high-gain lots | ₹12,31,333 | ₹7,31,333 | ₹86,706 | uses FY 2027-28 exemption: saves ₹17,875 tax vs ₹4,152 extra fees while waiting |
| 2027-04-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,481 | ₹4,003 | ₹572 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,266 | ₹3,788 | ₹542 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,046 | ₹3,568 | ₹510 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,835 | ₹3,357 | ₹480 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,619 | ₹3,141 | ₹449 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,406 | ₹2,927 | ₹419 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,201 | ₹2,723 | ₹389 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,991 | ₹2,513 | ₹359 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-12-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,791 | ₹2,312 | ₹331 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-01-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,585 | ₹2,107 | ₹301 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-02-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,382 | ₹1,903 | ₹272 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-03-10 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,200 | ₹1,721 | ₹246 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_flexi_regular | 5 high-gain lots | ₹2,22,518 | ₹1,30,127 | ₹733 | uses FY 2028-29 exemption: saves ₹17,875 tax vs ₹3,270 extra fees while waiting |
| 2028-04-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹20,000 | ₹1,522 | ₹218 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-05-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,809 | ₹1,330 | ₹190 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-06-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,613 | ₹1,135 | ₹162 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-07-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,425 | ₹947 | ₹135 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-08-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,233 | ₹755 | ₹108 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-09-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,043 | ₹565 | ₹81 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-10-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹18,861 | ₹383 | ₹55 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-11-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹18,675 | ₹196 | ₹28 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2029-04-01 | 2029-30 | ci_flexi_regular | 6 high-gain lots | ₹2,53,011 | ₹1,42,142 | ₹2,451 | uses FY 2029-30 exemption: saves ₹17,875 tax vs ₹6,575 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_flexi_regular | 6 high-gain lots | ₹2,38,654 | ₹1,27,785 | ₹398 | uses FY 2030-31 exemption: saves ₹17,875 tax vs ₹8,897 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_flexi_regular | 7 high-gain lots | ₹2,61,275 | ₹1,31,927 | ₹991 | uses FY 2031-32 exemption: saves ₹17,875 tax vs ₹12,691 extra fees while waiting |
| 2032-04-01 | 2032-33 | ci_flexi_regular | 8 high-gain lots | ₹2,77,618 | ₹1,29,792 | ₹685 | uses FY 2032-33 exemption: saves ₹17,875 tax vs ₹16,628 extra fees while waiting |

## Strategy scorecard (c)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹7.51 Cr | 0.0% | 24.0 | ₹3.00 Cr | ₹0 | pass |
| advisor_full_switch | ₹9.73 Cr | 0.0% | 23.8 | ₹3.00 Cr | ₹6,00,217 | pass |
| new_money_only | ₹9.16 Cr | 0.0% | 24.0 | ₹3.00 Cr | ₹0 | pass |
| selective_switch | ₹9.54 Cr | 0.0% | 24.0 | ₹3.00 Cr | ₹3,67,031 | pass |
| tax_smart | ₹9.60 Cr | 0.0% | 24.0 | ₹3.00 Cr | ₹32,619 | pass |
| same_fund_direct | ₹9.11 Cr | 0.0% | 24.0 | ₹3.00 Cr | ₹32,619 | pass |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
