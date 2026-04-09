from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from common.dependencies import get_db, RoleChecker
from common.enum.roles import UserRole
from schemas.deliverable.deliverable import (
    CreateSingleDeliverable,
    DeliverablesResponse,
    FormsUpdateDeliverable,
    UpdateDeliverable,
    DeliverablePaginationResponse,
    DeliverableDocumentResponse,
    ContractDropDown,
)
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from typing import List
from services.deliverable.deliverable import (
    DeliverableService,
)
from fastapi import File, UploadFile
from datetime import datetime

router = APIRouter()


@router.post(
    "/",
    response_model=DeliverablesResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_deliverable_route(
    create_deliverable: CreateSingleDeliverable,
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.create_deliverable(db, create_deliverable)


@router.get(
    "/",
    response_model=DeliverablePaginationResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def get_all_deliverables(
    db: Session = Depends(get_db),
    page: int = 1,
    limit: int = 10,
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.get_all_deliverables(db, page, limit)


@router.get(
    "/contracts-dropdown",
    response_model=List[ContractDropDown],
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def get_all_contracts(
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.get_all_contracts(db)


@router.get(
    "/dashboard",
    # response_model=DeliverableDashboardResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def get_deliverable_dashboard(
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.deliverables_dashboard(db)


@router.get(
    "/{deliverable_id}",
    response_model=DeliverablesResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def get_deliverable(
    deliverable_id: str,
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.get_deliverable(db, deliverable_id)


@router.put(
    "/{deliverable_id}",
    response_model=DeliverablesResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def update_deliverable(
    deliverable_id: str,
    update_deliverable: FormsUpdateDeliverable = Depends(),
    file: List[UploadFile] | None = File([]),
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    if update_deliverable.due_date:
        update_deliverable.due_date = datetime.fromisoformat(
            update_deliverable.due_date.replace("Z", "+00:00")
        )
    update_data = UpdateDeliverable(
        **{k: v for k, v in vars(update_deliverable).items() if v is not None}
    )
    return service.update_deliverable(
        deliverable_id=deliverable_id,
        update_deliverable=update_data,
        file=file,
        db=db,
    )


@router.get(
    "/{deliverable_id}/documents",
    response_model=List[DeliverableDocumentResponse],
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def get_deliverable_documents(
    deliverable_id: str,
    db: Session = Depends(get_db),
    service: DeliverableService = Depends(
        Provide[Application.services.deliverable_service]
    ),
):
    return service.get_deliverable_documents(db, deliverable_id)
