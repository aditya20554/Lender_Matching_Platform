from pydantic import BaseModel

class BusinessCreate(BaseModel):
    industry: str
    state: str
    years_in_business: int
    annual_revenue: float
