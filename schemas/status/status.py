from pydantic import BaseModel
from typing import Optional, List


class StatusBase(BaseModel):
    status: str
    type: str


class StatusCreate(StatusBase):
    pass


class StatusUpdate(BaseModel):
    status: Optional[str] = None
    type: Optional[str] = None


class StatusResponse(StatusBase):
    id: str
    
    class Config:
        from_attributes = True

class StatusPaginationResponse(BaseModel):
    rows: List[StatusResponse]
    total: int
    
    class Config:
        from_attributes = True

    
# StatusPaginationResponse.model_rebuild()