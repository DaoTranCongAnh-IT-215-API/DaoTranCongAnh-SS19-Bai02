from fastapi import status, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload
from models import ClinicModel, DoctorModel, LicenseModel
from schemas import ClinicCreate, DoctorUpdate, DoctorResponse

def create_clinic(db: Session, clinic: ClinicCreate):
    try:
        new_clinic = ClinicModel(
            clinic_name = clinic.clinic_name,
            specialty = clinic.specialty
        )
        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "message": "Thêm thành công",
                "data": new_clinic
            }
        )
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi không xác định"
        )
    
def get_clinics(db: Session, clinic_id: int):
    try:
        find_clinic = db.query(ClinicModel).options(joinedload(ClinicModel.doctor)).filter(ClinicModel.id == clinic_id).first()
        if find_clinic is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Not Found"
            )
        return {
            "message": "Lấy thành công",
            "data": find_clinic
        }
    except:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi không xác định"
        )
    
def update_doctor(db: Session, doctor_id: int, doctor: DoctorUpdate):
    try:
        find_doctor = db.query(DoctorModel).filter(DoctorModel.id == doctor_id).first()
        if find_doctor is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Not Found"
            )
        doctor_data = DoctorModel(
            doctor_code = doctor.doctor_code,
            salary = doctor.salary,
            clinic_id = doctor.clinic_id
        )
        update_data = doctor_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(find_doctor, key, value)
        db.commit()
        db.refresh(find_doctor)
        return {
            "message": "Cập nhật thành công",
            "data": DoctorResponse(find_doctor)
        }
    except:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi không xác định"
        )
    
def delete_license(db: Session, license_id: int):
    try:
        find_license = db.query(LicenseModel).filter(LicenseModel.id == license_id).first()
        if find_license is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Not Found"
            )
        db.delete(find_license)
        db.commit()
        return {
            "message": "Xóa thành công",
            "data": find_license
        }
    except:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi không xác định"
        )