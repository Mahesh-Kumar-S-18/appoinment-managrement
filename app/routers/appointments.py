"""
Appointment management routes with business logic enforcement.
"""

from datetime import date as date_type, time, timedelta, datetime
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Appointment, Doctor, User, RoleEnum, AppointmentStatusEnum
from app.schemas import AppointmentRequest, AppointmentResponse
from app.dependencies import get_current_user
from app.config import (
    MAX_APPOINTMENTS_PER_DAY,
    SLOT_DURATION_MINUTES,
    WORKING_HOURS_START,
    WORKING_HOURS_END,
)

router = APIRouter(prefix="/api/appointments", tags=["Appointments"])


def generate_time_slots() -> List[str]:
    """Generate all time slots based on working hours and slot duration."""
    slots = []
    current = time(WORKING_HOURS_START, 0)
    end = time(WORKING_HOURS_END, 0)

    while True:
        # Calculate slot end time
        slot_start_dt = datetime.combine(date_type.today(), current)
        slot_end_dt = slot_start_dt + timedelta(minutes=SLOT_DURATION_MINUTES)
        slot_end = slot_end_dt.time()

        if slot_end > end:
            break

        slot_str = f"{current.strftime('%H:%M')}-{slot_end.strftime('%H:%M')}"
        slots.append(slot_str)
        current = slot_end

    return slots


def appointment_to_response(appt: Appointment) -> AppointmentResponse:
    """Convert an Appointment model to an AppointmentResponse schema."""
    return AppointmentResponse(
        id=appt.id,
        patientName=appt.user.name,
        patientEmail=appt.user.email,
        doctorName=appt.doctor.name,
        doctorDesignation=appt.doctor.designation,
        date=str(appt.date),
        timeSlot=appt.time_slot,
        status=appt.status.value,
    )


@router.post("/book", response_model=AppointmentResponse, status_code=status.HTTP_201_CREATED)
def book_appointment(
    request: AppointmentRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Book a new appointment.
    Enforces: date validation, daily limit (20), duplicate slot check.
    """
    # 1. Parse and validate the date
    try:
        appt_date = date_type.fromisoformat(request.date)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")

    if appt_date < date_type.today():
        raise HTTPException(status_code=400, detail="Cannot book appointments in the past")

    # 2. Validate the time slot
    valid_slots = generate_time_slots()
    if request.timeSlot not in valid_slots:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid time slot: {request.timeSlot}. Valid slots are within {WORKING_HOURS_START}:00-{WORKING_HOURS_END}:00",
        )

    # 3. Find the doctor
    doctor = db.query(Doctor).filter(Doctor.id == request.doctorId).first()
    if not doctor:
        raise HTTPException(status_code=404, detail=f"Doctor not found with ID: {request.doctorId}")

    # 4. Check daily appointment limit
    daily_count = db.query(Appointment).filter(Appointment.date == appt_date).count()
    if daily_count >= MAX_APPOINTMENTS_PER_DAY:
        raise HTTPException(
            status_code=409,
            detail=f"Maximum appointments ({MAX_APPOINTMENTS_PER_DAY}) reached for {appt_date}. Please select another date.",
        )

    # 5. Check if time slot is already booked for this doctor
    existing = (
        db.query(Appointment)
        .filter(
            Appointment.doctor_id == doctor.id,
            Appointment.date == appt_date,
            Appointment.time_slot == request.timeSlot,
        )
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=409,
            detail=f"Time slot {request.timeSlot} is already booked for Dr. {doctor.name} on {appt_date}",
        )

    # 6. Create and save the appointment
    appointment = Appointment(
        user_id=current_user.id,
        doctor_id=doctor.id,
        date=appt_date,
        time_slot=request.timeSlot,
        status=AppointmentStatusEnum.BOOKED,
    )
    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment_to_response(appointment)


@router.get("", response_model=List[AppointmentResponse])
def get_appointments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get appointments. Admin sees all, Patient sees only their own.
    """
    if current_user.role == RoleEnum.ADMIN:
        appointments = db.query(Appointment).all()
    else:
        appointments = db.query(Appointment).filter(Appointment.user_id == current_user.id).all()

    return [appointment_to_response(a) for a in appointments]


@router.get("/slots", response_model=List[str])
def get_available_slots(
    doctorId: int = Query(..., description="Doctor ID"),
    date_str: str = Query(..., alias="date", description="Date in YYYY-MM-DD format"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get available time slots for a doctor on a specific date."""
    try:
        appt_date = date_type.fromisoformat(date_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")

    all_slots = generate_time_slots()

    # Find booked slots for this doctor on this date
    booked = (
        db.query(Appointment.time_slot)
        .filter(Appointment.doctor_id == doctorId, Appointment.date == appt_date)
        .all()
    )
    booked_slots = {row[0] for row in booked}

    return [s for s in all_slots if s not in booked_slots]


@router.get("/all-slots", response_model=List[str])
def get_all_slots(current_user: User = Depends(get_current_user)):
    """Get all configured time slots."""
    return generate_time_slots()
