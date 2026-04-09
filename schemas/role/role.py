from __future__ import annotations
from pydantic import BaseModel
from typing import Optional, List

class RoleBase(BaseModel):
    role: str


class RoleCreate(RoleBase):
    pass


class RoleUpdate(BaseModel):
    role: Optional[str] = None


class RoleResponse(RoleBase):
    id: str
    
class RoleResponsePagination(BaseModel):
    rows: List[RoleResponse]
    count: int
    
    class Config:
       from_attributes = True
    
RoleResponsePagination.model_rebuild()

 
