from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from schemas.contract.contract import (
    ContractCreate,
    BulkCreatePaymentTerms,
    AddContractSignatories,
)
from schemas.deliverable.deliverable import BulkCreateDeliverables
from models.contracts import Contract
from models.deliverables import Deliverable
from typing import List
from models.contract_clauses import ContractClause
from models.payment_terms import PaymentTerm
from models.contract_signatories import ContractSignatory
from models.status import Status
from models.priorities import Priority
from models.renewals import Renewal
from models.templates import Template
from models.contract_mandatory_clauses import ContractMandatoryClause
import requests


class ContractService:
    AI_API_URL = "https://c7osvo2etk7qiavzuqdubbt6ne0ipbls.lambda-url.us-east-1.on.aws/"
    def __init__(self):
        pass

    def get_status_id(self, db: Session, status_name: str):
        status = (
            db.query(Status)
            .filter((Status.status == status_name) & (Status.type == "contract"))
            .first()
        )
        return status.id

    def create_contract(self, db: Session, contract: ContractCreate, status: str):
        status_id = self.get_status_id(db, status)
        contract = Contract(**contract.dict(), status_id=status_id)
        db.add(contract)
        db.commit()
        db.refresh(contract)
        return contract

    def get_deliverable_status(self, db: Session, status: str):
        status_id = (
            db.query(Status)
            .filter((Status.status == status) & (Status.type == "deliverable"))
            .first()
        )
        return status_id.id

    def get_deliverable_priority(self, db: Session, priority: str):
        priority_id = (
            db.query(Priority)
            .filter((Priority.priority == priority) & (Priority.type == "deliverable"))
            .first()
        )
        return priority_id.id

    def add_deliverables(
        self, db: Session, contract_id: str, deliverables: BulkCreateDeliverables
    ):
        try:
            existing_deliverables = (
                db.query(Deliverable)
                .filter(Deliverable.contract_id == contract_id)
                .all()
            )
            if existing_deliverables:
                db.query(Deliverable).filter(
                    Deliverable.contract_id == contract_id
                ).delete()
                db.commit()

            status_id = self.get_deliverable_status(
                db, deliverables[0].deliverable_status
            )
            priority_id = self.get_deliverable_priority(
                db, deliverables[0].deliverable_priority
            )
            deliverables = [
                Deliverable(
                    **deliverable.dict(
                        exclude={"deliverable_status", "deliverable_priority"}
                    ),
                    contract_id=contract_id,
                    status_id=status_id,
                    priority_id=priority_id,
                    type="contract",
                    reference_id=contract_id
                )
                for deliverable in deliverables
            ]

            db.add_all(deliverables)
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
        return deliverables

    def add_contract_mandatory_clauses(
    self, db: Session, contract_id: str, clauses: List
    ):
        try:
            existing = (
                db.query(ContractMandatoryClause)
                .filter(ContractMandatoryClause.contract_id == contract_id)
                .all()
            )

            if existing:
                db.query(ContractMandatoryClause).filter(
                    ContractMandatoryClause.contract_id == contract_id
                ).delete()
                db.commit()

            objects = [
                ContractMandatoryClause(
                    contract_id=contract_id,
                    type="contract",
                    reference_id=contract_id,
                    **c.dict()
                )
                for c in clauses
            ]

            db.add_all(objects)
            db.commit()

        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))

        return objects

    def add_payment_terms(
        self, db: Session, contract_id: str, payment_terms: BulkCreatePaymentTerms
    ):
        try:
            existing_payment_terms = (
                db.query(PaymentTerm)
                .filter(PaymentTerm.contract_id == contract_id)
                .all()
            )
            if existing_payment_terms:
                db.query(PaymentTerm).filter(
                    PaymentTerm.contract_id == contract_id
                ).delete()
                db.commit()

            objects = [
                PaymentTerm(contract_id=contract_id,
                            type="contract", 
                            reference_id=contract_id, 
                            **p.dict()) for p in payment_terms
            ]
            db.bulk_save_objects(objects)
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
        return {"message": "Payment terms added successfully"}

    def add_contract_signatories(
        self,
        db: Session,
        contract_id: str,
        status: str,
        signatories: AddContractSignatories,
    ):
        try:
            existing_signatories = (
                db.query(ContractSignatory)
                .filter(ContractSignatory.contract_id == contract_id)
                .all()
            )
            if existing_signatories:
                db.query(ContractSignatory).filter(
                    ContractSignatory.contract_id == contract_id
                ).delete()
                db.commit()
            objects = [
                ContractSignatory(contract_id=contract_id, **s.dict())
                for s in signatories
            ]
            db.bulk_save_objects(objects)
            contract = db.query(Contract).filter(Contract.id == contract_id).first()
            status_id = self.get_status_id(db, status)
            contract.status_id = status_id
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
        return {"message": "Contract signatories added successfully"}

    def get_contract(self, db: Session, contract_id: str):
        contract = db.query(Contract).filter(Contract.id == contract_id).first()
        if not contract:
            raise HTTPException(status_code=404, detail="Contract not found")
        return contract

    def get_contract_deliverables(self, db: Session, contract_id: str):
        deliverables = (
            db.query(Deliverable).filter(Deliverable.contract_id == contract_id).all()
        )
        return deliverables

    def get_contract_payment_terms(self, db: Session, contract_id: str):
        payment_terms = (
            db.query(PaymentTerm).filter(PaymentTerm.contract_id == contract_id).all()
        )
        return payment_terms

    def get_contract_signatories(self, db: Session, contract_id: str):
        signatories = (
            db.query(ContractSignatory)
            .filter(ContractSignatory.contract_id == contract_id)
            .all()
        )
        return signatories

    def get_contract_mandatory_clauses(self, db: Session, contract_id: str):
        clauses = (
            db.query(ContractMandatoryClause)
            .filter(ContractMandatoryClause.contract_id == contract_id)
            .all()
        )
        return clauses

    def get_all_contracts(self, db: Session, page: int, limit: int):
        page = (page - 1) * limit
        contracts = (
            db.query(Contract)
            .options(
                joinedload(Contract.contract_status),
                joinedload(Contract.contract_category),
            )
            .offset(page)
            .limit(limit)
            .all()
        )
        return {"rows": contracts, "total": db.query(Contract).count()}
    
    def add_renewals(self, db: Session, contract_id: str, renewals: List):
        try:
            existing_renewals = (
                db.query(Renewal)
                .filter(Renewal.contract_id == contract_id)
                .all()
            )

            if existing_renewals:
                db.query(Renewal).filter(
                    Renewal.contract_id == contract_id
                ).delete()
                db.commit()

            objects = [
                Renewal(contract_id=contract_id, **r.dict())
                for r in renewals
            ]

            db.add_all(objects)
            db.commit()

        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))

        return objects


    def get_contract_renewals(self, db: Session, contract_id: str):
        renewals = (
            db.query(Renewal)
            .filter(Renewal.contract_id == contract_id)
            .all()
        )
        return renewals
    
    def generate_contract_with_ai(self, db: Session, contract_description: str):
        try:
            # 🔹 STEP 1: Fetch all templates
            templates = db.query(Template).all()

            # 🔹 STEP 2: Format templates
            formatted_templates = []
            for tpl in templates:
                formatted_templates.append({
                    "id": tpl.id,
                    "template_name": tpl.template_name,
                    "category": {
                        "category": tpl.template_category.category if tpl.template_category else None
                    },
                    "description": tpl.template_description
                })

            # 🔹 STEP 3: Prepare request body
            payload = {
                "contract_description": contract_description,
                "templates": formatted_templates
            }
            print("77777777777777777777777777777777777777777777777777777777777777777777", payload)

            # 🔹 STEP 4: Call AI API
            response = requests.post(self.AI_API_URL, json=payload)

            if response.status_code != 200:
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API Error: {response.text}"
                )

            # 🔹 STEP 5: Return AI response
            return response.json()

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

