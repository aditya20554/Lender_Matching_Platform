from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.services.underwriting_service import UnderwritingService

router = APIRouter( tags=["Underwriting"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{loan_request_id}")
def run_underwriting(loan_request_id: int, db: Session = Depends(get_db)):
    """
    Runs underwriting for a stored application.
    - Fetches application data from DB
    - Evaluates all lenders
    - Persists match_results
    """
    service = UnderwritingService(db)

    results = service.run_underwriting(loan_request_id)

    if not results:
        raise HTTPException(status_code=404, detail="Application not found or no lenders available")

    return [
        {
            "lender": r.lender_name,
            "eligible": r.eligible,
            "score": r.score,
            "reason": r.reason,
        }
        for r in results
    ]
