from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.services.n8n_client import trigger_n8n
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
    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # assignment_id simulated
    assignment_id = 1
    file_url = f"{BACKEND_BASE_URL}/files/{filename}"
    trigger_n8n(file_path, assignment_id, file_url=file_url)

    return {
        "message": "Assignment uploaded",
        "assignment_id": assignment_id,
        "file_url": file_url,
    }


@router.get("/files/{filename}")
def download_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.isfile(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, filename=filename)
