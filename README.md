# 🏥 MedConnect — Hospital Appointment Management Portal

A full-stack Hospital Appointment Management System built with **Python (FastAPI)**, **MySQL**, **JWT Authentication**, and a modern **HTML/CSS/JS** frontend.

---

## 📋 Features

### Patient
- Register & login with JWT authentication
- View list of doctors (CEO, CFO, CMO, VP, Manager)
- Select date and time slot
- Book appointment with duplicate & daily limit protection
- View appointment status

### Admin
- Add / edit / delete doctors
- View all appointments across all patients
- Dashboard with real-time stats

### Business Logic
- ✅ Maximum **20 appointments per day**
- ✅ **8 working hours** (9 AM – 5 PM)
- ✅ Configurable time slots (**30 min** or 1 hour)
- ✅ Prevents duplicate bookings for same time slot
- ✅ Input validation on all endpoints

---

## 🏗️ Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Backend     | Python 3.11, FastAPI                |
| Database    | MySQL 8.x, SQLAlchemy              |
| Security    | JWT (python-jose), BCrypt (passlib) |
| API Docs    | Swagger UI (built into FastAPI)     |
| Frontend    | HTML5, CSS3, Vanilla JavaScript     |
| Deployment  | Docker, Render                      |

---

## 📁 Project Structure

```
hospital-appointment/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py             # Environment configuration
│   ├── database.py           # SQLAlchemy setup
│   ├── models.py             # ORM models (User, Doctor, Appointment)
│   ├── schemas.py            # Pydantic DTOs
│   ├── auth.py               # JWT & password utilities
│   ├── dependencies.py       # Auth dependencies
│   ├── seed.py               # Data seeder
│   └── routers/
│       ├── __init__.py
│       ├── auth.py           # POST /auth/register, /auth/login
│       ├── doctors.py        # CRUD /api/doctors
│       └── appointments.py   # /api/appointments/*
├── static/
│   ├── css/style.css
│   ├── js/app.js
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── book-appointment.html
│   └── admin.html
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

---

## 🚀 Quick Start (Local)

### Prerequisites
- Python 3.10+
- MySQL 8.x running locally

### 1. Create MySQL Database

```sql
CREATE DATABASE hospital_db;
```

### 2. Set Environment Variables (optional — defaults work for local)

```bash
set DB_HOST=localhost
set DB_PORT=3306
set DB_NAME=hospital_db
set DB_USER=root
set DB_PASS=root
set JWT_SECRET=HospitalAppointmentSecretKeyThatIsAtLeast256BitsLongForHS256Algorithm2024
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the App

```bash
uvicorn app.main:app --reload --port 8080
```

### 5. Access the App

| URL                                  | Description          |
|--------------------------------------|----------------------|
| http://localhost:8080                 | Landing page         |
| http://localhost:8080/login.html      | Login                |
| http://localhost:8080/register.html   | Register             |
| http://localhost:8080/dashboard.html  | Patient dashboard    |
| http://localhost:8080/admin.html      | Admin panel          |
| http://localhost:8080/docs            | Swagger API docs     |
| http://localhost:8080/redoc           | ReDoc API docs       |

### 6. Default Admin Credentials

```
Email:    admin@hospital.com
Password: admin123
```

---

## 🐳 Docker

### Build & Run

```bash
docker build -t hospital-app .
docker run -p 8080:8080 \
  -e DB_HOST=host.docker.internal \
  -e DB_PORT=3306 \
  -e DB_NAME=hospital_db \
  -e DB_USER=root \
  -e DB_PASS=root \
  -e JWT_SECRET=YourSuperSecretKeyHere256BitsMinimumForHS256 \
  hospital-app
```

Or use a full DB_URL:

```bash
docker run -p 8080:8080 \
  -e DB_URL=mysql+pymysql://root:root@host.docker.internal:3306/hospital_db \
  hospital-app
```

---

## ☁️ Deploy on Render

### Step 1: Push to GitHub

### Step 2: Create a MySQL Database
Use [PlanetScale](https://planetscale.com), [Railway](https://railway.app), or [Aiven](https://aiven.io).

### Step 3: Create a Web Service on Render
1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **New → Web Service**
3. Connect your GitHub repo
4. Configure:
   - **Environment**: Docker
   - **Port**: 8080
5. Add environment variables:
   - `DB_URL` = `mysql+pymysql://user:pass@host:3306/dbname`
   - `JWT_SECRET` = a strong 256-bit secret key

### Step 4: Deploy
Render builds the Docker image and deploys automatically.

---

## 🔌 REST API Endpoints

### Authentication (Public)
| Method | Endpoint         | Description          |
|--------|------------------|----------------------|
| POST   | `/auth/register` | Register new patient |
| POST   | `/auth/login`    | Login, get JWT token |

### Doctors (Authenticated)
| Method | Endpoint            | Access  | Description      |
|--------|---------------------|---------|------------------|
| GET    | `/api/doctors`      | All     | List all doctors |
| GET    | `/api/doctors/{id}` | All     | Get doctor by ID |
| POST   | `/api/doctors`      | Admin   | Add doctor       |
| PUT    | `/api/doctors/{id}` | Admin   | Update doctor    |
| DELETE | `/api/doctors/{id}` | Admin   | Delete doctor    |

### Appointments (Authenticated)
| Method | Endpoint                      | Access  | Description            |
|--------|-------------------------------|---------|------------------------|
| POST   | `/api/appointments/book`      | Patient | Book appointment       |
| GET    | `/api/appointments`           | All     | List appointments      |
| GET    | `/api/appointments/slots`     | All     | Available slots        |
| GET    | `/api/appointments/all-slots` | All     | All configured slots   |

---

## 📝 Sample API Requests

### Register
```bash
curl -X POST http://localhost:8080/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","password":"password123"}'
```

### Login
```bash
curl -X POST http://localhost:8080/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"password123"}'
```

### Book Appointment
```bash
curl -X POST http://localhost:8080/api/appointments/book \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{"doctorId":1,"date":"2024-12-20","timeSlot":"09:00-09:30"}'
```

---

## 📄 License

This project is for educational purposes.
