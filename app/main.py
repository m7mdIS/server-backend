from fastapi import FastAPI
from app.api import fingerprint, patient
from app.database.db import Base, engine

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Medical Emergency Server",
    version="1.0"
)

app.include_router(fingerprint.router, prefix="/fingerprint")
app.include_router(patient.router, prefix="/patient")
