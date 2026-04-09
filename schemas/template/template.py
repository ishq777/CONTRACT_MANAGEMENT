from pydantic import BaseModel
from typing import Optional, List
from schemas.category.category import CategoryBase
from schemas.deliverable.deliverable import TemplateDeliverableCreate,DeliverablesResponse
from schemas.mandatory_clause.mandatory_clause import TemplateMandatoryClauseCreate, MandatoryClauseResponse
from schemas.renewals.renewals import CreateRenewal,RenewalResponse
from schemas.payment_terms.payments_terms import CreatePaymentTerm,PaymentTermResponse
class TemplateBase(BaseModel):
    template_name: str
    template_description: str
    template_content: dict
    category_id: str

class TemplateCreate(TemplateBase):
    pass

class TemplateFullCreate(BaseModel):
    template_name: str
    template_description: str
    category_id: str

    deliverables: List[TemplateDeliverableCreate] = []
    mandatory_clauses: List[TemplateMandatoryClauseCreate] = []
    payment_terms: List[CreatePaymentTerm] = []
    renewals: List[CreateRenewal] = []

class TemplateUpdate(BaseModel):
    template_name: Optional[str] = None
    template_description: Optional[str] = None
    template_content: Optional[dict] = None
    category_id: Optional[str] = None

class TemplateResponse(TemplateBase):
    id: str
    template_content: Optional[dict] = {}
    template_category: CategoryBase
    class Config:
        from_attributes = True

class TemplateResponseWithCategory(TemplateBase):
    id: str
    template_name: str
    template_description: str
    template_content: Optional[dict] = {}
    category_id: str
    template_category: CategoryBase
    class Config:
        from_attributes = True

class TemplatePaginationResponse(BaseModel):
    rows: List[TemplateResponseWithCategory]
    total: int

class MessageResponse(BaseModel):
    message: str

class TemplateFullResponse(BaseModel):
    template: TemplateResponse
    deliverables: List[DeliverablesResponse]
    mandatory_clauses: List[MandatoryClauseResponse]
    payment_terms: List[PaymentTermResponse]
    renewals: List[RenewalResponse]

    class Config:
        from_attributes = True