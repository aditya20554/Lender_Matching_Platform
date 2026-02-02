from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Text
from sqlalchemy import JSON
from app.core.database import Base


class Lender(Base):
    __tablename__ = "lenders"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)


class PolicyRule(Base):
    __tablename__ = "policy_rules"

    id = Column(Integer, primary_key=True)
    lender_id = Column(Integer, ForeignKey("lenders.id"), nullable=False)

    field = Column(String(50), nullable=False)       # e.g. fico_score
    operator = Column(String(20), nullable=False)    # >=, <=, in, not_in
    value = Column(JSON, nullable=False)

    is_hard_rule = Column(Boolean, default=True)
    weight = Column(Integer, default=0)

    reason = Column(Text)  # explanation shown to user
