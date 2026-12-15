# Campus — Student Management System

A responsive school student directory with a React frontend and FastAPI/SQLite backend. Administrators can create, view, search, filter, update, and delete student records, including personal, academic, address, and parent/guardian details.

## Requirements

- Python 3.10 or newer
- Node.js 18 or newer and npm

## Start the backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`; interactive API docs are at `http://localhost:8000/docs`. SQLite creates `backend/school.db` automatically. Set `DATABASE_URL` to use another SQLAlchemy database URL.

## Start the frontend

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The frontend expects the API at `http://localhost:8000/api`; set `VITE_API_URL` in `frontend/.env` to override it.

## API

- `GET /api/students?search=&grade=` — list, search, and filter
- `POST /api/students` — create
- `GET /api/students/{id}` — profile
- `PUT /api/students/{id}` — update
- `DELETE /api/students/{id}` — delete
- `GET /api/health` — health check

Admission numbers are unique. No sample student records are inserted, so the dashboard starts in a clean state.
