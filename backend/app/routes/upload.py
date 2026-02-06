from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.services.n8n_client import trigger_n8n
from app.database import SessionLocal
from app.models import Assignment
from app.auth import get_current_user
import shutil
import os
import uuid
from fastapi.responses import FileResponse

router = APIRouter(prefix="/upload", tags=["upload"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
BACKEND_BASE_URL = os.getenv("BACKEND_BASE_URL", "http://backend:8000")

@router.post("/")
def upload_assignment(file: UploadFile = File(...), current_user=Depends(get_current_user)):
    session = SessionLocal()
    safe_name = (file.filename or "upload").replace("\x00", "")
    safe_name = os.path.basename(safe_name)
    filename = f"{uuid.uuid4()}_{safe_name}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        original_text = None
        word_count = None
        try:
            if file.content_type and file.content_type.startswith("text/"):
                with open(file_path, "rb") as uploaded:
                    content = uploaded.read()
                decoded = content.decode("utf-8", errors="ignore")
                decoded = decoded.replace("\x00", "").strip()
                if decoded:
                    original_text = decoded
                    word_count = len(decoded.split())
        except Exception:
            pass

        assignment = Assignment(
            student_id=current_user.id,
            filename=filename,
            original_text=original_text,
            word_count=word_count,
        )
        session.add(assignment)
        session.commit()
        session.refresh(assignment)

        file_url = f"{BACKEND_BASE_URL}/files/{filename}"
        n8n_shared_path = f"/home/node/.n8n-files/uploads/{filename}"
        print(f"Triggering n8n with file path: {n8n_shared_path} and file URL: {file_url}")
        trigger_n8n(
            n8n_shared_path,
            assignment.id,
            file_url=file_url,
            student_id=current_user.id,
        )

        return {
            "message": "Assignment uploaded",
            "assignment_id": assignment.id,
            "file_url": file_url,
        }
    finally:
        session.close()


@router.get("/files/{filename}")
def download_file(filename: str, current_user=Depends(get_current_user)):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.isfile(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, filename=filename)
