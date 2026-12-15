from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routes.students import router as students_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="School Student Management API", version="1.0.0", description="Manage student records for a school.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
app.include_router(students_router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
