from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = [
    {"std_id": 1, "name": "Mahak", "age": 20},
    {"std_id": 2, "name": "Sana", "age": 22},
    {"std_id": 3, "name": "Fiza", "age": 21},
    {"std_id": 4, "name": "Tanishka", "age": 19},
    {"std_id": 5, "name": "Arish", "age": 21},
    {"std_id": 6, "name": "Arbaj", "age": 29}
]


class Student(BaseModel):
    name: str
    age: int



@app.get("/")
def home():
    return {"Message": "Hello Team"}


@app.get("/students")
def get_students():
    try:
        return students

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong"
        )



@app.post("/students")
def create_students(student: Student):

    new_id = max(s["std_id"] for s in students) + 1

    new_student = {
        "std_id": new_id,
        "name": student.name,
        "age": student.age
    }

    students.append(new_student)

    return {
        "message": "Student created successfully",
        "student": new_student
    }



@app.delete("/students/{id}")
def delete_student(id: int):

    try:
        for student in students:
            if student["std_id"] == id:
                students.remove(student)

                return {
                    "message": "Student deleted successfully"
                }

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong"
        )



@app.put("/students/{id}")
def update_student(id: int, student: Student):

    for exist_std in students:

        if exist_std["std_id"] == id:

            exist_std["name"] = student.name
            exist_std["age"] = student.age

            return {
                "message": "Student updated successfully",
                "student": exist_std
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
