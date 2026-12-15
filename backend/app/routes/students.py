from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .. import crud
from ..database import get_db
from ..models import Student
from ..schemas import StudentCreate, StudentOut, StudentUpdate

router = APIRouter(prefix="/api/students", tags=["students"])


@router.get("", response_model=list[StudentOut])
def get_students(search: str = "", grade: str = "", db: Session = Depends(get_db)):
    return crud.list_students(db, search, grade)


@router.get("/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.post("", response_model=StudentOut, status_code=201)
def add_student(data: StudentCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_student(db, data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="That admission number is already in use")


@router.put("/{student_id}", response_model=StudentOut)
def edit_student(student_id: int, data: StudentUpdate, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    try:
        return crud.update_student(db, student, data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="That admission number is already in use")


@router.delete("/{student_id}", status_code=204)
def remove_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
