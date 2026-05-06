"""
Hospital Appointment Management Portal
Main FastAPI application entry point.
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
from app.database import init_db, SessionLocal
from app.seed import seed_data
from app.routers import auth, doctors, appointments
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    # Startup: create tables and seed data
    init_db()
    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()
    print("🏥 Hospital Appointment Portal is running!")
    yield
    # Shutdown
    print("👋 Shutting down...")


app = FastAPI(
    title="Hospital Appointment Management API",
    description="REST API for managing hospital appointments, doctors, and patients.",
    version="1.0.0",
    lifespan=lifespan,
)

# ---- Register Routers ----
app.include_router(auth.router)
app.include_router(doctors.router)
app.include_router(appointments.router)

# ---- Serve Static Frontend Files ----
static_dir = os.path.join(os.path.dirname(__file__), "..", "static")

if os.path.exists(static_dir):

    app.mount("/css", StaticFiles(directory=os.path.join(static_dir, "css")), name="css")
    app.mount("/js", StaticFiles(directory=os.path.join(static_dir, "js")), name="js")

    @app.get("/", include_in_schema=False)
    async def serve_index():
        return FileResponse(os.path.join(static_dir, "index.html"))

    @app.get("/{page}.html", include_in_schema=False)
    async def serve_page(page: str):
        file_path = os.path.join(static_dir, f"{page}.html")

        if os.path.exists(file_path):
            return FileResponse(file_path)

        return FileResponse(os.path.join(static_dir, "index.html"))

else:

    @app.get("/")
    async def home():
        return {
            "message": "Hospital Appointment API Running Successfully"
        }
