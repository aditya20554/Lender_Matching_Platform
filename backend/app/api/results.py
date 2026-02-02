from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.match_result import MatchResult

router = APIRouter(tags=["Results"])


@router.get("/{application_id}")
def get_results(application_id: int):
    """
    Fetch underwriting results for a given application.
    Results are persisted snapshots from underwriting runs.
    """
    db: Session = SessionLocal()
    try:
        results = (
            db.query(MatchResult)
            .filter(MatchResult.application_id == application_id)
            .all()
        )

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No underwriting results found for this application",
            )

        return {
            "application_id": application_id,
            "results": [
                {
                    "lender": r.lender_name,
                    "eligible": r.eligible,
                    "score": r.score,
                    "reason": r.reason,
                }
                for r in results
            ],
        }
    finally:
        db.close()
