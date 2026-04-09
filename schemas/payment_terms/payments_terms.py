from pydantic import BaseModel
from typing import Optional,List
from datetime import datetime


class PaymentTermBase(BaseModel):
    milestone: str
    payment_percentage: float
    payment_amount: str
    payment_condition: str

class CreatePaymentTerm(PaymentTermBase):
    pass

class BulkCreatePaymentTerms(BaseModel):
    payment_terms: List[CreatePaymentTerm]

class UpdatePaymentTerm(BaseModel):
    milestone: Optional[str] = None
    payment_percentage: Optional[float] = None
    payment_amount: Optional[str] = None
    payment_condition: Optional[str] = None

class PaymentTermResponse(PaymentTermBase):
    id: str
    type: str
    reference_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PaymentTermPaginationResponse(BaseModel):
    rows: List[PaymentTermResponse]
    total: int