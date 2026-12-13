"""A1: every persona's lots reconcile to the sheet, to the rupee."""
import pytest

from agents import a01_intake as a1
from tests.conftest import AS_OF


@pytest.mark.parametrize("pid", ["p0", "a", "b", "c", "d", "e"])
def test_persona_reconciles(pid):
    pf, log = a1.run(pid, AS_OF, "test", None)
    assert not log.failed, log.failed
    assert abs(pf.total_value - sum(h.value for h in pf.holdings)) < 1
    for h in pf.holdings:
        if h.lots:
            assert abs(sum(l.value for l in h.lots) - h.value) < 1
            if h.cost_basis:
                assert abs(sum(l.cost for l in h.lots) - h.cost_basis) < 1
            assert all(l.buy_date <= AS_OF for l in h.lots)


def test_typo_in_persona_fails_loudly(tmp_path):
    from agents.contracts import PersonaFile
    with pytest.raises(Exception):
        PersonaFile.model_validate({"persona": {"id": "x", "name": "x", "short": "x", "age": 30,
                                                "employment": "salaried", "expenses_annual": 1,
                                                "retirement_spending_today": 1, "retirment_age": 60},
                                    "holdings": []})
