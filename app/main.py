from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db, Base, engine
import models
from schemas import ClinicCreate, DoctorUpdate
import service

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def get_root():
    return "Server đang khởi động"

@app.post("/clinics")
def create_clinic(clinic: ClinicCreate, db: Session = Depends(get_db)):
    return service.create_clinic(db, clinic)

@app.get("/clinics/{clinic_id}")
def get_clinics(clinic_id: int, db: Session = Depends(get_db)):
    return service.get_clinics(db, clinic_id)

@app.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: int, doctor: DoctorUpdate, db: Session = Depends(get_db)):
    return service.update_doctor(db, doctor_id, doctor)

@app.delete("/licenses/{license_id}")
def delete_license(license_id: int, db: Session = Depends(get_db)):
    return service.delete_license(db, license_id)