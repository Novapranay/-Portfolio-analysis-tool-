import datetime as dt

import pytest

from agents import a01_intake as a1, a02_tax as a2, a04_products as a4
from agents.common import load_settings

AS_OF = dt.date(2026, 12, 13)


@pytest.fixture(scope="session")
def settings():
    return load_settings()


@pytest.fixture(scope="session")
def book(settings):
    return a2.TaxBook(settings["rulebook"])


def build(pid, settings, book):
    pf, _ = a1.run(pid, AS_OF, "test", None)
    models, ctx, _, _ = a4.run(pf, book, settings, "test", None, pf.persona.regime)
    return pf, models, ctx


@pytest.fixture(scope="session")
def p0(settings, book):
    return build("p0", settings, book)
