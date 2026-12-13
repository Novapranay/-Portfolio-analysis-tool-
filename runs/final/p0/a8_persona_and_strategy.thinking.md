# A8 Persona and Strategy · run `final/p0` · 2026-12-14

## 1. Inputs received
- Persona p0 (45, Pune, salaried, 30% slab, ₹70 lakh, retires at 60); regime new.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).
- Life-cover gate: cover after a switch must be at least min(need ₹1.00 Cr, cover today).

## 3. Reasoning steps
1. Exit calendar tax ₹14,381 vs selling the same lots today ₹95,784 (+ exit loads ₹491, FD penalties ₹10,000 avoided), at today's prices.
2. same_fund_direct: like tax_smart, but ci_active_largecap (icici_largecap_regular) -> icici_largecap_direct. Keeps the manager (and any alpha); saves only the trail commission. Comparing it with tax_smart isolates the bet on the manager's future alpha.
3. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 10.0 months of expenses; life cover ₹1.02 Cr -> ₹1.02 Cr.
4. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_active_largecap, ci_endowment, ci_fd, ci_gold_physical; cash cost today ₹1,65,031; liquidity after 9.9 months of expenses; life cover ₹1.02 Cr -> ₹1.25 Cr.
5. **new_money_only**: Keep what you own; only new savings go to the proposal. Switches today: none; cash cost today ₹0; liquidity after 10.0 months of expenses; life cover ₹1.02 Cr -> ₹1.02 Cr.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_active_largecap, ci_endowment, ci_fd; cash cost today ₹1,06,459; liquidity after 9.9 months of expenses; life cover ₹1.02 Cr -> ₹1.25 Cr.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: ci_endowment, ci_active_largecap; cash cost today ₹9,768; liquidity after 10.0 months of expenses; life cover ₹1.02 Cr -> ₹1.25 Cr.
8. **same_fund_direct**: Tax-smart plan, but regular-plan funds move to their own direct plan (ci_active_largecap -> icici_largecap_direct) instead of the proposed fund. Switches today: ci_endowment, ci_active_largecap; cash cost today ₹64; liquidity after 10.0 months of expenses; life cover ₹1.02 Cr -> ₹1.25 Cr.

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
| Holding | Break-even | Switch minus stay at 15 y | Switch? |
|---|---|---|---|
| ci_active_largecap | 0.2 y | ₹9,11,563 | yes |
| ci_endowment | 0.4 y | ₹11,08,312 | yes |
| ci_fd | 9.3 y | ₹5,73,664 | yes |
| ci_gold_physical | never | -₹1,04,936 | no |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_active_largecap | 68 long-term lots | ₹4,82,869 | ₹1,99,536 | ₹9,690 | long-term and load-free: switch now |
| 2026-12-13 | 2026-27 | ci_endowment | surrender policy | ₹10,00,000 | ₹0 | ₹0 | before the next premium is due |
| 2027-01-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,715 | ₹548 | ₹71 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,662 | ₹495 | ₹64 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,614 | ₹447 | ₹58 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_active_largecap | 10 high-gain lots | ₹1,96,942 | ₹1,36,911 | ₹1,548 | uses FY 2027-28 exemption: saves ₹16,250 tax vs ₹823 extra fees while waiting |
| 2027-04-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,562 | ₹395 | ₹51 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,512 | ₹345 | ₹45 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,461 | ₹294 | ₹38 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,412 | ₹245 | ₹32 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-13 | 2027-28 | ci_fd | FD at maturity | ₹10,00,000 | ₹0 | ₹0 | waiting 7 months avoids the 1.0% penalty |
| 2027-08-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,362 | ₹196 | ₹25 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,313 | ₹146 | ₹19 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,266 | ₹99 | ₹13 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,217 | ₹51 | ₹7 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_active_largecap | 11 high-gain lots | ₹1,88,315 | ₹1,30,913 | ₹769 | uses FY 2028-29 exemption: saves ₹16,250 tax vs ₹3,429 extra fees while waiting |
| 2029-04-01 | 2029-30 | ci_active_largecap | 12 high-gain lots | ₹1,88,448 | ₹1,31,006 | ₹781 | uses FY 2029-30 exemption: saves ₹16,250 tax vs ₹6,067 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_active_largecap | 14 high-gain lots | ₹1,92,247 | ₹1,31,914 | ₹899 | uses FY 2030-31 exemption: saves ₹16,250 tax vs ₹8,879 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_active_largecap | 18 high-gain lots | ₹2,02,082 | ₹1,27,082 | ₹271 | uses FY 2031-32 exemption: saves ₹16,250 tax vs ₹12,161 extra fees while waiting |

## Strategy scorecard (p0)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹1.34 Cr | 1.2% | 10.0 | ₹1.02 Cr | ₹0 | pass |
| advisor_full_switch | ₹1.79 Cr | 0.4% | 9.9 | ₹1.25 Cr | ₹1,65,031 | pass |
| new_money_only | ₹1.69 Cr | 0.5% | 10.0 | ₹1.02 Cr | ₹0 | pass |
| selective_switch | ₹1.82 Cr | 0.3% | 9.9 | ₹1.25 Cr | ₹1,06,459 | pass |
| tax_smart | ₹1.83 Cr | 0.3% | 10.0 | ₹1.25 Cr | ₹9,768 | pass |
| same_fund_direct | ₹1.58 Cr | 0.6% | 10.0 | ₹1.25 Cr | ₹64 | pass |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
