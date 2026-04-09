from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from models import User, Role
from schemas.user.user import UserCreate, UserUpdate
from services.utility.token import TokenService
import os


class UserService:
    def __init__(self, token_service: TokenService):
        self.token_service = token_service

    def get_user_by_email(self, db: Session, email: str):
        return (
            db.query(User)
            .options(joinedload(User.roles), joinedload(User.authority_level))
            .filter(User.email == email)
            .first()
        )

    # def get_id_of_user_role(self, db: Session):
    #     role_obj = db.query(Role).filter(Role.role == "user").first()
    #     return role_obj.id if role_obj else None

    def create_user(self, db: Session, user_in: UserCreate):
        user = self.get_user_by_email(db, user_in.email)
        if user:
            raise HTTPException(status_code=400, detail="User already exists")

        roles = db.query(Role).filter(Role.id.in_(user_in.role_ids)).all()

        if len(roles) != len(user_in.role_ids):
            raise HTTPException(status_code=400, detail="Invalid role IDs")

        user_data = user_in.dict(exclude={"role_ids"})
        hashed_password = self.token_service.hash_password(
            os.getenv("USER_PASSWORD", "password123")
        )

        db_user = User(**user_data, password=hashed_password)
        db_user.roles = roles
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    def get_users(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        return (
            db.query(User)
            .options(joinedload(User.roles))
            .offset(page)
            .limit(limit)
            .all()
        )

    def get_user(self, db: Session, user_id: str):
        user = (
            db.query(User)
            .options(joinedload(User.roles), joinedload(User.authority_level))
            .filter(User.id == user_id)
            .first()
        )
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def update_user(self, db: Session, user_id: str, user_in: UserUpdate):
        db_user = self.get_user(db, user_id)

        update_data = user_in.dict(exclude_unset=True)

        try:
            if "password" in update_data:
                update_data["password"] = self.token_service.hash_password(
                    update_data.pop("password")
                )
            if "role_ids" in update_data:
                role_ids = list(set(update_data.pop("role_ids")))

            roles = db.query(Role).filter(Role.id.in_(role_ids)).all()

            if len(roles) != len(role_ids):
                raise HTTPException(status_code=400, detail="Invalid role IDs")

            db_user.roles = roles

            for key, value in update_data.items():
                setattr(db_user, key, value)

            db.commit()
            db.refresh(db_user)

            return db_user

        except Exception:
            db.rollback()
            raise

    def delete_user(self, db: Session, user_id: str):
        db_user = self.get_user(db, user_id)
        db.delete(db_user)
        db.commit()
        return {"message": "User deleted successfully"}
