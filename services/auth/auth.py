from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from services.user.user import UserService
from services.utility.token import TokenService
from schemas.auth import LoginSchema
from schemas.user.user import UserAdminCreate

from models import User


class AuthService:
    def __init__(self, user_service: UserService, token_service: TokenService):
        self.user_service = user_service
        self.token_service = token_service

    def authenticate_user(self, db: Session, login_data: LoginSchema):
        user = self.user_service.get_user_by_email(db, login_data.email)
        if not user:
            return False
        if not self.token_service.verify_password(login_data.password, user.password):
            return False
        return user

    def user_login(self, db: Session, login_data: LoginSchema):
        user = self.authenticate_user(db, login_data)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        role_ids = [role.id for role in user.roles]
        role_names = [role.role for role in user.roles]
        access_token = self.token_service.create_access_token(
            data={
                "sub": user.email,
                "user_id": user.id,
                "role_id": role_ids,
                "role": role_names if user.roles else "user",
            }
        )
        return {"access_token": access_token, "token_type": "bearer", "user": user}

    def get_user_by_email(self, db: Session, email: str):
        return (
            db.query(User)
            .options(joinedload(User.roles))
            .filter(User.email == email)
            .first()
        )

    def create_admin_user(self, db: Session, user_in: UserAdminCreate):
        user = self.get_user_by_email(db, user_in.email)
        if user:
            raise HTTPException(status_code=400, detail="User already exists")

        hashed_password = self.token_service.hash_password(user_in.password)
        db_user = User(
            username=user_in.username,
            email=user_in.email,
            password=hashed_password,
            role_id=user_in.role_id,
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
