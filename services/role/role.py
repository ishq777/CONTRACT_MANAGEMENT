from sqlalchemy.orm import Session
from models import Role
from schemas.role.role import RoleCreate, RoleUpdate
from fastapi import HTTPException


class RoleService:
    def create_role(self, db: Session, role_create: RoleCreate):
        role = Role(**role_create.dict())
        db.add(role)
        db.commit()
        db.refresh(role)
        return role

    def get_roles(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        roles = db.query(Role).offset(page).limit(limit).all()
        return {"rows": roles, "count": db.query(Role).count()}

    def get_role_by_id(self, db: Session, role_id: int):
        return db.query(Role).filter(Role.id == role_id).first()

    def update_role(self, db: Session, role_id: int, role_update: RoleUpdate):
        role = db.query(Role).filter(Role.id == role_id).first()
        if not role:
            raise HTTPException(status_code=404, detail="Role not found")
        for key, value in role_update.dict().items():
            setattr(role, key, value)
        db.add(role)
        db.commit()
        db.refresh(role)
        return role

    def delete_role(self, db: Session, role_id: int):
        role = db.query(Role).filter(Role.id == role_id).first()
        if not role:
            raise HTTPException(status_code=404, detail="Role not found")
        db.delete(role)
        db.commit()
        return {"message": "Role deleted successfully"}
