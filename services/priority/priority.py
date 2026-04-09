from schemas.priority.priority import PriorityCreate
from models.priorities import Priority
from sqlalchemy.orm import Session


class PriorityService:
    def __init__(self):
        pass

    def create_priority(self, db: Session, priority: PriorityCreate):
        priority = Priority(**priority.dict())
        db.add(priority)
        db.commit()
        db.refresh(priority)
        return priority

    def get_priority(
        self, db: Session, page: int = 1, limit: int = 100, type: str = None
    ):
        page = (page - 1) * limit
        query = db.query(Priority)
        if type:
            query = query.filter(Priority.type == type)
        return {
            "rows": query.offset(page).limit(limit).all(),
            "total": query.count(),
        }
