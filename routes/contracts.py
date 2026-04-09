from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from common.dependencies import get_db, RoleChecker
from common.enum.roles import UserRole
from schemas.contract.contract import (
    ContractCreate,
    ContractResponse,
    AddMandatoryClauses,
    BulkCreatePaymentTerms,
    AddContractSignatories,
    PaymentTermsResponse,
    SignatoriesResponse,
    ContractMandatoryClauseResponse,
    ContractPaginationResponse,
    GenerateContractRequest
)
from schemas.renewals.renewals import (
    BulkCreateRenewals,
    RenewalResponse,
)

from schemas.contract.contract_mandatory_clauses import (
    BulkCreateContractMandatoryClauses,
    ContractMandatoryClauseResponse,
)
from schemas.deliverable.deliverable import BulkCreateDeliverables, DeliverablesResponse
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.contract.contract import ContractService
from typing import List


router = APIRouter()


@router.post(
    "/{status}",
    response_model=ContractResponse,
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def create_contract_route(
    contract_in: ContractCreate,
    status: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.create_contract(db, contract_in, status)


@router.get(
    "/",
    response_model=ContractPaginationResponse,
)
@inject
def get_all_contracts_route(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_all_contracts(db, page, limit)


@router.post(
    "/add-deliverables/{contract_id}",
    response_model=List[DeliverablesResponse],
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def add_deliverables_route(
    contract_id: str,
    deliverables_in: BulkCreateDeliverables,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.add_deliverables(db, contract_id, deliverables_in.deliverables)


@router.post(
    "/add-contract-mandatory-clauses/{contract_id}",
    response_model=List[ContractMandatoryClauseResponse],
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def add_contract_mandatory_clauses_route(
    contract_id: str,
    clauses: BulkCreateContractMandatoryClauses,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.add_contract_mandatory_clauses(
        db, contract_id, clauses.clauses
    )


@router.post(
    "/add-payment-terms/{contract_id}",
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def add_payment_terms_route(
    contract_id: str,
    payment_terms: BulkCreatePaymentTerms,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.add_payment_terms(db, contract_id, payment_terms.payment_terms)


@router.post(
    "/add-contract-signatories/{contract_id}/{status}",
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def add_contract_signatories_route(
    contract_id: str,
    status: str,
    signatories: AddContractSignatories,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.add_contract_signatories(
        db, contract_id, status, signatories.signatories
    )


@router.get(
    "/get-contract/{contract_id}",
    response_model=ContractResponse,
)
@inject
def get_contract_route(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract(db, contract_id)


@router.get(
    "/get-contract-deliverables/{contract_id}",
    response_model=List[DeliverablesResponse],
)
@inject
def get_contract_deliverables_route(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract_deliverables(db, contract_id)


@router.get(
    "/get-contract-payment-terms/{contract_id}",
    response_model=List[PaymentTermsResponse],
)
@inject
def get_contract_payment_term_route(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract_payment_terms(db, contract_id)


@router.get(
    "/get-contract-signatories/{contract_id}", response_model=List[SignatoriesResponse]
)
@inject
def get_contract_signatories(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract_signatories(db, contract_id)


@router.get(
    "/get-contract-mandatory-clauses/{contract_id}",
    response_model=List[ContractMandatoryClauseResponse],
)
@inject
def get_contract_mandatory_clauses(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract_mandatory_clauses(db, contract_id)


@router.get(
    "/get-contract-status/{status_name}",
)
@inject
def get_status_id_route(
    status_name: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_status_id(db, status_name)

@router.post(
    "/add-renewals/{contract_id}",
    response_model=List[RenewalResponse],
    dependencies=[Depends(RoleChecker([UserRole.ADMIN]))],
)
@inject
def add_renewals_route(
    contract_id: str,
    renewals_in: BulkCreateRenewals,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.add_renewals(db, contract_id, renewals_in.renewals)


@router.get(
    "/get-contract-renewals/{contract_id}",
    response_model=List[RenewalResponse],
)
@inject
def get_contract_renewals_route(
    contract_id: str,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.get_contract_renewals(db, contract_id)

@router.post("/ai/generate_ai_contract", dependencies=[Depends(RoleChecker([UserRole.ADMIN]))])
@inject
def generate_contract_ai(
    data: GenerateContractRequest,
    db: Session = Depends(get_db),
    service: ContractService = Depends(Provide[Application.services.contract_service]),
):
    return service.generate_contract_with_ai(db, data.contract_description)

