from sqlalchemy.orm import Session
from models import Category
from schemas.category import CategoryCreate, CategoryUpdate
from fastapi import HTTPException


class CategoryService:
    def create_category(self, db: Session, category: CategoryCreate):
        db_obj = Category(**category.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_categories(
        self, db: Session, page: int = 1, limit: int = 100, category_type: str = None
    ):
        page = (page - 1) * limit
        query = db.query(Category)
        if category_type:
            query = query.filter(Category.type == category_type)

        categories = query.offset(page).limit(limit).all()
        return {
            "rows": categories,
            "total": query.count(),
        }

    def get_category(self, db: Session, category_id: str):
        category = db.query(Category).filter(Category.id == category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        return category
