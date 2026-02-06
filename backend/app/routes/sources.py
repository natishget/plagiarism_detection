from fastapi import APIRouter, Depends
from app.services.rag_service import search_sources
from app.auth import get_current_user

router = APIRouter(prefix="/sources", tags=["sources"])


@router.get("/")
def get_sources(topic: str, current_user=Depends(get_current_user)):
    return search_sources(topic)
