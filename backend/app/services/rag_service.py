import json
import os
import random
from typing import List

from app.models import AcademicSource
from app.database import SessionLocal

try:
    from openai import OpenAI
except Exception:  # pragma: no cover - optional dependency
    OpenAI = None


EMBEDDING_DIM = 1536


def _fallback_embedding(text: str) -> List[float]:
    seed = int.from_bytes(text.encode("utf-8"), "little", signed=False) % (2**32)
    rng = random.Random(seed)
    return [rng.uniform(-1.0, 1.0) for _ in range(EMBEDDING_DIM)]


def get_embedding(text: str) -> List[float]:
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key and OpenAI is not None:
        client = OpenAI(api_key=api_key)
        result = client.embeddings.create(
            model="text-embedding-ada-002",
            input=text,
        )
        return result.data[0].embedding

    return _fallback_embedding(text)


def seed_academic_sources(session) -> None:
    if session.query(AcademicSource).first():
        return

    data_path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "academic_sources.json")
    data_path = os.path.abspath(data_path)
    if not os.path.isfile(data_path):
        return

    with open(data_path, "r", encoding="utf-8") as f:
        sources = json.load(f)

    for source in sources:
        text_for_embedding = " ".join(
            str(source.get(key, "")) for key in ["title", "authors", "abstract", "full_text"]
        ).strip()
        embedding = get_embedding(text_for_embedding) if text_for_embedding else None
        session.add(
            AcademicSource(
                title=source.get("title"),
                authors=source.get("authors"),
                publication_year=source.get("publication_year"),
                abstract=source.get("abstract"),
                full_text=source.get("full_text"),
                source_type=source.get("source_type"),
                embedding=embedding,
            )
        )

    session.commit()


def search_sources(topic: str, limit: int = 5):
    session = SessionLocal()
    try:
        embedding = get_embedding(topic)
        query = (
            session.query(AcademicSource)
            .order_by(AcademicSource.embedding.cosine_distance(embedding))
            .limit(limit)
        )
        results = []
        for item in query:
            results.append(
                {
                    "title": item.title,
                    "authors": item.authors,
                    "publication_year": item.publication_year,
                    "source_type": item.source_type,
                }
            )
        return results
    finally:
        session.close()
