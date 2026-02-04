from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.models import AnalysisResult, Assignment
from app.database import SessionLocal
from app.auth import get_current_user

router = APIRouter(prefix="/analysis", tags=["analysis"])


class AnalysisResultRequest(BaseModel):
    suggested_sources: list | dict | None = None
    plagiarism_score: float | None = None
    flagged_sections: list | dict | None = None
    research_suggestions: str | None = None
    citation_recommendations: str | None = None
    confidence_score: float | None = None

@router.get("/{assignment_id}")
def get_analysis(assignment_id: int, current_user=Depends(get_current_user)):
    session = SessionLocal()
    try:
        assignment = (
            session.query(Assignment)
            .filter(Assignment.id == assignment_id, Assignment.student_id == current_user.id)
            .first()
        )
        if not assignment:
            raise HTTPException(status_code=404, detail="Assignment not found")

        analysis = (
            session.query(AnalysisResult)
            .filter(AnalysisResult.assignment_id == assignment_id)
            .first()
        )
        if not analysis:
            raise HTTPException(status_code=404, detail="Analysis not found")

        return analysis
    finally:
        session.close()

@router.get("/")
def list_analyses(current_user=Depends(get_current_user)):
    session = SessionLocal()
    try:
        analyses = (
            session.query(AnalysisResult)
            .join(Assignment, AnalysisResult.assignment_id == Assignment.id)
            .filter(Assignment.student_id == current_user.id)
            .all()
        )
        return analyses
    finally:
        session.close()


@router.post("/{assignment_id}")
def create_analysis(
    assignment_id: int,
    payload: AnalysisResultRequest,
    current_user=Depends(get_current_user),
):
    session = SessionLocal()
    try:
        assignment = (
            session.query(Assignment)
            .filter(Assignment.id == assignment_id, Assignment.student_id == current_user.id)
            .first()
        )
        if not assignment:
            raise HTTPException(status_code=404, detail="Assignment not found")

        analysis = AnalysisResult(
            assignment_id=assignment_id,
            suggested_sources=payload.suggested_sources,
            plagiarism_score=payload.plagiarism_score,
            flagged_sections=payload.flagged_sections,
            research_suggestions=payload.research_suggestions,
            citation_recommendations=payload.citation_recommendations,
            confidence_score=payload.confidence_score,
        )
        session.add(analysis)
        session.commit()
        session.refresh(analysis)
        return analysis
    finally:
        session.close()
