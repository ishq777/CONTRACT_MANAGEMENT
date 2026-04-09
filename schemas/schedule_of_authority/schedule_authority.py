from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from pydantic import ConfigDict


class PermissionBase(BaseModel):
    name: str


class PermissionCreate(PermissionBase):
    pass


class PermissionUpdate(PermissionBase):
    name: Optional[str] = None


class PermissionSimple(PermissionBase):
    id: str


class ScheduleOfAuthorityBase(BaseModel):
    authority_level_name: str
    contract_limit: str


class ScheduleOfAuthorityCreate(ScheduleOfAuthorityBase):
    permissions: list[str]


class ScheduleOfAuthorityUpdate(ScheduleOfAuthorityBase):
    authority_level_name: Optional[str] = None
    contract_limit: Optional[str] = None
    permissions: Optional[list[str]] = None


class ScheduleOfAuthorityResponse(ScheduleOfAuthorityBase):
    id: str
    permissions: List[PermissionSimple]
    users_count: Optional[int] = 0
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ScheduleOfAuthorityPaginationResponse(BaseModel):
    rows: List[ScheduleOfAuthorityResponse]
    total: int


class ScheduleShortResponse(BaseModel):
    id: str
    authority_level_name: str
    contract_limit: str

    model_config = ConfigDict(from_attributes=True)


class PermissionResponse(PermissionBase):
    id: str
    created_at: datetime
    updated_at: datetime


class PermissionPaginationResponse(BaseModel):
    rows: List[PermissionResponse]
    total: int

    class Config:
        from_attributes = True
