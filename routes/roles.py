from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from common.dependencies import get_db, RoleChecker
from common.enum.roles import UserRole
from schemas.role.role import (
    RoleCreate,
    RoleResponse,
    RoleResponsePagination,
    RoleUpdate,
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.role.role import RoleService


router = APIRouter()


@router.post(
    "/",
    response_model=RoleResponse,
    # dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_role_route(
    role_in: RoleCreate,
    db: Session = Depends(get_db),
    service: RoleService = Depends(Provide[Application.services.role_service]),
):
    return service.create_role(db, role_in)


@router.get("/", response_model=RoleResponsePagination)
@inject
def read_roles_route(
    db: Session = Depends(get_db),
    page: int = 1,
    limit: int = 10,
    service: RoleService = Depends(Provide[Application.services.role_service]),
):
    return service.get_roles(db, page=page, limit=limit)


@router.get("/{role_id}", response_model=RoleResponse)
@inject
def read_role_route(
    role_id: int,
    db: Session = Depends(get_db),
    service: RoleService = Depends(Provide[Application.services.role_service]),
):
    return service.get_role_by_id(db, role_id)


@router.put("/{role_id}", response_model=RoleResponse)
@inject
def update_role_route(
    role_id: int,
    role_in: RoleUpdate,
    db: Session = Depends(get_db),
    service: RoleService = Depends(Provide[Application.services.role_service]),
):
    return service.update_role(db, role_id, role_in)


@router.delete("/{role_id}", response_model=RoleResponse)
@inject
def delete_role_route(
    role_id: int,
    db: Session = Depends(get_db),
    service: RoleService = Depends(Provide[Application.services.role_service]),
):
    return service.delete_role(db, role_id)
