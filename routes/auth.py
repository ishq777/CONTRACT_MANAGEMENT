from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from common.dependencies import get_db
from schemas.auth import LoginSchema, Token, LoginResponse
from schemas.user.user import UserResponse, UserAdminCreate


from dependency_injector.wiring import inject, Provide

from injection.container import Application
from services.auth.auth import AuthService

router = APIRouter()


@router.post("/login", response_model=LoginResponse)
@inject
def login(
    login_data: LoginSchema,
    db: Session = Depends(get_db),
    auth_service: AuthService = Depends(Provide[Application.services.auth_service]),
):
    return auth_service.user_login(db, login_data)


@router.post("/register", response_model=UserResponse)
@inject
def register(
    user_in: UserAdminCreate,
    db: Session = Depends(get_db),
    auth_service: AuthService = Depends(Provide[Application.services.auth_service]),
):
    db_user = auth_service.get_user_by_email(db, user_in.email)
    if db_user:
        raise HTTPException(
            status_code=400, detail="User with this email already exists"
        )
    return auth_service.create_admin_user(db, user_in)
