from pydantic import BaseModel
from datetime import datetime

class IncidentCreate(BaseModel):
    label: str
    confidence: float
    source: str

class IncidentOut(BaseModel):
    id: int
    label: str
    confidence: float
    source: str
    image_path: str | None
    summary: str | None
    action: str | None
    created_at: datetime
    class Config:
        from_attributes = True
