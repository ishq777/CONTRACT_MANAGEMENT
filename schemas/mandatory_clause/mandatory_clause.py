from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from schemas.category.category import CategoryResponse
from schemas.status.status import StatusResponse
from schemas.user.user import UserResponse
from typing import List


class MandatoryClauseBase(BaseModel):
    clause_name: str
    description: str
    clause_content: str
    category_id: str
    status_id: str
    approval_user_id: str


class MandatoryClauseCreate(MandatoryClauseBase):
    pass

class TemplateMandatoryClauseCreate(BaseModel):
    clause_name: str
    description: Optional[str] = None
    clause_content: Optional[str] = None
    approval_user_id: Optional[str] = None
    category_id: str
    status_id: str

class MandatoryClauseUpdate(BaseModel):
    clause_name: Optional[str] = None
    description: Optional[str] = None
    clause_content: Optional[str] = None
    category_id: Optional[str] = None
    status_id: Optional[str] = None
    approval_user_id: Optional[str] = None


class MandatoryClauseResponse(MandatoryClauseBase):
    id: str
    category: Optional[CategoryResponse] = None
    status: Optional[StatusResponse] = None
    approval_user: Optional[UserResponse] = None
    created_at: datetime
    updated_at: datetime
    approval_user_id: Optional[str] = None

    class Config:
        from_attributes = True

class MandatoryClausePaginationResponse(BaseModel):
    rows: List[MandatoryClauseResponse]
    total: int
