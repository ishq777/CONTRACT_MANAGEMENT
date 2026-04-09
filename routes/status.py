from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from common.dependencies import get_db
from schemas.status import (
    StatusCreate,
    StatusResponse,
    StatusPaginationResponse,
    StatusUpdate,
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.status.status import StatusService
from common.dependencies import RoleChecker
from common.enum.roles import UserRole

router = APIRouter()


@router.post(
    "/",
    response_model=StatusResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_status_route(
    status: StatusCreate,
    db: Session = Depends(get_db),
    service: StatusService = Depends(Provide[Application.services.status_service]),
):
    return service.create_status(db, status)


@router.get("/", response_model=StatusPaginationResponse)
@inject
def read_statuses_route(
    page: int = 1,
    limit: int = 100,
    status_type: str = None,
    db: Session = Depends(get_db),
    service: StatusService = Depends(Provide[Application.services.status_service]),
):
    return service.get_statuses(db, page=page, limit=limit, status_type=status_type)
