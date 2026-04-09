from sqlalchemy.orm import Session
from models import Status
from schemas.status import StatusCreate


class StatusService:
    def create_status(self, db: Session, status: StatusCreate):
        db_obj = Status(**status.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_statuses(
        self, db: Session, page: int = 1, limit: int = 100, status_type: str = None
    ):
        page = (page - 1) * limit
        query = db.query(Status)
        if status_type:
            query = query.filter(Status.type == status_type)
        statuses = query.offset(page).limit(limit).all()
        return {
            "rows": statuses,
            "total": query.count(),
        }
