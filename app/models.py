from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class ClinicModel(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True, autoincrement=True)
    clinic_name = Column(String, nullable=False)
    specialty = Column(String, nullable=False)

    doctor = relationship("DoctorModel", back_populates="clinic")

class DoctorModel(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, autoincrement=True)
    doctor_code = Column(String, nullable=False, unique=True)
    salary = Column(Float, nullable=False)
    clinic_id = Column(Integer, ForeignKey("clinics.id"))

    clinic = relationship("ClinicModel", back_populates="doctor")
    license = relationship("LicenseModel", back_populates="doctor", uselist=False)
    
class LicenseModel(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_number = Column(String, nullable=False, unique=True)
    issue_by = Column(String, nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), unique=True)

    doctor = relationship("DoctorModel", back_populates="license")