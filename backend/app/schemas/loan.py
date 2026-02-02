from pydantic import BaseModel

class LoanCreate(BaseModel):
    business_id: int
    amount: float
    term_months: int
    equipment_type: str
    equipment_year: int
