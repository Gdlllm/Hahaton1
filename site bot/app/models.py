from sqlalchemy import Column, Integer, Text, String, JSON, DateTime
from .db import Base

class Complaint(Base):
    __tablename__ = "complaints_raw"
    id = Column(Integer, primary_key=True)
    received_at = Column(DateTime, nullable=False)
    text = Column(Text, nullable=False)

class LlmResult(Base):
    __tablename__ = "llm_results"
    id = Column(Integer, primary_key=True)
    complaint_id = Column(Integer, nullable=False, index=True)
    language = Column(String(10), nullable=False)
    priority = Column(String(10), nullable=False)         # low|medium|high|critical
    tuple_object = Column(String(120))
    tuple_time = Column(String(40))
    tuple_place = Column(String(160))
    tuple_aspect = Column(String(40))                     # punctuality|crowding|...
    recommendation_kk = Column(Text, nullable=False)
    raw_json = Column(JSON, nullable=False)
