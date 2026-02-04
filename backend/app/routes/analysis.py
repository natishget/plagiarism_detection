from fastapi import APIRouter
from app.models import AnalysisResult
from app.database import SessionLocal

router = APIRouter(prefix="/analysis", tags=["analysis"])

@router.get("/{assignment_id}")
def get_analysis(assignment_id: int):
    return {
        "assignment_id": assignment_id,
        "plagiarism_score": 0.18,
        "confidence_score": 0.92,
        "message": "Analysis retrieved successfully"
    }

@router.get("/")
def list_analyses():
    session = SessionLocal()
    try:
        analyses = session.query(AnalysisResult).all()
        return analyses
    finally:
        session.close()
