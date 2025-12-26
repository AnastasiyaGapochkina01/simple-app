from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import Admin

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/admin")
def list_admins(db: Session = Depends(get_db)):
    admins = db.query(Admin).all()
    return {"admins": [{"id": a.id, "username": a.username, "role": a.role} for a in admins]}