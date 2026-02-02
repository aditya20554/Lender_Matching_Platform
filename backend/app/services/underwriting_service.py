from sqlalchemy.orm import Session

from app.models.business import Business
from app.models.loan import LoanRequest
from app.models.guarantor import PersonalGuarantor
from app.models.business_credit import BusinessCredit
from app.models.lender import Lender, PolicyRule
from app.models.match_result import MatchResult

from app.core.rule_engine import RuleEngine
from app.services.application_service import build_application_context


class UnderwritingService:
    def __init__(self, db: Session):
        self.db = db

    def run_underwriting(self, loan_request_id: int):
        self.db.query(MatchResult).filter(
            MatchResult.application_id == loan_request_id
        ).delete()
        self.db.commit()
        
        # 1) Load loan
        loan = (
            self.db.query(LoanRequest)
            .filter(LoanRequest.id == loan_request_id)
            .first()
        )
        if not loan:
            return []

        # 2) Load related data
        business = self.db.query(Business).filter(Business.id == loan.business_id).first()
        guarantor = (
            self.db.query(PersonalGuarantor)
            .filter(PersonalGuarantor.business_id == business.id)
            .first()
        )
        credit = (
            self.db.query(BusinessCredit)
            .filter(BusinessCredit.business_id == business.id)
            .first()
        )

        # 3) Build application context
        application_context = build_application_context(
            business,
            loan,
            guarantor,
            credit
        )

        # 4) Evaluate against all lenders
        lenders = self.db.query(Lender).all()
        results = []

        for lender in lenders:
            rules = (
                self.db.query(PolicyRule)
                .filter(PolicyRule.lender_id == lender.id)
                .all()
            )

            engine = RuleEngine(application_context)
            evaluation = engine.evaluate_lender(lender, rules)

            match = MatchResult(
                application_id=loan_request_id,
                lender_name=lender.name,
                eligible=evaluation.eligible,
                score=evaluation.score,
                reason=", ".join(evaluation.reasons),
            )

            self.db.add(match)
            results.append(match)

        self.db.commit()
        return results
