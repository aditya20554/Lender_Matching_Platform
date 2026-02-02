from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Any, Optional

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.lender import PolicyRule, Lender

router = APIRouter(tags=["Lenders"])


# -----------------------------
# Pydantic models
# -----------------------------
class LenderCreate(BaseModel):
    name: str


class PolicyRuleCreate(BaseModel):
    lender_id: int
    field: str
    operator: str
    value: Any  # JSON-compatible (int, float, str, list, etc.)
    is_hard_rule: bool = True
    weight: int = 0
    reason: Optional[str] = None


# -----------------------------
# Lenders
# -----------------------------
@router.get("/")
def list_lenders():
    db: Session = SessionLocal()
    try:
        lenders = db.query(Lender).all()
        return [{"id": l.id, "name": l.name} for l in lenders]
    finally:
        db.close()


@router.post("/")
def create_lender(lender: LenderCreate):
    db: Session = SessionLocal()
    try:
        new_lender = Lender(name=lender.name)
        db.add(new_lender)
        db.commit()
        db.refresh(new_lender)
        return {"id": new_lender.id, "name": new_lender.name}
    finally:
        db.close()


# -----------------------------
# Policy Rules
# -----------------------------
@router.post("/rules")
def add_policy_rule(rule: PolicyRuleCreate):
    """
    Add a new policy rule for a lender.

    Example payload:
    {
        "lender_id": 1,
        "field": "fico_score",
        "operator": ">=",
        "value": 700,
        "is_hard_rule": true,
        "weight": 0,
        "reason": "Minimum FICO not met"
    }
    """
    db: Session = SessionLocal()
    try:
        lender = db.query(Lender).filter(Lender.id == rule.lender_id).first()
        if not lender:
            raise HTTPException(status_code=404, detail="Lender not found")

        policy_rule = PolicyRule(**rule.dict())
        db.add(policy_rule)
        db.commit()
        db.refresh(policy_rule)

        return {
            "message": "Rule added successfully",
            "rule": {
                "id": policy_rule.id,
                "lender_id": policy_rule.lender_id,
                "field": policy_rule.field,
                "operator": policy_rule.operator,
                "value": policy_rule.value,
                "is_hard_rule": policy_rule.is_hard_rule,
                "weight": policy_rule.weight,
                "reason": policy_rule.reason,
            },
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()


# -----------------------------
# Upload Guidelines
# -----------------------------
@router.post("/{lender_id}/upload-guidelines")
def upload_guidelines(lender_id: int, file: UploadFile = File(...)):
    """
    Future:
    - Extract text from PDF
    - Generate candidate rules
    - Admin review
    """
    db: Session = SessionLocal()
    try:
        lender = db.query(Lender).filter(Lender.id == lender_id).first()
        if not lender:
            raise HTTPException(status_code=404, detail="Lender not found")

        # For now, do not store file. Just acknowledge.
        return {
            "message": "PDF uploaded successfully",
            "note": "Rules will be extracted and reviewed manually",
            "lender_id": lender_id,
            "filename": file.filename,
        }
    finally:
        db.close()
