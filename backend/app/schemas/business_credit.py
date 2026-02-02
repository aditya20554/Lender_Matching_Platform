from pydantic import BaseModel
from typing import Any, Optional


class BusinessCreditCreate(BaseModel):
    paynet_score: Optional[int] = None
    trade_lines_count: Optional[int] = 0
    trade_lines: Optional[Any] = None  # JSON-compatible
