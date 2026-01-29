from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas import PatientCreate,PatientResponse
import crud


router = APIRouter(prefix="/patients",tags=["Patients"])

@router.post("/",response_model=PatientResponse)
async def create_patient_endpoint(patient: PatientCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_patient(patient,db)

@router.get("/",response_model=list[PatientResponse])
async def get_patients_endpoint(db: AsyncSession = Depends(get_db)):
    return await crud.read_patients(db)

@router.get("/{patient_id}",response_model=PatientResponse)
async def read_patient_endpoint(patient_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.read_patient(patient_id,db)

@router.put("/{patient_id}", response_model=PatientResponse)
async def update_patient_endpoint(patient_id: int, patient: PatientCreate, db: AsyncSession = Depends(get_db)):
    return await crud.update_patient(patient_id,patient,db)

@router.delete("/{patient_id}", response_model=dict)
async def delete_patient_endpoint(patient_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_patient(patient_id,db)

