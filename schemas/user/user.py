from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional, List
from schemas.role.role import RoleResponse
from schemas.schedule_of_authority.schedule_authority import ScheduleShortResponse


class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserAdminCreate(UserBase):
    password: str
    role_id: str


class UserCreate(UserBase):
    # password: str
    # role_id: str
    # job_role: str
    # department: str
    # authority_level_id: str
    is_active: bool
    role_ids: list[str]


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    job_role: Optional[str] = None
    department: Optional[str] = None
    authority_level_id: Optional[str] = None
    is_active: Optional[bool] = None
    role_ids: Optional[list[str]] = None


class UserResponse(UserBase):
    id: str
    # role_id: str
    job_role: str | None = None
    department: str | None = None
    is_active: bool | None = None
    # role: Optional[RoleResponse] = None
    authority_level: Optional[ScheduleShortResponse] = None
    roles: Optional[List[RoleResponse]] = None

    model_config = ConfigDict(from_attributes=True)


class UserPaginationResponse(BaseModel):
    rows: List[UserResponse]
    total: int
