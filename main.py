from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

students = [
    {
        "full_name": "Existing User",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "python",
        "phone": "0912345678"
    }
]


class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str


@app.post("/students", status_code=201)
def create_student(student: Student):

    for item in students:
        if item["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại trong hệ thống"
            )

    students.append(student.model_dump())

    return {
        "message": "Thêm học viên thành công",
        "student": student
    }