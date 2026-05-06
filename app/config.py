"""
Hospital Appointment Management Portal - Configuration
Loads settings from environment variables with sensible defaults.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Database
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "root")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "hospital_db")
raw_db_url = os.getenv("DATABASE_URL", os.getenv("DB_URL", "sqlite:///./hospital.db"))
# SQLAlchemy 1.4+ requires postgresql:// instead of postgres://
if raw_db_url.startswith("postgres://"):
    raw_db_url = raw_db_url.replace("postgres://", "postgresql://", 1)
DB_URL = raw_db_url


# JWT
JWT_SECRET = os.getenv("JWT_SECRET", "HospitalAppointmentSecretKeyThatIsAtLeast256BitsLongForHS256Algorithm2024")
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 24

# Appointment rules
MAX_APPOINTMENTS_PER_DAY = int(os.getenv("MAX_APPOINTMENTS_PER_DAY", "20"))
SLOT_DURATION_MINUTES = int(os.getenv("SLOT_DURATION_MINUTES", "30"))
WORKING_HOURS_START = int(os.getenv("WORKING_HOURS_START", "9"))
WORKING_HOURS_END = int(os.getenv("WORKING_HOURS_END", "17"))
