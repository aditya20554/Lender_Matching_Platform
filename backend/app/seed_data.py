from app.core.database import SessionLocal
from app.models.lender import Lender, PolicyRule
from app.models.business import Business
from app.models.loan import LoanRequest
from app.models.guarantor import PersonalGuarantor
from app.models.business_credit import BusinessCredit
from app.models.match_result import MatchResult

def seed_data():
    db = SessionLocal()

    try:
        # -----------------------
        # Clear existing data (safe for dev)
        # Order matters due to FK constraints
        # -----------------------
        db.query(PolicyRule).delete()
        db.query(Lender).delete()
        db.query(MatchResult).delete()
        db.query(BusinessCredit).delete()
        db.query(PersonalGuarantor).delete()
        db.query(LoanRequest).delete()
        db.query(Business).delete()

        db.commit()

        # -----------------------
        # Lender 1: Stearns Bank
        # -----------------------
        stearns = Lender(name="Stearns Bank")
        db.add(stearns)
        db.commit()
        db.refresh(stearns)

        stearns_rules = [
            PolicyRule(
                lender_id=stearns.id,
                field="fico_score",
                operator=">=",
                value=680,
                is_hard_rule=True,
                reason="Minimum FICO score of 680 required"
            ),
            PolicyRule(
                lender_id=stearns.id,
                field="years_in_business",
                operator=">=",
                value=2,
                is_hard_rule=True,
                reason="Business must be operating for at least 2 years"
            ),
            PolicyRule(
                lender_id=stearns.id,
                field="paynet_score",
                operator=">=",
                value=665,
                is_hard_rule=False,
                weight=10,
                reason="Preferred PayNet score is 665+"
            ),
            PolicyRule(
                lender_id=stearns.id,
                field="has_bankruptcy_last_7_years",
                operator="==",
                value=False,
                is_hard_rule=True,
                reason="Bankruptcy within last 7 years not allowed"
            ),
            PolicyRule(
                lender_id=stearns.id,
                field="loan_amount",
                operator="<=",
                value=500000,
                is_hard_rule=False,
                weight=20,
                reason="Preferred loan amount is under $500k"
            ),
        ]
        db.add_all(stearns_rules)
        db.commit()

        # -----------------------
        # Lender 2: Apex Commercial Capital
        # -----------------------
        apex = Lender(name="Apex Commercial Capital")
        db.add(apex)
        db.commit()
        db.refresh(apex)

        apex_rules = [
            PolicyRule(
                lender_id=apex.id,
                field="fico_score",
                operator=">=",
                value=620,
                is_hard_rule=True,
                reason="Minimum FICO score of 620 required"
            ),
            PolicyRule(
                lender_id=apex.id,
                field="equipment_type",
                operator="in",
                value=["construction", "manufacturing"],
                is_hard_rule=True,
                reason="Only construction and manufacturing equipment supported"
            ),
        ]
        db.add_all(apex_rules)
        db.commit()

        # -----------------------
        # Sample Application Data
        # Business + LoanRequest + Guarantor + BusinessCredit
        # -----------------------
        business = Business(
            industry="Construction",
            state="TX",
            years_in_business=3,
            annual_revenue=1200000
        )
        db.add(business)
        db.commit()
        db.refresh(business)

        loan = LoanRequest(
            business_id=business.id,
            amount=10000,
            term_months=20,
            equipment_type="construction",
            equipment_year=2025
        )
        db.add(loan)
        db.commit()
        db.refresh(loan)

        guarantor = PersonalGuarantor(
            business_id=business.id,
            fico_score=710,
            has_bankruptcy_last_7_years=False,
            has_recent_delinquency=False
        )
        db.add(guarantor)
        db.commit()
        db.refresh(guarantor)

        credit = BusinessCredit(
            business_id=business.id,
            paynet_score=670,
            trade_lines_count=5,
            trade_lines=[{"vendor": "ABC Supplies", "status": "Pays as agreed"}]
        )
        db.add(credit)
        db.commit()
        db.refresh(credit)

        print(" Seed data inserted successfully.")
        print(f"Sample business_id={business.id}, loan_request_id={loan.id}")

    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
    print("completed seeding")
