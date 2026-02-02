from datetime import date
from typing import Optional

from app.schemas.business import BusinessCreate
from app.schemas.loan import LoanCreate
from app.schemas.guarantor import GuarantorCreate
from app.schemas.business_credit import BusinessCreditCreate


def build_application_context(
    business: BusinessCreate,
    loan: LoanCreate,
    guarantor: Optional[GuarantorCreate] = None,
    business_credit: Optional[BusinessCreditCreate] = None,
):
    equipment_age = None
    if loan.equipment_year is not None:
        equipment_age = date.today().year - loan.equipment_year

    ctx = {
        "industry": business.industry,
        "state": business.state,
        "years_in_business": business.years_in_business,
        "annual_revenue": business.annual_revenue,
        "loan_amount": loan.amount,
        "equipment_type": loan.equipment_type,
        "equipment_age": equipment_age,
    }


    if guarantor is not None:
        ctx["fico_score"] = guarantor.fico_score
        ctx["has_bankruptcy_last_7_years"] = guarantor.has_bankruptcy_last_7_years
        ctx["has_recent_delinquency"] = guarantor.has_recent_delinquency


    if business_credit is not None:
        ctx["paynet_score"] = business_credit.paynet_score
        ctx["trade_lines_count"] = business_credit.trade_lines_count
        ctx["trade_lines"] = business_credit.trade_lines

    return ctx
