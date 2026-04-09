from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from models import MandatoryClause, User, Status, Category
from models.authority_levels import AuthorityLevel
from schemas.mandatory_clause import (
    MandatoryClauseCreate,
    MandatoryClauseUpdate,
)


class MandatoryClauseService:
    def create_mandatory_clause(
        self, db: Session, mandatory_clause: MandatoryClauseCreate
    ):
        db_obj = MandatoryClause(**mandatory_clause.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_mandatory_clauses(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        clauses = (
            db.query(MandatoryClause)
            .options(
                joinedload(MandatoryClause.category), joinedload(MandatoryClause.status)
            )
            .offset(page)
            .limit(limit)
            .all()
        )
        return {
            "rows": clauses,
            "total": db.query(MandatoryClause).count(),
        }

    def get_mandatory_clause(self, db: Session, mandatory_clause_id: str):
        mandatory_clause = (
            db.query(MandatoryClause)
            .options(
                joinedload(MandatoryClause.category),
                joinedload(MandatoryClause.status),
                joinedload(MandatoryClause.approval_user),
            )
            .filter(MandatoryClause.id == mandatory_clause_id)
            .first()
        )
        if not mandatory_clause:
            raise HTTPException(status_code=404, detail="Mandatory clause not found")
        return mandatory_clause

    def update_mandatory_clause(
        self,
        db: Session,
        mandatory_clause_id: str,
        mandatory_clause_in: MandatoryClauseUpdate,
    ):
        db_obj = self.get_mandatory_clause(db, mandatory_clause_id)
        update_data = mandatory_clause_in.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_obj, key, value)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete_mandatory_clause(self, db: Session, mandatory_clause_id: str):
        db_obj = self.get_mandatory_clause(db, mandatory_clause_id)
        db.delete(db_obj)
        db.commit()
        return {"message": "Mandatory clause deleted successfully"}

    def get_approvals(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        approvals = (
            db.query(User)
            .join(User.authority_level)
            .options(joinedload(User.roles), joinedload(User.authority_level))
            .filter(User.is_active == True)
            .offset(page)
            .limit(limit)
            .all()
        )
        return {
            "rows": approvals,
            "total": db.query(User).filter(User.is_active == True).count(),
        }

    def mendatory_clause_dashboard(self, db: Session):
        return {
            "total_clauses": db.query(MandatoryClause).count(),
            "critical_mandatory_clauses": db.query(MandatoryClause)
            .join(MandatoryClause.status)
            .options(joinedload(MandatoryClause.status))
            .filter(Status.status == "Critical")
            .count(),
            "total_categories": db.query(Category).count(),
        }
