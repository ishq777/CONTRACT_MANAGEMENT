from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db
from schemas.category import (
    CategoryCreate,
    CategoryResponse,
    CategoryPaginationResponse,
    CategoryUpdate,
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.category.category import CategoryService

router = APIRouter()


@router.post("/", response_model=CategoryResponse)
@inject
def create_category_route(
    category: CategoryCreate,
    db: Session = Depends(get_db),
    service: CategoryService = Depends(Provide[Application.services.category_service]),
):
    return service.create_category(db, category)


@router.get("/", response_model=CategoryPaginationResponse)
@inject
def read_categories_route(
    page: int = 1,
    limit: int = 100,
    category_type: str = None,
    db: Session = Depends(get_db),
    service: CategoryService = Depends(Provide[Application.services.category_service]),
):
    return service.get_categories(
        db, page=page, limit=limit, category_type=category_type
    )
