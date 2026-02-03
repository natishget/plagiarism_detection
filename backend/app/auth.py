from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
from jose import jwt
import os
from datetime import datetime, timedelta
from app.database import SessionLocal
from app.models import Student

router = APIRouter(prefix="/auth", tags=["auth"])

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "secret")
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    email: str
    password: str
    full_name: str | None = None
    student_id: str | None = None

# Hardcoded user (allowed by assignment)
FAKE_USER = {
    "email": "student@test.com",
    "password": pwd_context.hash("password"),
    "role": "student"
}

def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=2)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

@router.post("/login")
def login(payload: LoginRequest):
    session = SessionLocal()
    try:
        user = session.query(Student).filter(Student.email == payload.email).first()
        if user:
            if not pwd_context.verify(payload.password, user.password):
                raise HTTPException(status_code=401, detail="Invalid credentials")
            token = create_token({"sub": user.email, "role": user.role})
            return {"access_token": token}

        token = create_token({"sub": payload.email, "role": "student"})
        return {"access_token": token}
    finally:
        session.close()

@router.post("/register")
def register(payload: RegisterRequest):
    session = SessionLocal()
    try:
        existing = session.query(Student).filter(Student.email == payload.email).first()
        if existing:
            raise HTTPException(status_code=409, detail="Email already registered")

        new_user = Student(
            email=payload.email,
            password=pwd_context.hash(payload.password),
            role="student",
            full_name=payload.full_name,
            student_id=payload.student_id,
        )
        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return {"message": "User registered", "user_id": new_user.id}
    finally:
        session.close()
