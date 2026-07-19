from pydantic import BaseModel, ConfigDict
from typing import Optional

class ClinicCreate(BaseModel):
    clinic_name: str
    specialty: str

class ClinicDetailResponse(ClinicCreate):
    id: int
    doctor: Optional[DoctorResponse]

    model_config = ConfigDict(from_attributes=True)

class DoctorUpdate(BaseModel):
    doctor_code: str | None
    salary: float | None
    clinic_id: int | None

class DoctorResponse(DoctorUpdate):
    id: int

    model_config = ConfigDict(from_attributes=True)

class LicenseResponse(BaseModel):
    id: int
    license_number: str
    issue_by: str
    doctor_id: int