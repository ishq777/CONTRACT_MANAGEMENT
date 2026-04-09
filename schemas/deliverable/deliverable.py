from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from schemas.status.status import StatusResponse
from schemas.priority.priority import PriorityNameResponse
from schemas.contract.contract import ContractName
from fastapi import Form


class DeliverablesBase(BaseModel):
    milestone: str
    deliverable: str
    due_date: datetime
    owner_of_action: str
    email_id: str
    description: str
    # contract_id: str


class CreateDeliverables(DeliverablesBase):
    deliverable_status: str  # by default Pending
    deliverable_priority: str  # by default Medium

class TemplateDeliverableCreate(BaseModel):
    milestone: str
    deliverable: str
    due_date: datetime
    owner_of_action: str
    email_id: str
    description: Optional[str] = None


class UpdateDeliverable(DeliverablesBase):
    milestone: Optional[str] = None
    deliverable: Optional[str] = None
    due_date: Optional[datetime] = None
    owner_of_action: Optional[str] = None
    email_id: Optional[str] = None
    description: Optional[str] = None 
    contract_id: Optional[str] = None
    status_id: Optional[str] = None
    priority_id: Optional[str] = None
    completion_note: Optional[str] = None


class BulkCreateDeliverables(BaseModel):
    deliverables: List[CreateDeliverables]


class CreateSingleDeliverable(DeliverablesBase):
    contract_id: str
    # status_id: str
    deliverable_status: str
    priority_id: str
    completion_note: str


class DeliverableDocumentResponse(BaseModel):
    id: str
    document_path: str

    class Config:
        from_attributes = True


class DeliverablesResponse(DeliverablesBase):
    id: str
    completion_note: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    status: Optional[StatusResponse] = None
    priority: Optional[PriorityNameResponse] = None
    contract: Optional[ContractName] = None

    class Config:
        from_attributes = True

class DeliverablePaginationResponse(BaseModel):
    rows: List[DeliverablesResponse]
    total: int

    class Config:
        from_attributes = True

class ContractDropDown(BaseModel):
    id: str
    contract_title: str
    client_name: str

    class Config:
        from_attributes = True

class FormsUpdateDeliverable:
    def __init__(
        self,
        milestone: Optional[str] = Form(None),
        deliverable: Optional[str] = Form(None),
        due_date: Optional[str] = Form(None),
        owner_of_action: Optional[str] = Form(None),
        email_id: Optional[str] = Form(None),
        description: Optional[str] = Form(None),
        contract_id: Optional[str] = Form(None),
        status_id: Optional[str] = Form(None),
        priority_id: Optional[str] = Form(None),
        completion_note: Optional[str] = Form(None),
    ):
        self.milestone = milestone
        self.deliverable = deliverable
        self.due_date = due_date
        self.owner_of_action = owner_of_action
        self.email_id = email_id
        self.description = description
        self.contract_id = contract_id
        self.status_id = status_id
        self.priority_id = priority_id
        self.completion_note = completion_note

