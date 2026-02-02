from typing import Dict, Any, List


class RuleResult:
    def __init__(self):
        self.eligible = True
        self.reasons: List[str] = []
        self.score = 0


class RuleEngine:
    def __init__(self, application_data: Dict[str, Any]):
        """
        application_data example:
        {
            "fico_score": 700,
            "years_in_business": 3,
            "loan_amount": 200000,
            "equipment_type": "construction"
        }
        """
        self.application_data = application_data

    def evaluate_rule(self, rule, value) -> bool:
        operator = rule.operator
        rule_value = rule.value

        if operator == ">=":
            return value >= rule_value
        if operator == "<=":
            return value <= rule_value
        if operator == ">":
            return value > rule_value
        if operator == "<":
            return value < rule_value
        if operator == "==":
            return value == rule_value
        if operator == "in":
            return value in rule_value
        if operator == "not_in":
            return value not in rule_value

        return False

    def evaluate_lender(self, lender, rules) -> RuleResult:
        result = RuleResult()

        for rule in rules:
            field_value = self.application_data.get(rule.field)

            if field_value is None:
                if rule.is_hard_rule:
                    result.eligible = False
                    result.reasons.append(
                        f"Missing required field: {rule.field}"
                    )
                continue

            passed = self.evaluate_rule(rule, field_value)

            if not passed:
                result.reasons.append(rule.reason)

                if rule.is_hard_rule:
                    result.eligible = False
            else:
                if not rule.is_hard_rule:
                    result.score += rule.weight

        return result
