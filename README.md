DriveGuard
Intelligent Vehicle Authorization and Immobilization System

DriveGuard is a college prototype that aims to ensure a vehicle is operated only by an eligible driver authorized by its owner. It combines a mobile app, backend services, a database, an admin dashboard, and an ESP32-based hardware demonstration.
Note: The current project is a prototype. Government verification is simulated using mock providers. Hardware testing is limited to a low-voltage ignition simulation and must not be connected to a real vehicle.

Features
- Driver registration and authentication.
- Identity and driving-licence verification workflow.
- Vehicle registration and owner-driver authorization.
- Eligibility checks based on licence status and relevant legal restrictions.
- Secure, short-lived authorization for registered hardware.
- Access-attempt logging and admin monitoring.
Tech Stack
Component	Technology
Mobile app	Flutter, Dart
Backend	Python, FastAPI
Database	PostgreSQL
ORM & migrations	SQLAlchemy, Alembic
Hardware prototype	ESP32, relay
Admin dashboard	React
Version control	Git, GitHub
Project Structure
DriveGuard/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── verification/
│   ├── migrations/
│   ├── tests/
│   └── requirements.txt
├── mobile_app/
├── admin_dashboard/
├── hardware/
├── docs/
└── README.md
Backend Setup
Requirements: Python 3.13+, PostgreSQL, and Git.
1. Clone the repository and enter the backend folder:
   git clone https://github.com/Paritosh-Katke/DriveGuard.git
   cd DriveGuard/backend
2. Create and activate a virtual environment (Windows PowerShell):
   python -m venv venv
   .\venv\Scripts\Activate.ps1
3. Install dependencies:
   python -m pip install -r requirements.txt
4. Create a PostgreSQL database named driveguard_db.
5. Create backend/.env with your local database settings:
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=driveguard_db
   DB_USER=postgres
   DB_PASSWORD=YOUR_DATABASE_PASSWORD
6. Apply migrations and start the API (from the backend folder):
   python -m alembic upgrade head
   python -m uvicorn app.main:app --reload
The API will be available at http://127.0.0.1:8000.
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health
Database
The initial database foundation includes 12 application tables:

users, driver_profiles, identity_verifications, driving_licences, vehicles, vehicle_authorizations, challans, legal_restrictions, verification_logs, access_attempts, device_registry, and authorization_tokens.

Alembic also maintains an alembic_version table to track migrations.
Development Status
Completed: Project setup, FastAPI foundation, PostgreSQL connection, SQLAlchemy models, and initial Alembic migrations.

In progress / planned: Authentication, verification workflows, eligibility rules, vehicle APIs, secure device authorization, Flutter app, ESP32 integration, admin dashboard, and end-to-end testing.
Security & Safety
- The backend is the source of truth for eligibility and authorization.
- Never commit .env files, passwords, or secret keys.
- Use short-lived, device-bound authorization tokens.
- Do not treat ordinary unpaid challans as automatic licence disqualification.
- Never cut power to a real vehicle while it is moving; prototype hardware must remain a low-voltage simulation.
Repository
GitHub – DriveGuard
