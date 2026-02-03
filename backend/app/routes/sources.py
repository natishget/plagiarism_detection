from fastapi import APIRouter
from app.services.rag_service import simple_rag_search
from fastapi import APIRouter
from app.services.rag_service import simple_rag_search

router = APIRouter(prefix="/sources", tags=["sources"])


@router.get("/")
def get_sources(topic: str):
    return simple_rag_search(topic)
router = APIRouter(prefix="/sources", tags=["sources"])

@router.get("/")
def get_sources(topic: str):
    return simple_rag_search(topic)
