from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.services.n8n_client import trigger_n8n
from app.database import SessionLocal
from app.models import Assignment, Student
import shutil
import os
import uuid
from fastapi.responses import FileResponse

router = APIRouter(prefix="/upload", tags=["upload"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
BACKEND_BASE_URL = os.getenv("BACKEND_BASE_URL", "http://backend:8000")

@router.post("/")
def upload_assignment(file: UploadFile = File(...)):
    session = SessionLocal()
    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        student = session.query(Student).filter(Student.email == "student@test.com").first()
        if not student:
            student = Student(
                email="student@test.com",
                password="placeholder",
                role="student",
                full_name="Student",
            )
            session.add(student)
            session.commit()
            session.refresh(student)

        assignment = Assignment(
            student_id=student.id,
            filename=filename,
        )
        session.add(assignment)
        session.commit()
        session.refresh(assignment)

        file_url = f"{BACKEND_BASE_URL}/files/{filename}"
        n8n_shared_path = f"/home/node/.n8n-files/uploads/{filename}"
        print(f"Triggering n8n with file path: {n8n_shared_path} and file URL: {file_url}")
        trigger_n8n(n8n_shared_path, assignment.id, file_url=file_url)

        return {
            "message": "Assignment uploaded",
            "assignment_id": assignment.id,
            "file_url": file_url,
        }
    finally:
        session.close()


@router.get("/files/{filename}")
def download_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.isfile(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, filename=filename)
