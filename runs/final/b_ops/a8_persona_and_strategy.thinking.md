# A8 Persona and Strategy · run `final/b_ops` · 2026-12-14

## 1. Inputs received
- Persona b (43, MP state teacher, ₹8.5 lakh salary, cautious, OPS likely); regime new; pension case **ops**.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).
- Life-cover gate: cover after a switch must be at least min(need ₹25.0 L, cover today).

## 3. Reasoning steps
1. ci_fd: 9% goes to a liquid fund instead of icici_baf_direct, to keep 6 months of expenses (₹2,75,400) liquid.
2. Exit calendar tax ₹0 vs selling the same lots today ₹0 (+ exit loads ₹0, FD penalties ₹6,000 avoided), at today's prices.
3. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 18.2 months of expenses; life cover ₹7.5 L -> ₹7.5 L.
4. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_fd, ci_lic; cash cost today ₹6,052; liquidity after 4.9 months of expenses; life cover ₹7.5 L -> ₹25.0 L.
5. **new_money_only**: Keep what you own; only new savings go to the proposal. Switches today: none; cash cost today ₹0; liquidity after 18.2 months of expenses; life cover ₹7.5 L -> ₹7.5 L.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_fd; cash cost today ₹6,030; liquidity after 6.1 months of expenses; life cover ₹7.5 L -> ₹7.5 L.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: none; cash cost today ₹0; liquidity after 6.1 months of expenses; life cover ₹7.5 L -> ₹7.5 L.
8. **chunked**: Advisor's proposal in 6 equal tranches, 3 months apart. Switches today: none; cash cost today ₹0; liquidity after 4.9 months of expenses; life cover ₹7.5 L -> ₹25.0 L.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: money in = money out at the switch | gross = net + costs | ok | PASS |
| advisor_full_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| new_money_only: money in = money out at the switch | gross = net + costs | ok | PASS |
| selective_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| tax_smart: money in = money out at the switch | gross = net + costs | ok | PASS |
| chunked: money in = money out at the switch | gross = net + costs | ok | PASS |

## 5. Output summary
- (none)

## 6. Warnings and open issues
- (none)

## Selective switch: which holdings pass (direct-plan targets, liquidation basis)
| Holding | Break-even | Switch minus stay at 19 y | Switch? |
|---|---|---|---|
| ci_fd | 19.0 y | ₹3,24,378 | yes |
| ci_lic | never | -₹2,48,213 | no |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-10-13 | 2027-28 | ci_fd | FD at maturity | ₹6,00,000 | ₹0 | ₹0 | waiting 10 months avoids the 1.0% penalty |

## Strategy scorecard (b_ops)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹93.2 L | 0.0% | 18.2 | ₹7.5 L | ₹0 | pass |
| advisor_full_switch | ₹70.3 L | 0.0% | 4.9 | ₹25.0 L | ₹6,052 | liquidity |
| new_money_only | ₹79.8 L | 0.0% | 18.2 | ₹7.5 L | ₹0 | pass |
| selective_switch | ₹76.0 L | 0.0% | 6.1 | ₹7.5 L | ₹6,030 | pass |
| tax_smart | ₹78.0 L | 0.0% | 6.1 | ₹7.5 L | ₹0 | pass |
| chunked | ₹70.3 L | 0.0% | 4.9 | ₹25.0 L | ₹0 | liquidity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
