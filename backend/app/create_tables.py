from app.core.database import engine, Base

# Import all models so SQLAlchemy knows about them
from app.models.business import Business
from app.models.loan import LoanRequest
from app.models.lender import Lender, PolicyRule
from app.models.match_result import MatchResult
from app.models.guarantor import PersonalGuarantor
from app.models.business_credit import BusinessCredit

def create_tables():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")

if __name__ == "__main__":
    create_tables()
