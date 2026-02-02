from sqlalchemy import Column, Integer, Boolean, ForeignKey
from app.core.database import Base


class PersonalGuarantor(Base):
    __tablename__ = "personal_guarantors"

    id = Column(Integer, primary_key=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)

    fico_score = Column(Integer, nullable=False)

    # credit flags (keep minimal)
    has_bankruptcy_last_7_years = Column(Boolean, default=False)
    has_recent_delinquency = Column(Boolean, default=False)
