from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class Business(Base):
    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True)
    industry = Column(String(100), nullable=False)
    state = Column(String(50), nullable=False)
    years_in_business = Column(Integer)
    annual_revenue = Column(Float)
