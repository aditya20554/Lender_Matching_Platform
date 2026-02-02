from pydantic import BaseModel
from typing import Any

class PolicyRuleSchema(BaseModel):
    field: str
    operator: str
    value: Any
    is_hard_rule: bool
    weight: int = 0
    reason: str


class LenderCreate(BaseModel):
    name: str