"""A9: the outcome rule (gates, tie band, materiality) on hand-made scorecards."""
from agents.a09_recommender import choose, dominated

RULE = {"tie_band": 0.02, "materiality": 0.03}
OK = {"all": True, "ruin": True, "liquidity": True, "life_cover": True}


def card(**objs):
    return {n: {"objective": o, "objective_age": 80, "ruin_prob": 0.0, "tax_today": t, "liquidity_months": 6,
                "gates": dict(OK) if g else {"all": False, "ruin": True, "liquidity": False, "life_cover": True}}
            for n, (o, t, g) in objs.items()}


def test_materiality_keeps_stay():
    c = card(stay=(100, 0, True), switch=(102.5, 5000, True))      # +2.5% < 3%
    assert choose(c, {}, RULE)[0] == "stay"


def test_material_gain_switches():
    c = card(stay=(100, 0, True), switch=(110, 5000, True))
    assert choose(c, {}, RULE)[0] == "switch"


def test_tie_band_prefers_shorter_break_even_then_less_tax():
    c = card(stay=(100, 0, True), a=(120, 50000, True), b=(119, 1000, True))   # within 2% of each other
    assert choose(c, {"a": 24, "b": 24}, RULE)[0] == "b"                  # same break-even: less tax wins
    assert choose(c, {"a": 12, "b": 24}, RULE)[0] == "a"                  # shorter break-even wins first


def test_gate_failure_excludes():
    c = card(stay=(100, 0, True), switch=(150, 0, False))
    assert choose(c, {}, RULE)[0] == "stay"


def test_dominated_detects_clear_winner():
    c = card(stay=(100, 0, True), a=(120, 50000, True), b=(130, 1000, True))
    assert dominated(c, "a", {"a": 24, "b": 12}, 0.02) == "b"
    assert dominated(c, "b", {"a": 24, "b": 12}, 0.02) is None
