from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db, RoleChecker
from common.enum.roles import UserRole
from schemas.mandatory_clause import (
    MandatoryClauseCreate,
    MandatoryClauseResponse,
    MandatoryClauseUpdate,
    MandatoryClausePaginationResponse,
)
from schemas.user.user import UserPaginationResponse

from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.mandatory_clause.mandatory_clause import MandatoryClauseService

router = APIRouter()


@router.post(
    "/",
    response_model=MandatoryClauseResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN, UserRole.MANAGER]))],
)
@inject
def create_mandatory_clause_route(
    mandatory_clause: MandatoryClauseCreate,
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.create_mandatory_clause(db=db, mandatory_clause=mandatory_clause)


@router.get("/", response_model=MandatoryClausePaginationResponse)
@inject
def read_mandatory_clauses_route(
    page: int = 1,
    limit: int = 100,
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.get_mandatory_clauses(db=db, page=page, limit=limit)


@router.get("/approvals", response_model=UserPaginationResponse)
@inject
def read_approvals_route(
    db: Session = Depends(get_db),
    page: int = 1,
    limit: int = 100,
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.get_approvals(db=db, page=page, limit=limit)


@router.get("/dashboard")
@inject
def read_mandatory_clause_dashboard_route(
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.mendatory_clause_dashboard(db=db)


@router.get("/{mandatory_clause_id}", response_model=MandatoryClauseResponse)
@inject
def read_mandatory_clause_route(
    mandatory_clause_id: str,
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.get_mandatory_clause(db=db, mandatory_clause_id=mandatory_clause_id)


@router.put(
    "/{mandatory_clause_id}",
    response_model=MandatoryClauseResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def update_mandatory_clause_route(
    mandatory_clause_id: str,
    mandatory_clause_in: MandatoryClauseUpdate,
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.update_mandatory_clause(
        db=db,
        mandatory_clause_id=mandatory_clause_id,
        mandatory_clause_in=mandatory_clause_in,
    )


@router.delete(
    "/{mandatory_clause_id}", dependencies=[Depends(RoleChecker([UserRole.ADMIN]))]
)
@inject
def delete_mandatory_clause_route(
    mandatory_clause_id: str,
    db: Session = Depends(get_db),
    service: MandatoryClauseService = Depends(
        Provide[Application.services.mandatory_clause_service]
    ),
):
    return service.delete_mandatory_clause(
        db=db, mandatory_clause_id=mandatory_clause_id
    )
