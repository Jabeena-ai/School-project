from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from .models import Student
from .schemas import StudentCreate, StudentUpdate


def list_students(db: Session, search: str = "", grade: str = ""):
    query = select(Student)
    if search:
        needle = f"%{search.strip()}%"
        query = query.where(or_(Student.first_name.ilike(needle), Student.last_name.ilike(needle), Student.admission_number.ilike(needle)))
    if grade:
        query = query.where(Student.grade == grade)
    return list(db.scalars(query.order_by(Student.last_name, Student.first_name)))


def create_student(db: Session, data: StudentCreate):
    student = Student(**data.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def update_student(db: Session, student: Student, data: StudentUpdate):
    for key, value in data.model_dump().items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student
