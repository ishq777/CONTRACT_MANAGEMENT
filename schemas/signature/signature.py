from pydantic import BaseModel
from typing import Optional
import uuid
from fastapi import File, UploadFile
from schemas.user.user import UserResponse

class SignatureBase(BaseModel):
    signature_path: str
    user_id: str


class SignatureUpload(SignatureBase):
    file: UploadFile = File(...)
    pass


class SignatureResponse(SignatureBase):
    id: str
    user: UserResponse
    

    class Config:
        from_attributes = True
