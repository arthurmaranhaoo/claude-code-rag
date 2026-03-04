from sqlalchemy import Column, Integer, String, Text, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    bu = Column(String(100), nullable=False, index=True)
    markets = Column(JSON, nullable=False, default=list)
    horizons = Column(JSON, nullable=False, default=list)
    brief_description = Column(Text, nullable=False)
    market_segments = Column(JSON, nullable=False, default=list)
    responsible = Column(String(255), nullable=False)
    responsible_email = Column(String(255), nullable=True)
    problem_solved = Column(Text, nullable=True)
    use_cases = Column(JSON, nullable=False, default=list)
    solutions = Column(JSON, nullable=False, default=list)
    doc_links = Column(JSON, nullable=False, default=list)
    tags = Column(JSON, nullable=False, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
