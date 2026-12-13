"""A10: a 10% TER is caught; a clean catalogue passes."""
import copy

from agents.a04_products import FUNDS
from agents.a10_auditor import audit_catalogue


def test_clean_catalogue_passes():
    assert all(c["passed"] for c in audit_catalogue(FUNDS))


def test_ten_percent_ter_fails():
    bad = copy.deepcopy(FUNDS)
    bad["uti_nifty50_direct"]["ter"] = 0.10
    fails = [c for c in audit_catalogue(bad) if not c["passed"]]
    assert len(fails) == 1 and fails[0]["field"] == "funds.uti_nifty50_direct.ter"
