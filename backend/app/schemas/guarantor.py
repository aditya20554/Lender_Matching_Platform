from pydantic import BaseModel
from typing import Optional


class GuarantorCreate(BaseModel):
    fico_score: int
    has_bankruptcy_last_7_years: Optional[bool] = False
    has_recent_delinquency: Optional[bool] = False
