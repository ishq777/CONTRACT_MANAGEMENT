from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db
from schemas.template import (
    TemplateCreate,
    TemplateResponse,
    TemplatePaginationResponse,
    TemplateUpdate,
    MessageResponse,
    TemplateFullCreate,
    TemplateFullResponse
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.template.template import TemplateService
from common.dependencies import RoleChecker
from common.enum.roles import UserRole


router = APIRouter()


@router.post(
    "/",
    response_model=TemplateResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_template_route(
    data: TemplateFullCreate,
    db: Session = Depends(get_db),
    service: TemplateService = Depends(Provide[Application.services.template_service]),
):
    return service.create_template_full(db, data)


@router.get("/", response_model=TemplatePaginationResponse)
@inject
def read_templates_route(
    page: int = 1,
    limit: int = 100,
    db: Session = Depends(get_db),
    service: TemplateService = Depends(Provide[Application.services.template_service]),
):
    return service.get_templates(db, page=page, limit=limit)


@router.get("/{template_id}", response_model=TemplateFullResponse)
@inject
def read_template_route(
    template_id: str,
    db: Session = Depends(get_db),
    service: TemplateService = Depends(Provide[Application.services.template_service]),
):
    return service.get_template_full(db, template_id)


@router.put("/{template_id}", response_model=TemplateResponse)
@inject
def update_template_route(
    template_id: str,
    data: TemplateFullCreate,
    db: Session = Depends(get_db),
    service: TemplateService = Depends(Provide[Application.services.template_service]),
):
    return service.update_template_full(db, template_id, data)


@router.delete(
    "/{template_id}",
    response_model=MessageResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def delete_template_route(
    template_id: str,
    db: Session = Depends(get_db),
    service: TemplateService = Depends(Provide[Application.services.template_service]),
):
    return service.delete_template(db, template_id)