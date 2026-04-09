from pydantic import BaseModel
from datetime import datetime
from typing import List


class PriorityBase(BaseModel):
    priority: str
    type: str

class PriorityCreate(PriorityBase):
    pass

class PriorityUpdate(PriorityBase):
    pass

class PriorityResponse(PriorityBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PriorityNameResponse(BaseModel):
    id: str
    priority: str
    class Config:
        from_attributes = True    

class PriorityResponsePagination(BaseModel):
    rows: List[PriorityResponse]
    total: int
