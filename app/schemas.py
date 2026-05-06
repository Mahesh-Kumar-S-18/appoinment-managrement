"""
Pydantic schemas (DTOs) for request/response validation.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional


# ---- Auth Schemas ----

class RegisterRequest(BaseModel):
    """Schema for user registration."""
    name: str = Field(..., min_length=2, max_length=100, description="Full name")
    email: EmailStr = Field(..., description="Email address")
    password: str = Field(..., min_length=6, max_length=100, description="Password (min 6 chars)")


class LoginRequest(BaseModel):
    """Schema for user login."""
    email: EmailStr = Field(..., description="Email address")
    password: str = Field(..., description="Password")


class LoginResponse(BaseModel):
    """Schema for login response with JWT token."""
    token: str
    name: str
    email: str
    role: str


class MessageResponse(BaseModel):
    """Generic message response."""
    message: str


# ---- Doctor Schemas ----

class DoctorRequest(BaseModel):
    """Schema for creating/updating a doctor."""
    name: str = Field(..., min_length=2, max_length=100, description="Doctor name")
    designation: str = Field(..., min_length=2, max_length=50, description="Designation (CEO, CFO, CMO, VP, Manager)")


class DoctorResponse(BaseModel):
    """Schema for doctor data in responses."""
    id: int
    name: str
    designation: str

    class Config:
        from_attributes = True


# ---- Appointment Schemas ----

class AppointmentRequest(BaseModel):
    """Schema for booking an appointment."""
    doctorId: int = Field(..., description="Doctor ID")
    date: str = Field(..., description="Date in YYYY-MM-DD format")
    timeSlot: str = Field(..., description="Time slot e.g. 09:00-09:30")


class AppointmentResponse(BaseModel):
    """Schema for appointment data in responses."""
    id: int
    patientName: str
    patientEmail: str
    doctorName: str
    doctorDesignation: str
    date: str
    timeSlot: str
    status: str
