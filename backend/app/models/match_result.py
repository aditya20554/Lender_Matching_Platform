from sqlalchemy import Column, Integer, Boolean, String, Float
from app.core.database import Base
from sqlalchemy import Text



class MatchResult(Base):
    __tablename__ = "match_results"

    id = Column(Integer, primary_key=True)
    application_id = Column(Integer)
    lender_name = Column(String(150), nullable=False)
    eligible = Column(Boolean)
    score = Column(Float)
    reason = Column(Text)
