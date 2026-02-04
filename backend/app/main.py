from fastapi import FastAPI
from app.routes import upload, analysis, sources, assignment
from app.auth import router as auth_router
from app.database import engine, SessionLocal
from app import models
from app.services.rag_service import seed_academic_sources
from sqlalchemy import text

app = FastAPI(title="Academic Assignment Helper")

app.include_router(auth_router)
app.include_router(upload.router)
app.include_router(analysis.router)
app.include_router(assignment.router)
app.include_router(sources.router)


@app.on_event("startup")
def on_startup():
    with engine.connect() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        connection.commit()
    models.Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        seed_academic_sources(session)
    finally:
        session.close()

@app.get("/")
def health():
    return {"status": "running"}
