# APIRouter is FastAPI's equivalent of Express Router
from fastapi import APIRouter, Depends, HTTPException

# Session type for the database dependency
from sqlalchemy.orm import Session

# Optional for type hints
from typing import Optional

# Pydantic BaseModel is used to define request/response shapes
# (equivalent of TypeScript interfaces for req.body)
from pydantic import BaseModel

# Import database session dependency
from src.database import get_db

# Import the real repository and service
from src.repositories.user_repository import UserRepository
from src.services.user_service import UserService

# Import our custom exceptions
from src.exceptions import AppError

# Create the router — equivalent of const router = Router() in Express
router = APIRouter()


# --- Pydantic Schemas (request body shapes) ---

# Schema for creating a user — name and email are required, role is optional
class CreateUserRequest(BaseModel):
    name: str
    email: str
    role: str = "viewer"

# Schema for updating a user — all fields are optional
class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


# --- Helper to build the service with a real DB session ---

# This function is called by FastAPI's DI system for every request
# It creates a real UserRepository with the DB session, then injects it into UserService
# (equivalent of new UserService(new UserRepository()) in TypeScript routes)
def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(UserRepository(db))


# --- Routes ---

# GET /users — return all users
@router.get("/")
def get_all_users(service: UserService = Depends(get_user_service)):
    try:
        users = service.get_all_users()
        return {"data": users, "count": len(users)}
    except AppError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

# GET /users/{id} — return a single user by ID
@router.get("/{id}")
def get_user_by_id(id: int, service: UserService = Depends(get_user_service)):
    try:
        user = service.get_user_by_id(id)
        return {"data": user}
    except AppError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

# POST /users — create a new user
@router.post("/", status_code=201)
def create_user(body: CreateUserRequest, service: UserService = Depends(get_user_service)):
    try:
        user = service.create_user(body.name, body.email, body.role)
        return {"data": user}
    except AppError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

# PUT /users/{id} — update an existing user
@router.put("/{id}")
def update_user(id: int, body: UpdateUserRequest, service: UserService = Depends(get_user_service)):
    try:
        user = service.update_user(id, body.name, body.email, body.role)
        return {"data": user}
    except AppError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

# DELETE /users/{id} — delete a user
@router.delete("/{id}")
def delete_user(id: int, service: UserService = Depends(get_user_service)):
    try:
        service.delete_user(id)
        return {"message": f"User {id} deleted"}
    except AppError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)