from sqlalchemy import Column, Integer, Float, String, ForeignKey
from app.core.database import Base


class LoanRequest(Base):
    __tablename__ = "loan_requests"

    id = Column(Integer, primary_key=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)

    amount = Column(Float, nullable=False)
    term_months = Column(Integer)
    equipment_type = Column(String(100))
    equipment_year = Column(Integer)
