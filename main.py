from pydantic import BaseModel, Field, EmailStr
from fastapi import FastAPI
students = [{
    "full_name": "Nguyen Van A",
    "email": "vana@example.com",
    "age": 20,
    "phone": "0987654321",
    "course": "python",
    "note": "Muon hoc lop buoi toi"
}]

app = FastAPI()


class Student(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int = Field(gt=0, lt=60)
    phone: str = Field(min_length=10, max_length=10)
    course: str
    note: str = None


@app.post("/students/register")
def students_register(student: Student):
    students.append(student.model_dump())

    return {
        "messager": 'thêm sinh viên thành công',
        "data": students
    }
