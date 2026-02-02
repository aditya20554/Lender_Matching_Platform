from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy import JSON
from app.core.database import Base


class BusinessCredit(Base):
    __tablename__ = "business_credits"

    id = Column(Integer, primary_key=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)

    paynet_score = Column(Integer, nullable=True)

    # keep tradelines simple: count + optional JSON details
    trade_lines_count = Column(Integer, default=0)
    trade_lines = Column(JSON, nullable=True)  # optional: list of tradelines summary
