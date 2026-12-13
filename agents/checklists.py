"""Manual validation checklists, copied from the Agent Thinking Logs doc.

Every thinking log ends with its agent's list so each run carries its own
checklist for you to tick. Where a number is persona-specific (e.g. ₹70 lakh)
it refers to the reference case P0.
"""

CHECKLISTS: dict[str, list[str]] = {
    "A1": [
        "Total value equals the sheet (₹70,00,000 for the reference case).",
        "Sum of lot costs equals the fund's cost basis (₹6,00,000).",
        "Every default in section 2 is one you agree with.",
        "EPF, PPF and the plot are marked not switchable.",
    ],
    "A2": [
        "Hand case: ₹9,00,000 long-term gain gives ₹1,00,750 (12.5% on ₹7,75,000 plus cess).",
        "The ₹1.25 lakh exemption is used at most once per financial year.",
        "A debt fund lot bought after 1 April 2023 is taxed at slab, not 12.5%.",
        "One case matches the Income Tax Department calculator (https://www.incometax.gov.in/iec/foportal/income-tax-calculator).",
        "Every rule used shows Verified in the Reasoning doc's rules table.",
    ],
    "A3": [
        "Scheme names match the intent: regular vs direct, Growth option.",
        "Latest NAV matches the fund house website on one date.",
        "Direct plan NAV grows faster than its regular twin by roughly the TER gap.",
        "Synthetic share is listed for every series used in a back-test.",
    ],
    "A4": [
        "Model value today equals the sheet value for each holding.",
        "Endowment's remaining cash flows give an implied return near 5%.",
        "FD post-tax return is 4.82% (7% × 0.688).",
        "Physical gold exit value is lower than its market value by the stated costs.",
    ],
    "A5": [
        "Waterfall bars add up exactly from gross to net.",
        "Exit load appears only on lots under 1 year old.",
        "The break-even month is where the two value lines cross on the chart.",
        "Term cover premium is included as a yearly cost of the PI.",
        "Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.",
    ],
    "A6": [
        "CI and PI share identical dates in each window.",
        "Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.",
        "Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.",
        "5- and 10-year windows show the early-2020 crash in maximum drawdown.",
    ],
    "A7": [
        "With volatility set to zero, P50 equals the deterministic projection.",
        "Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.",
        "P10 is below P50, which is below P90, at every age.",
        "Withdrawals rise with inflation each year in a sample path.",
    ],
    "A8": [
        "Each strategy reads as one sentence you could say to a client.",
        "\"Stay\" is always in the scorecard.",
        "All strategies used the same data and the same seed.",
        "The new-regime persona shows different tax figures from the old-regime one.",
        "Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.",
        "Persona A's switch cost is exit load only, since its tax is nil.",
        "Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.",
    ],
    "A9": [
        "Pick the winner yourself from the A8 scorecard using the rule; it matches.",
        "Every failed gate states which gate and by how much.",
        "Flip conditions are plausible, for example \"stay wins if equity returns are 1.5% lower\".",
        "No other strategy beats the winner on every metric.",
    ],
    "A10": [
        "The number of checks run equals the number defined.",
        "Break one input on purpose (set a TER to 10%) and confirm the auditor fails the run.",
        "Every failure message names the agent and field at fault.",
    ],
    "A11": [
        "Spot-check five numbers in the app against the output JSON files.",
        "Synthetic periods are shaded and approximate inputs are labelled.",
        "The recommendation text matches A9's output word for word.",
        "Report and app round numbers the same way.",
    ],
}
