from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Any

from sqlalchemy.orm import Session
from app.core.database import SessionLocal

from app.models.business import Business
from app.models.loan import LoanRequest
from app.models.guarantor import PersonalGuarantor
from app.models.business_credit import BusinessCredit

from app.services.application_service import build_application_context

router = APIRouter(tags=["Applications"])


# -----------------------------
# Pydantic models
# -----------------------------
class BusinessCreate(BaseModel):
    industry: str
    state: str
    years_in_business: Optional[int] = None
    annual_revenue: Optional[float] = None


class LoanCreate(BaseModel):
    amount: float
    term_months: Optional[int] = None
    equipment_type: Optional[str] = None
    equipment_year: Optional[int] = None


class GuarantorCreate(BaseModel):
    fico_score: int
    has_bankruptcy_last_7_years: Optional[bool] = False
    has_recent_delinquency: Optional[bool] = False


class BusinessCreditCreate(BaseModel):
    paynet_score: Optional[int] = None
    trade_lines_count: Optional[int] = 0
    trade_lines: Optional[Any] = None  # JSON-compatible


class ApplicationCreate(BaseModel):
    business: BusinessCreate
    loan: LoanCreate
    guarantor: GuarantorCreate
    business_credit: Optional[BusinessCreditCreate] = None


# -----------------------------
# Applications
# -----------------------------
@router.post("/")
def create_application(payload: ApplicationCreate):
    db: Session = SessionLocal()
    try:
        # 1) Create Business row
        business_row = Business(
            industry=payload.business.industry,
            state=payload.business.state,
            years_in_business=payload.business.years_in_business,
            annual_revenue=payload.business.annual_revenue,
        )
        db.add(business_row)
        db.commit()
        db.refresh(business_row)

        # 2) Create LoanRequest row linked to business
        loan_row = LoanRequest(
            business_id=business_row.id,
            amount=payload.loan.amount,
            term_months=payload.loan.term_months,
            equipment_type=payload.loan.equipment_type,
            equipment_year=payload.loan.equipment_year,
        )
        db.add(loan_row)
        db.commit()
        db.refresh(loan_row)

        # 3) Create PersonalGuarantor row (required)
        guarantor_row = PersonalGuarantor(
            business_id=business_row.id,
            fico_score=payload.guarantor.fico_score,
            has_bankruptcy_last_7_years=payload.guarantor.has_bankruptcy_last_7_years,
            has_recent_delinquency=payload.guarantor.has_recent_delinquency,
        )
        db.add(guarantor_row)
        db.commit()
        db.refresh(guarantor_row)

        # 4) Create BusinessCredit row (optional but recommended)
        credit_row = None
        if payload.business_credit is not None:
            credit_row = BusinessCredit(
                business_id=business_row.id,
                paynet_score=payload.business_credit.paynet_score,
                trade_lines_count=payload.business_credit.trade_lines_count or 0,
                trade_lines=payload.business_credit.trade_lines,
            )
            db.add(credit_row)
            db.commit()
            db.refresh(credit_row)

        # 5) Build underwriting context (now includes fico/paynet)
        context = build_application_context(
            payload.business,
            payload.loan,
            payload.guarantor,
            payload.business_credit
        )

        return {
            "message": "Application created successfully",
            "business": {
                "id": business_row.id,
                "industry": business_row.industry,
                "state": business_row.state,
                "years_in_business": business_row.years_in_business,
                "annual_revenue": business_row.annual_revenue,
            },
            "loan_request": {
                "id": loan_row.id,
                "business_id": loan_row.business_id,
                "amount": loan_row.amount,
                "term_months": loan_row.term_months,
                "equipment_type": loan_row.equipment_type,
                "equipment_year": loan_row.equipment_year,
            },
            "guarantor": {
                "id": guarantor_row.id,
                "business_id": guarantor_row.business_id,
                "fico_score": guarantor_row.fico_score,
                "has_bankruptcy_last_7_years": guarantor_row.has_bankruptcy_last_7_years,
                "has_recent_delinquency": guarantor_row.has_recent_delinquency,
            },
            "business_credit": None if credit_row is None else {
                "id": credit_row.id,
                "business_id": credit_row.business_id,
                "paynet_score": credit_row.paynet_score,
                "trade_lines_count": credit_row.trade_lines_count,
                "trade_lines": credit_row.trade_lines,
            },
            "application_context": context,
        }

    except Exception as e:
        db.rollback()
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()


@router.get("/{loan_request_id}")
def get_application(loan_request_id: int):
    """
    Verify that application data is stored in DB.
    Returns business + loan + guarantor + business credit (if any).
    """
    db: Session = SessionLocal()
    try:
        loan = db.query(LoanRequest).filter(LoanRequest.id == loan_request_id).first()
        if not loan:
            raise HTTPException(status_code=404, detail="Loan request not found")

        business = db.query(Business).filter(Business.id == loan.business_id).first()
        if not business:
            raise HTTPException(status_code=404, detail="Business not found")

        guarantor = (
            db.query(PersonalGuarantor)
            .filter(PersonalGuarantor.business_id == business.id)
            .first()
        )

        credit = (
            db.query(BusinessCredit)
            .filter(BusinessCredit.business_id == business.id)
            .first()
        )

        return {
            "business": {
                "id": business.id,
                "industry": business.industry,
                "state": business.state,
                "years_in_business": business.years_in_business,
                "annual_revenue": business.annual_revenue,
            },
            "loan_request": {
                "id": loan.id,
                "business_id": loan.business_id,
                "amount": loan.amount,
                "term_months": loan.term_months,
                "equipment_type": loan.equipment_type,
                "equipment_year": loan.equipment_year,
            },
            "guarantor": None if guarantor is None else {
                "id": guarantor.id,
                "fico_score": guarantor.fico_score,
                "has_bankruptcy_last_7_years": guarantor.has_bankruptcy_last_7_years,
                "has_recent_delinquency": guarantor.has_recent_delinquency,
            },
            "business_credit": None if credit is None else {
                "id": credit.id,
                "paynet_score": credit.paynet_score,
                "trade_lines_count": credit.trade_lines_count,
                "trade_lines": credit.trade_lines,
            }
        }

    finally:
        db.close()
