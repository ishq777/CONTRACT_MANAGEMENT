from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db, RoleChecker
from common.enum.roles import UserRole
from schemas.schedule_of_authority import (
    ScheduleOfAuthorityCreate,
    ScheduleOfAuthorityResponse,
    ScheduleOfAuthorityPaginationResponse,
    ScheduleOfAuthorityUpdate,
    PermissionResponse,
    PermissionCreate,
    PermissionPaginationResponse,
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.schedule_of_authority.schedule_authority import ScheduleAuthorityService

from schemas.user import UserPaginationResponse


router = APIRouter()


@router.get("/", response_model=ScheduleOfAuthorityPaginationResponse)
@inject
def read_authority_levels_route(
    page: int = 1,
    limit: int = 100,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.get_authority_levels(db=db, page=page, limit=limit)


@router.get("/users-authority-level", response_model=UserPaginationResponse)
@inject
def read_users_authority_level_route(
    page: int = 1,
    limit: int = 100,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.users_authority_level(db=db, page=page, limit=limit)


@router.post(
    "/create-permissions",
    response_model=PermissionResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_permission_route(
    permission: PermissionCreate,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.create_permission(db, permission)


@router.get("/get-permissions", response_model=PermissionPaginationResponse)
@inject
def read_permissions_route(
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.get_permissions(db=db)


@router.post(
    "/",
    response_model=ScheduleOfAuthorityResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_authority_level_route(
    authority_level: ScheduleOfAuthorityCreate,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.create_authority_level(db, authority_level)


@router.get("/{authority_level_id}", response_model=ScheduleOfAuthorityResponse)
@inject
def read_authority_level_route(
    authority_level_id: str,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.get_authority_level(db=db, authority_level_id=authority_level_id)


@router.put(
    "/{authority_level_id}",
    response_model=ScheduleOfAuthorityResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def update_authority_level_route(
    authority_level_id: str,
    authority_level_in: ScheduleOfAuthorityUpdate,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.update_authority_level(
        db=db,
        authority_level_id=authority_level_id,
        update_data=authority_level_in,
    )


@router.delete(
    "/{authority_level_id}", dependencies=[Depends(RoleChecker([UserRole.ADMIN]))]
)
@inject
def delete_authority_level_route(
    authority_level_id: str,
    db: Session = Depends(get_db),
    service: ScheduleAuthorityService = Depends(
        Provide[Application.services.schedule_authority_service]
    ),
):
    return service.delete_authority_level(db=db, authority_level_id=authority_level_id)
