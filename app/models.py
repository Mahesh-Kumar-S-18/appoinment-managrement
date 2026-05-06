"""
SQLAlchemy ORM models for the Hospital Appointment system.
"""

import enum
from sqlalchemy import Column, Integer, String, Date, Enum, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base


class RoleEnum(str, enum.Enum):
    """User role enumeration."""
    ADMIN = "ADMIN"
    PATIENT = "PATIENT"


class AppointmentStatusEnum(str, enum.Enum):
    """Appointment status enumeration."""
    BOOKED = "BOOKED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"


class User(Base):
    """User model - represents both Admin and Patient accounts."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True, index=True)
    password = Column(String(255), nullable=False)
    role = Column(Enum(RoleEnum), nullable=False, default=RoleEnum.PATIENT)

    appointments = relationship("Appointment", back_populates="user")


class Doctor(Base):
    """Doctor model - represents hospital doctors/executives."""
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    designation = Column(String(50), nullable=False)

    appointments = relationship("Appointment", back_populates="doctor")


class Appointment(Base):
    """Appointment model - represents a booked appointment."""
    __tablename__ = "appointments"
    __table_args__ = (
        UniqueConstraint("doctor_id", "date", "time_slot", name="unique_doctor_date_slot"),
    )

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    date = Column(Date, nullable=False)
    time_slot = Column(String(20), nullable=False)
    status = Column(Enum(AppointmentStatusEnum), nullable=False, default=AppointmentStatusEnum.BOOKED)

    user = relationship("User", back_populates="appointments")
    doctor = relationship("Doctor", back_populates="appointments")
