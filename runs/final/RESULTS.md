# Results: batch `final`

20,000 Monte Carlo paths per strategy, seed 42, rulebook tax_FY2026-27.yaml, valuation 2026-12-13. Objective = P10 real after-tax financial wealth at 80 (today's rupees). Educational model, not investment advice.

| Case | Pick | Stay: P10 at 80 | Pick: P10 at 80 | Pick: 95% MC interval | Chance of running out (stay → pick) | Tax today | Answer changes under | Audit | Warnings |
|---|---|---|---|---|---|---|---|---|---|
| P0 Pune investor, new regime | tax_smart | ₹1.34 Cr | ₹1.83 Cr | ₹1.80 Cr to ₹1.85 Cr | 1.2% → 0.3% | ₹9,690 | alpha +1% | PASS | 1 |
| P0 Pune investor, old regime | tax_smart | ₹1.34 Cr | ₹1.79 Cr | ₹1.77 Cr to ₹1.82 Cr | 1.2% → 0.4% | ₹9,690 | alpha +1% | PASS | 1 |
| A Student, 19 | tax_smart | ₹76.0 L | ₹1.88 Cr | ₹1.82 Cr to ₹1.94 Cr | 6.6% → 1.9% | ₹0 | alpha +1% | PASS | 1 |
| B Teacher, 43, old pension | stay | ₹93.2 L | ₹93.2 L | ₹92.9 L to ₹93.5 L | 0.0% → 0.0% | ₹0 | none | PASS | 1 |
| B Teacher, 43, NPS | stay | ₹58.2 L | ₹58.2 L | ₹57.8 L to ₹58.7 L | 0.1% → 0.1% | ₹0 | none | PASS | 1 |
| C Real-estate entrepreneur, 36 | tax_smart | ₹7.51 Cr | ₹9.60 Cr | ₹9.44 Cr to ₹9.75 Cr | 0.0% → 0.0% | ₹32,558 | inflation +1%, alpha +1%, retire 3y earlier, LTCG 15% | PASS | 1 |
| D Retired entrepreneur, 60 | same_fund_direct | ₹44.7 L | ₹49.7 L | ₹47.8 L to ₹52.0 L | 80.3% → 32.0% | ₹1,48,143 | none | PASS | 1 |
| E VC partner, 40 | tax_smart | ₹13.65 Cr | ₹18.89 Cr | ₹18.42 Cr to ₹19.35 Cr | 1.7% → 0.4% | ₹8,34,292 | none | PASS | 1 |

## Notes

- **P0 Pune investor, new regime** flip points: alpha vs stay 1.32%, alpha at which keeping the manager beats the index 0.67%
- **P0 Pune investor, old regime** flip points: alpha vs stay 1.20%, alpha at which keeping the manager beats the index 0.65%
- **A Student, 19** flip points: alpha vs stay 1.13%, equity shift -2.96%, alpha at which keeping the manager beats the index 0.45%
- **C Real-estate entrepreneur, 36** flip points: alpha vs stay 0.73%, alpha at which keeping the manager beats the index 0.12%
- **D Retired entrepreneur, 60**: no strategy meets the ruin limit; sustainable spending is about ₹13,34,180 a year (today's rupees).
- **E VC partner, 40** flip points: alpha vs stay 2.18%, alpha at which keeping the manager beats the index 1.03%

Each case folder has `report.md`, `proposal.pdf`, `figures/` and one `*.thinking.md` per agent.