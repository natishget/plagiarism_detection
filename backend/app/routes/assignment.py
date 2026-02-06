from app.models import Assignment
from app.database import SessionLocal
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/assignment", tags=["assignment"])

@router.get("/")
def get_assignments():
    print("Fetching all assignments")
    session = SessionLocal()
    try:
        assignments = session.query(Assignment).all()
        print(assignments)
        return assignments
    finally:
        session.close()

