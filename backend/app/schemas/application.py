# app/schemas/application.py
from pydantic import BaseModel
from app.schemas.business import BusinessCreate
from app.schemas.loan import LoanCreate
from app.schemas.guarantor import GuarantorCreate
from app.schemas.business_credit import BusinessCreditCreate
from typing import Optional, Any


class ApplicationCreate(BaseModel):
    business: BusinessCreate
    loan: LoanCreate
    guarantor: GuarantorCreate
    business_credit: Optional[BusinessCreditCreate] = None

