from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/incidents", tags=["incidents"])

@router.get("/", response_model=list[schemas.IncidentOut])
def list_incidents(db: Session = Depends(get_db), limit: int = 50):
    q = db.query(models.Incident).order_by(models.Incident.created_at.desc()).limit(limit)
    return q.all()
