"""
Database seeder - creates default admin user and sample doctors on startup.
Only runs if data doesn't already exist (idempotent).
"""

from sqlalchemy.orm import Session
from app.models import User, Doctor, RoleEnum
from app.auth import hash_password


def seed_data(db: Session):
    """Seed initial data into the database."""
    _seed_admin(db)
    _seed_doctors(db)


def _seed_admin(db: Session):
    """Create default admin user if not exists."""
    existing = db.query(User).filter(User.email == "admin@hospital.com").first()
    if not existing:
        admin = User(
            name="Hospital Admin",
            email="admin@hospital.com",
            password=hash_password("admin123"),
            role=RoleEnum.ADMIN,
        )
        db.add(admin)
        db.commit()
        print("✅ Admin user seeded: admin@hospital.com / admin123")


def _seed_doctors(db: Session):
    """Create sample doctors if none exist."""
    count = db.query(Doctor).count()
    if count == 0:
        doctors = [
            Doctor(name="Dr. Rajesh Kumar", designation="CEO"),
            Doctor(name="Dr. Priya Sharma", designation="CFO"),
            Doctor(name="Dr. Anil Mehta", designation="CMO"),
            Doctor(name="Dr. Sneha Patel", designation="VP"),
            Doctor(name="Dr. Vikram Singh", designation="Manager"),
        ]
        db.add_all(doctors)
        db.commit()
        print("✅ 5 sample doctors seeded (CEO, CFO, CMO, VP, Manager)")
