from sqlalchemy import Column, Integer, String
from app.database.db import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    fingerprint_id = Column(String, unique=True, index=True)   # AS608 template ID
    name = Column(String)
    age = Column(Integer)
    medical_history = Column(String)
    allergies = Column(String)
    medications = Column(String)
