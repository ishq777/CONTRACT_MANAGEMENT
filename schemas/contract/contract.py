from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from schemas.category.category import CategoryResponse
from schemas.status.status import StatusResponse
from schemas.mandatory_clause.mandatory_clause import MandatoryClauseBase


class ContractBase(BaseModel):
    contract_title: str
    client_name: str
    total_value: str
    contract_start_date: datetime
    contract_end_date: datetime
    description: Optional[str] = None


class ContractCreate(ContractBase):
    category_id: str
    # status_id: str


class ContractUpdate(ContractBase):
    contract_title: Optional[str] = None
    client_name: Optional[str] = None
    total_value: Optional[str] = None
    contract_start_date: Optional[datetime] = None
    contract_end_date: Optional[datetime] = None
    description: Optional[str] = None


class ContractResponse(ContractBase):
    id: str
    contract_category: CategoryResponse
    contract_status: StatusResponse
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ContractName(BaseModel):
    id: str
    contract_title: str

    class Config:
        from_attributes = True


class ContractPaginationResponse(BaseModel):
    rows: List[ContractResponse]
    total: int


# class DeliverablesBase(BaseModel):
#     milestone: str
#     deliverable: str
#     due_date: datetime
#     owner_of_action: str
#     email_id: str
#     description: str
#     # contract_id: str


# class CreateDeliverables(DeliverablesBase):
#     deliverable_status: str  # by default Pending
#     deliverable_priority: str  # by default Medium


# class BulkCreateDeliverables(BaseModel):
#     deliverables: List[CreateDeliverables]


# class DeliverablesResponse(DeliverablesBase):
#     id: str
#     # contract: ContractResponse
#     created_at: datetime
#     updated_at: datetime

#     class Config:
#         from_attributes = True


class AddMandatoryClauses(BaseModel):
    clauses_id: List[str]


class PaymentTermsBase(BaseModel):
    milestone: str
    payment_percentage: float
    payment_amount: str
    payment_condition: str
    # contract_id: str


class PaymentTermsResponse(PaymentTermsBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CreatePaymentTerms(PaymentTermsBase):
    pass


class BulkCreatePaymentTerms(BaseModel):
    payment_terms: List[CreatePaymentTerms]


class SignatoryBase(BaseModel):
    name: str
    email: EmailStr
    role: str
    organization: str


class CreateSignatory(SignatoryBase):
    pass


class SignatoriesResponse(SignatoryBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class AddContractSignatories(BaseModel):
    signatories: List[CreateSignatory]


class MandatoryClauseResponse(MandatoryClauseBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ClauseName(BaseModel):
    clause_name: str

    class Config:
        from_attributes = True


class ContractMandatoryClauseResponse(BaseModel):
    clause_id: str
    contract_id: str
    clause: ClauseName

    class Config:
        from_attributes = True

class GenerateContractRequest(BaseModel):
    contract_description: str
