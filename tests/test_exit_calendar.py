"""Exit calendar: never more than ₹1.25 lakh of exemption per FY; young lots wait; saves tax vs selling today."""
from agents.a05_costs import target_map
from agents.addons.exit_calendar import plan_calendar


def test_calendar_p0(p0, book):
    pf, models, ctx = p0
    ids = ["ci_active_largecap", "ci_fd"]
    cal = plan_calendar(pf, models, book, "new", ids, {h: target_map(models[h].h, True) for h in ids}, 0.13)
    for fy in cal["fy_calendar"]:
        assert fy["exemption_used"] <= 125000 + 1e-6
    young = [e for e in cal["events"] if "young" in e["what"]]
    for e in young:
        for l in e["lots"]:
            assert (e["date"] - l.buy_date).days > 365
    assert cal["tax_calendar"] < cal["tax_all_today"]
    fd = [e for e in cal["events"] if e["holding"] == "ci_fd"][0]
    assert fd["date"] > pf.as_of           # FD waits for maturity
