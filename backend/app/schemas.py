from pydantic import BaseModel, ConfigDict, Field


class StudentBase(BaseModel):
    admission_number: str = Field(min_length=1, max_length=40)
    first_name: str = Field(min_length=1, max_length=80)
    last_name: str = Field(min_length=1, max_length=80)
    grade: str = Field(min_length=1, max_length=30)
    section: str = Field(default="A", max_length=10)
    date_of_birth: str = ""
    gender: str = ""
    email: str = ""
    phone: str = ""
    address: str = ""
    parent_name: str = ""
    parent_phone: str = ""


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentOut(StudentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
