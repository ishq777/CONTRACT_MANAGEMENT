from fastapi import APIRouter
from schemas.priority.priority import PriorityCreate, PriorityResponsePagination
from services.priority.priority import PriorityService
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from fastapi import Depends
from common.dependencies import get_db

router = APIRouter()


@router.post("/")
@inject
def create_priority(
    priority: PriorityCreate,
    db=Depends(get_db),
    service: PriorityService = Depends(Provide[Application.services.priority_service]),
):
    return service.create_priority(db, priority)


@router.get("/", response_model=PriorityResponsePagination)
@inject
def get_priority(
    db=Depends(get_db),
    page: int = 1,
    limit: int = 100,
    type: str = None,
    service: PriorityService = Depends(Provide[Application.services.priority_service]),
):
    return service.get_priority(db, page, limit, type)
