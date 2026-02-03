from fastapi import FastAPI
from app.routes import upload, analysis, sources
from app.auth import router as auth_router
from app.database import engine
from app import models

app = FastAPI(title="Academic Assignment Helper")

app.include_router(auth_router)
app.include_router(upload.router)
app.include_router(analysis.router)
app.include_router(sources.router)


@app.on_event("startup")
def on_startup():
    models.Base.metadata.create_all(bind=engine)

@app.get("/")
def health():
    return {"status": "running"}
