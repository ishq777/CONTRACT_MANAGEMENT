from sqlalchemy.orm import Session
from models.signatures import Signature
from models.users import User
from fastapi import HTTPException, File, UploadFile, Depends
from dependency_injector.wiring import inject, Provide
from common.dependencies import get_db
import os
import shutil
import uuid


class SignatureService:
    def __init__(self):
        pass

    def get_signature_by_user_id(self, db: Session, user_id: str):
        return db.query(Signature).filter(Signature.user_id == user_id).first()

    def upload_signature(
        self,
        user_id: str,
        file: UploadFile = File(...),
        db: Session = Depends(get_db),
    ):
        existing_signature = self.get_signature_by_user_id(db, user_id)
        if existing_signature:
            db.delete(existing_signature)
            db.commit()
            if os.path.exists(existing_signature.signature_path):
                os.remove(existing_signature.signature_path)

        # if not file.content_type.startswith("image/"):
        #     raise HTTPException(status_code=400, detail="Only image files allowed")

        ALLOWED_EXTENSIONS = {"svg", "png", "jpg", "jpeg", "gif"}
        ALLOWED_MIME_TYPES = {
            "image/svg+xml",
            "image/png",
            "image/jpeg",
            "image/gif",
        }

        file_ext = file.filename.split(".")[-1].lower()

        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Only SVG, PNG, JPG, JPEG, and GIF files are allowed",
            )

        if file.content_type not in ALLOWED_MIME_TYPES:
            raise HTTPException(
                status_code=400,
                detail="Invalid image type",
            )

        file_extension = file.filename.split(".")[-1]
        unique_filename = f"{uuid.uuid4()}.{file_extension}"

        file_path = os.path.join("public/signatures/" + unique_filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        db_file_path = os.path.join("/signatures/" + unique_filename)
        signature = Signature(
            signature_path=db_file_path,
            user_id=user_id,
        )

        db.add(signature)
        db.commit()
        db.refresh(signature)

        return {
            "message": "Signature uploaded successfully",
            "signature_path": db_file_path,
        }

    def get_signature_by_user_id_with_roles(self, db: Session, user_id: str):
        return (
            db.query(Signature).join(User).filter(Signature.user_id == user_id).first()
        )

    def get_all_users_with_signatures(
        self, db: Session, page: int = 1, limit: int = 100
    ):
        page = (page - 1) * limit
        users = db.query(User).join(Signature).offset(page).limit(limit).all()
        return {"rows": users, "total": db.query(User).join(Signature).count()}

    def delete_signature(self, db: Session, user_id: str):
        signature = self.get_signature_by_user_id(db, user_id)
        if not signature:
            raise HTTPException(status_code=404, detail="Signature not found")
        db.delete(signature)
        db.commit()
        if os.path.exists(signature.signature_path):
            os.remove(signature.signature_path)
        return {"message": "Signature deleted successfully"}
