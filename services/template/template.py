from sqlalchemy.orm import Session
from models import Template
from schemas.template import TemplateCreate, TemplateUpdate,TemplateFullCreate
from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from models.deliverables import Deliverable
from models.mandatory_clauses import MandatoryClause
from models.payment_terms import PaymentTerm
from models.renewals import Renewal


class TemplateService:
    def __init__(self):
        pass

    def create_template(self, db: Session, template: TemplateCreate):
        template = Template(**template.dict())
        db.add(template)
        db.commit()
        db.refresh(template)
        return template
    
    def create_template_full(self, db: Session, data: TemplateFullCreate):
        try:
            template_data = data.dict(
                exclude={
                    "deliverables",
                    "mandatory_clauses",
                    "payment_terms",
                    "renewals"
                }
            )
            print("✅ TEMPLATE DATA:", template_data)

            template = Template(**template_data)
            db.add(template)
            db.flush()  # ✅ IMPORTANT (no commit yet)

            template_id = template.id

            # Deliverables
            deliverables = [
                Deliverable(
                    milestone=d.milestone,
                    deliverable=d.deliverable,
                    due_date=d.due_date,
                    owner_of_action=d.owner_of_action,
                    email_id=d.email_id,
                    description=d.description,
                    type="template",
                    reference_id=template_id
                )
                for d in data.deliverables
            ]

            # Mandatory Clauses
            clauses = [
                MandatoryClause(
                    clause_name=c.clause_name,
                    description=c.description,
                    clause_content=c.clause_content,
                    category_id=c.category_id,
                    status_id=c.status_id,
                    type="template",
                    reference_id=template_id
                )
                for c in data.mandatory_clauses
            ]

            # Payment Terms
            payments = [
                PaymentTerm(
                    milestone=p.milestone,
                    payment_percentage=p.payment_percentage,
                    payment_amount=p.payment_amount,
                    payment_condition=p.payment_condition,
                    type="template",
                    reference_id=template_id
                )
                for p in data.payment_terms
            ]

            # Renewals
            renewals = [
                Renewal(
                    renewal_type=r.renewal_type,
                    renewal_date=r.renewal_date,
                    renewal_term=r.renewal_term,
                    days_before_renewal=r.days_before_renewal,
                    frequency=r.frequency,
                    notification_email=r.notification_email,
                    type="template",
                    reference_id=template_id
                )
                for r in data.renewals
            ]

            db.add_all(deliverables + clauses + payments + renewals)

            db.commit()  # ✅ single commit
            db.refresh(template)

            return template

        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
    
    def update_template_full(self, db: Session, template_id: str, data: TemplateFullCreate):
        try:
            template = db.query(Template).filter(Template.id == template_id).first()
            if not template:
                raise HTTPException(status_code=404, detail="Template not found")

            # Update base fields
            template.template_name = data.template_name
            template.template_description = data.template_description
            template.category_id = data.category_id

            # DELETE OLD DATA
            db.query(Deliverable).filter(
                Deliverable.type == "template",
                Deliverable.reference_id == template_id
            ).delete()

            db.query(MandatoryClause).filter(
                MandatoryClause.type == "template",
                MandatoryClause.reference_id == template_id
            ).delete()

            db.query(PaymentTerm).filter(
                PaymentTerm.type == "template",
                PaymentTerm.reference_id == template_id
            ).delete()

            db.query(Renewal).filter(
                Renewal.type == "template",
                Renewal.reference_id == template_id
            ).delete()

            db.commit()

            # RE-CREATE
            return self.create_template_full(db, data)

        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=400, detail=str(e))
    
    def get_template_full(self, db: Session, template_id: str):
        template = db.query(Template).options(joinedload(Template.template_category)).filter(Template.id == template_id).first()
        print(template, "bbbbbbbbbb111111111111111111111111111111111111")

        if not template:
            raise HTTPException(status_code=404, detail="Template not found")

        deliverables = db.query(Deliverable).filter(
            Deliverable.type == "template",
            Deliverable.reference_id == template_id
        ).all()

        clauses = db.query(MandatoryClause).filter(
            MandatoryClause.type == "template",
            MandatoryClause.reference_id == template_id
        ).all()

        payments = db.query(PaymentTerm).filter(
            PaymentTerm.type == "template",
            PaymentTerm.reference_id == template_id
        ).all()

        renewals = db.query(Renewal).filter(
            Renewal.type == "template",
            Renewal.reference_id == template_id
        ).all()

        return {
            "template": template,
            "deliverables": deliverables,
            "mandatory_clauses": clauses,
            "payment_terms": payments,
            "renewals": renewals,
        }

    def get_templates(self, db: Session, page: int = 1, limit: int = 100):
        page = (page - 1) * limit
        templates = (
            db.query(Template)
            .options(joinedload(Template.template_category))
            .offset(page)
            .limit(limit)
            .all()
        )
        return {"rows": templates, "total": db.query(Template).count()}

    def get_template(self, db: Session, template_id: str):
        template = (
            db.query(Template)
            .options(joinedload(Template.template_category))
            .filter(Template.id == template_id)
            .first()
        )
        if not template:
            raise HTTPException(status_code=404, detail="Template not found")
        return template

    def update_template(
        self, db: Session, template_id: str, template_in: TemplateUpdate
    ):
        db_template = self.get_template(db, template_id)
        update_data = template_in.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_template, key, value)
        db.commit()
        db.refresh(db_template)
        return db_template

    def delete_template(self, db: Session, template_id: str):
        db_template = self.get_template(db, template_id)
        db.delete(db_template)
        db.commit()
        return {"message": "Template deleted successfully"}
