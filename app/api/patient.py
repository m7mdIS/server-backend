from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.schemas.patient import PatientCreate, PatientOut
from app.models.patient import Patient

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add", response_model=PatientOut)
def add_patient(data: PatientCreate, db: Session = Depends(get_db)):
    patient = Patient(**data.dict())
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

@router.get("/get/{fingerprint_id}", response_model=PatientOut)
def get_patient(fingerprint_id: str, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.fingerprint_id == fingerprint_id).first()
    return patient
