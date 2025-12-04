from pydantic import BaseModel

class PatientCreate(BaseModel):
    fingerprint_id: str
    name: str
    age: int
    medical_history: str
    allergies: str
    medications: str

class PatientOut(BaseModel):
    id: int
    fingerprint_id: str
    name: str
    age: int
    medical_history: str
    allergies: str
    medications: str

    class Config:
        orm_mode = True
