from app.core.rule_engine import RuleEngine
from types import SimpleNamespace


def test_hard_rule_failure():
    application = {
        "fico_score": 600,
        "years_in_business": 1,
    }

    rule = SimpleNamespace(
        field="fico_score",
        operator=">=",
        value=680,
        is_hard_rule=True,
        weight=0,
        reason="Minimum FICO score of 680 required"
    )

    engine = RuleEngine(application)
    result = engine.evaluate_lender(None, [rule])

    assert result.eligible is False
    assert "Minimum FICO score of 680 required" in result.reasons
