from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from schemas.deliverable.deliverable import CreateSingleDeliverable, UpdateDeliverable
from models.deliverables import Deliverable
from typing import List
import os
import shutil
import uuid
from models.deliverable_documents import DeliverableDocument
from fastapi import UploadFile
from models.status import Status
from models.contracts import Contract
from services.contract.contract import ContractService


class DeliverableService:
    def __init__(self, contract_service: ContractService):
        self.contract_service = contract_service

    def get_all_contracts(self, db: Session):
        return db.query(Contract).all()

    def create_deliverable(self, db: Session, deliverable_in: CreateSingleDeliverable):
        status_id = self.contract_service.get_deliverable_status(
            db, deliverable_in.deliverable_status
        )
        deliverable = Deliverable(
            **deliverable_in.dict(exclude={"deliverable_status"}), status_id=status_id
        )
        db.add(deliverable)
        db.commit()
        db.refresh(deliverable)
        return deliverable

    def get_all_deliverables(
        self,
        db: Session,
        page: int,
        limit: int,
    ):
        page = (page - 1) * limit
        data = (
            db.query(Deliverable)
            .options(
                joinedload(Deliverable.documents),
                joinedload(Deliverable.status),
                joinedload(Deliverable.priority),
                joinedload(Deliverable.contract),
            )
            .offset(page)
            .limit(limit)
            .all()
        )
        return {"rows": data, "total": db.query(Deliverable).count()}

    def get_deliverable(self, db: Session, deliverable_id: str):
        return (
            db.query(Deliverable)
            .options(
                joinedload(Deliverable.status),
                joinedload(Deliverable.priority),
                joinedload(Deliverable.contract),
                joinedload(Deliverable.documents),
            )
            .filter(Deliverable.id == deliverable_id)
            .first()
        )

    def update_deliverable(
        self,
        db: Session,
        deliverable_id: str,
        update_deliverable: UpdateDeliverable,
        file: List[UploadFile] | None = None,
    ):
        deliverable = (
            db.query(Deliverable).filter(Deliverable.id == deliverable_id).first()
        )
        if not deliverable:
            raise HTTPException(status_code=404, detail="Deliverable not found")
        data = update_deliverable.model_dump(exclude_unset=True)

        for key, value in data.items():
            if value is not None:
                setattr(deliverable, key, value)

        upload_files = []
        if file:
            existing_docs = (
                db.query(DeliverableDocument)
                .filter(DeliverableDocument.deliverable_id == deliverable_id)
                .all()
            )
            if existing_docs:
                db.query(DeliverableDocument).filter(
                    DeliverableDocument.deliverable_id == deliverable_id
                ).delete()
                for doc in existing_docs:
                    if os.path.exists(doc.document_path):
                        os.remove(doc.document_path)
                db.commit()
            if not os.path.exists("public/deliverable_documents/"):
                os.makedirs("public/deliverable_documents/")
            for f in file:
                file_extension = f.filename.split(".")[-1]
                unique_filename = f"{uuid.uuid4()}.{file_extension}"
                file_path = os.path.join(
                    "public/deliverable_documents/" + unique_filename
                )
                with open(file_path, "wb") as buffer:
                    shutil.copyfileobj(f.file, buffer)
                upload_files.append((file_path, deliverable_id))

        db.add_all(
            [
                DeliverableDocument(
                    document_path=file_path, deliverable_id=deliverable_id
                )
                for file_path, deliverable_id in upload_files
            ]
        )
        # if file:
        #     file_extension = file.filename.split(".")[-1]
        #     unique_filename = f"{uuid.uuid4()}.{file_extension}"
        #     file_path = os.path.join("public/deliverable_documents/" + unique_filename)
        #     with open(file_path, "wb") as buffer:
        #         shutil.copyfileobj(file.file, buffer)
        #     deliverable.document_path = file_path

        db.commit()
        db.refresh(deliverable)
        return deliverable

    def get_deliverable_documents(self, db: Session, deliverable_id: str):
        return (
            db.query(DeliverableDocument)
            .filter(DeliverableDocument.deliverable_id == deliverable_id)
            .all()
        )

    def deliverables_dashboard(self, db: Session):
        totral_deliverables = db.query(Deliverable).count()
        completed_deliverables = (
            db.query(Deliverable)
            .options(joinedload(Deliverable.status))
            .join(Status)
            .filter(Status.status == "Completed" and Status.type == "Deliverable")
            .count()
        )
        pending_deliverables = (
            db.query(Deliverable)
            .options(joinedload(Deliverable.status))
            .join(Status)
            .filter(Status.status == "Pending" and Status.type == "Deliverable")
            .count()
        )
        in_progress_deliverables = (
            db.query(Deliverable)
            .options(joinedload(Deliverable.status))
            .join(Status)
            .filter(Status.status == "In-Progress" and Status.type == "Deliverable")
            .count()
        )
        overdue_deliverables = (
            db.query(Deliverable)
            .options(joinedload(Deliverable.status))
            .join(Status)
            .filter(Status.status == "Overdue" and Status.type == "Deliverable")
            .count()
        )
        return {
            "total_deliverables": totral_deliverables,
            "completed_deliverables": completed_deliverables,
            "pending_deliverables": pending_deliverables,
            "in_progress_deliverables": in_progress_deliverables,
            "overdue_deliverables": overdue_deliverables,
        }
