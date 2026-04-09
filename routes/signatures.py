from fastapi import APIRouter, Depends, HTTPException, Form, File, UploadFile
from sqlalchemy.orm import Session
from typing import List
from common.dependencies import get_db
from schemas.signature.signature import SignatureResponse, SignatureUpload
from dependency_injector.wiring import inject, Provide
from injection.container import Application
from services.signature.signature import SignatureService
from schemas.user.user import UserPaginationResponse

router = APIRouter()


@router.post("/")
@inject
def upload_signature(
    user_id: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    signature_service: SignatureService = Depends(
        Provide[Application.services.signature_service]
    ),
):
    return signature_service.upload_signature(user_id, file, db)


@router.get("/", response_model=UserPaginationResponse)
@inject
def get_all_users_with_signatures(
    db: Session = Depends(get_db),
    page: int = 1,
    limit: int = 100,
    signature_service: SignatureService = Depends(
        Provide[Application.services.signature_service]
    ),
):
    return signature_service.get_all_users_with_signatures(db, page, limit)


@router.get("/{user_id}", response_model=SignatureResponse)
@inject
def get_signature(
    user_id: str,
    db: Session = Depends(get_db),
    signature_service: SignatureService = Depends(
        Provide[Application.services.signature_service]
    ),
):
    return signature_service.get_signature_by_user_id(db, user_id)


@router.delete("/{user_id}")
@inject
def delete_signature(
    user_id: str,
    db: Session = Depends(get_db),
    signature_service: SignatureService = Depends(
        Provide[Application.services.signature_service]
    ),
):
    return signature_service.delete_signature(db, user_id)
