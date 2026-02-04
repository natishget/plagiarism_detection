from fastapi import APIRouter
from app.services.rag_service import search_sources

router = APIRouter(prefix="/sources", tags=["sources"])


@router.get("/")
def get_sources(topic: str):
    return search_sources(topic)
