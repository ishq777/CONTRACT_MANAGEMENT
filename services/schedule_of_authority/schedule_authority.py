from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from models import User, Role
from schemas.schedule_of_authority import (
    ScheduleOfAuthorityCreate,
    ScheduleOfAuthorityUpdate,
    PermissionCreate,
)
from models.authority_levels import AuthorityLevel
from models.permissions import Permission


class ScheduleAuthorityService:
    def create_authority_level(
        self, db: Session, create_authority: ScheduleOfAuthorityCreate
    ):
        permission_ids = create_authority.permissions
        authority_data = create_authority.dict(exclude={"permissions"})
        db_obj = AuthorityLevel(**authority_data)

        permissions = (
            db.query(Permission).filter(Permission.id.in_(permission_ids)).all()
        )

        if len(permissions) != len(permission_ids):
            raise HTTPException(
                status_code=400, detail="One or more permission IDs are invalid"
            )

        db_obj.permissions = permissions
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_authority_levels(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        user_count_subquery = (
            db.query(func.count(User.id))
            .filter(User.authority_level_id == AuthorityLevel.id)
            .correlate(AuthorityLevel)
            .label("users_count")
        )

        results = (
            db.query(AuthorityLevel, user_count_subquery)
            .options(joinedload(AuthorityLevel.permissions))
            .offset(page)
            .limit(limit)
            .all()
        )

        rows = []
        for auth, users_count in results:
            auth.users_count = users_count
            rows.append(auth)

        return {
            "rows": rows,
            "total": db.query(AuthorityLevel).count(),
        }

    def get_authority_level(self, db: Session, authority_level_id: str):
        authority_level = (
            db.query(AuthorityLevel)
            .options(joinedload(AuthorityLevel.permissions))
            .filter(AuthorityLevel.id == authority_level_id)
            .first()
        )
        if not authority_level:
            raise HTTPException(status_code=404, detail="Authority level not found")
        return authority_level

    def update_authority_level(
        self,
        db: Session,
        authority_level_id: str,
        update_data: ScheduleOfAuthorityUpdate,
    ):
        authority = (
            db.query(AuthorityLevel)
            .filter(AuthorityLevel.id == authority_level_id)
            .first()
        )
        if not authority:
            raise HTTPException(status_code=404, detail="Authority level not found")

        data = update_data.dict(exclude_unset=True)

        if "permissions" in data:
            permission_ids = list(set(data.pop("permissions")))
            permissions = (
                db.query(Permission).filter(Permission.id.in_(permission_ids)).all()
            )
            if len(permissions) != len(permission_ids):
                raise HTTPException(
                    status_code=400,
                    detail="One or more permission IDs are invalid",
                )
            authority.permissions = permissions

        for key, value in data.items():
            setattr(authority, key, value)

        db.commit()
        db.refresh(authority)
        return authority

    def delete_authority_level(self, db: Session, authority_level_id: str):
        db_obj = self.get_authority_level(db, authority_level_id)
        db.delete(db_obj)
        db.commit()
        return {"message": "Authority level deleted successfully"}

    def users_authority_level(self, db: Session, page: int = 1, limit: int = 10):
        page = (page - 1) * limit
        users = (
            db.query(User)
            .join(User.roles)
            .options(joinedload(User.roles), joinedload(User.authority_level))
            .filter(Role.role == "user")
            .distinct()
            .offset(page)
            .limit(limit)
            .all()
        )
        if not users:
            raise HTTPException(status_code=404, detail="Users not found")
        return {
            "rows": users,
            "total": db.query(User)
            .join(User.roles)
            .filter(Role.role == "user")
            .count(),
        }

    def create_permission(self, db: Session, permission_in: PermissionCreate):
        db_obj = Permission(**permission_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_permissions(self, db: Session):
        all_permissions = db.query(Permission).all()
        return {"rows": all_permissions, "total": db.query(Permission).count()}
