
import csv
from pathlib import Path

from fastapi import APIRouter, HTTPException
from schemas import Student


router = APIRouter(tags=["Students"])

CSV_FILE = Path(__file__).resolve().parents[1] / "data" / "clean.csv"


def load_students():

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            students = []

            for row in reader:
                students.append({
                    "id": int(row["id"]),
                    "name": row["name"],
                    "dept": row["dept"]
                })

            return students

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Student CSV file not found"
        )


@router.get("/students", response_model=list[Student])
def get_students(dept: str | None = None):

    students = load_students()

    if dept:
        students = [
            student for student in students
            if student["dept"].lower() == dept.lower()
        ]

    return students


@router.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):

    students = load_students()

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
