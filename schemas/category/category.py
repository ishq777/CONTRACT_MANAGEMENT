from pydantic import BaseModel
from typing import Optional, List


class CategoryBase(BaseModel):
    category: str
    type: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    category: Optional[str] = None
    type: Optional[str] = None


class CategoryResponse(CategoryBase):
    id: str


class CategoryPaginationResponse(BaseModel):
    rows: List[CategoryResponse]
    total: int
    
    class Config:
        from_attributes = True
