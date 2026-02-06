import os
import requests

N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")

def trigger_n8n(
    file_path: str,
    assignment_id: int,
    file_url: str | None = None,
    student_id: int | None = None,
):
    payload = {
        "file_path": file_path,
        "assignment_id": assignment_id,
    }
    if student_id is not None:
        payload["student_id"] = student_id
    print(f"Triggering n8n with payload: {payload}")
    if file_url:
        payload["file_url"] = file_url
    response = requests.post(N8N_WEBHOOK_URL, json=payload)
    response.raise_for_status()
