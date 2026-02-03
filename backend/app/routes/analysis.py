from fastapi import APIRouter

router = APIRouter(prefix="/analysis", tags=["analysis"])

@router.get("/{assignment_id}")
def get_analysis(assignment_id: int):
    return {
        "assignment_id": assignment_id,
        "plagiarism_score": 0.18,
        "confidence_score": 0.92,
        "message": "Analysis retrieved successfully"
    }
