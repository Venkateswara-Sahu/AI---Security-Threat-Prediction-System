from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from .database import Base

class Incident(Base):
    __tablename__ = "incidents"
    id = Column(Integer, primary_key=True, index=True)
    label = Column(String(64), index=True)          # e.g., no_helmet
    confidence = Column(Float)
    source = Column(String(128))                    # camera id / RTSP name
    image_path = Column(String(256))                # stored snapshot path
    summary = Column(Text)                          # NLP summary
    action = Column(String(256))                    # suggested action
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
