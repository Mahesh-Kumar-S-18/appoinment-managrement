"""
Doctor management routes.
GET is available to all authenticated users.
POST/PUT/DELETE require ADMIN role.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Doctor, User
from app.schemas import DoctorRequest, DoctorResponse, MessageResponse
from app.dependencies import get_current_user, require_admin

router = APIRouter(prefix="/api/doctors", tags=["Doctors"])


@router.get("", response_model=List[DoctorResponse])
def get_all_doctors(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get all doctors."""
    return db.query(Doctor).all()


@router.get("/{doctor_id}", response_model=DoctorResponse)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get a doctor by ID."""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail=f"Doctor not found with ID: {doctor_id}")
    return doctor


@router.post("", response_model=DoctorResponse, status_code=status.HTTP_201_CREATED)
def add_doctor(
    request: DoctorRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Add a new doctor (Admin only)."""
    doctor = Doctor(name=request.name, designation=request.designation)
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor


@router.put("/{doctor_id}", response_model=DoctorResponse)
def update_doctor(
    doctor_id: int,
    request: DoctorRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Update a doctor (Admin only)."""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail=f"Doctor not found with ID: {doctor_id}")
    doctor.name = request.name
    doctor.designation = request.designation
    db.commit()
    db.refresh(doctor)
    return doctor


@router.delete("/{doctor_id}", response_model=MessageResponse)
def delete_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Delete a doctor (Admin only)."""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail=f"Doctor not found with ID: {doctor_id}")
    db.delete(doctor)
    db.commit()
    return {"message": "Doctor deleted successfully"}
