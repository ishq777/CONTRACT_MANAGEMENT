from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db
from schemas.user.user import UserResponse, UserUpdate, UserCreate
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.user.user import UserService


router = APIRouter()


@router.post("/", response_model=UserResponse)
@inject
def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide[Application.services.user_service]),
):
    db_user = user_service.get_user_by_email(db, user_in.email)
    if db_user:
        raise HTTPException(
            status_code=400, detail="User with this email already exists"
        )
    return user_service.create_user(db, user_in)


@router.get("/", response_model=List[UserResponse])
@inject
def read_users(
    page: int = 1,
    limit: int = 100,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide[Application.services.user_service]),
):
    return user_service.get_users(db, page=page, limit=limit)


@router.get("/{user_id}", response_model=UserResponse)
@inject
def read_user(
    user_id: str,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide[Application.services.user_service]),
):
    return user_service.get_user(db, user_id)


@router.put("/{user_id}", response_model=UserResponse)
@inject
def update_user(
    user_id: str,
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide[Application.services.user_service]),
):
    return user_service.update_user(db, user_id, user_in)


@router.delete("/{user_id}")
@inject
def delete_user(
    user_id: str,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide[Application.services.user_service]),
):
    return user_service.delete_user(db, user_id)
