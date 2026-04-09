from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime


class RenewalBase(BaseModel):
    renewal_type: str
    renewal_date: date
    renewal_term: Optional[str] = None
    days_before_renewal: Optional[int] = None
    frequency: Optional[str] = None
    notification_email: Optional[EmailStr] = None


class CreateRenewal(RenewalBase):
    pass


class BulkCreateRenewals(BaseModel):
    renewals: List[CreateRenewal]


class RenewalResponse(RenewalBase):
    id: str
    contract_id: str
    created_at: datetime
    updated_at: datetime
    contract_id: Optional[str] = None

    class Config:
        from_attributes = True
