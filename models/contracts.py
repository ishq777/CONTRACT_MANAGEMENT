from typing import TYPE_CHECKING, List
from sqlalchemy import String, ForeignKey, Date, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin
from datetime import date

if TYPE_CHECKING:
    from .categories import Category
    from .status import Status
    from .deliverables import Deliverable
    from .mandatory_clauses import MandatoryClause
    from .payment_terms import PaymentTerm
    from .contract_signatories import ContractSignatory
    from .contract_clauses import ContractClause
    from . renewals import Renewal
    from .contract_mandatory_clauses import ContractMandatoryClause


class Contract(TimestampMixin, Base):
    __tablename__ = "t_contracts"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    contract_title: Mapped[str] = mapped_column(String, nullable=False)
    client_name: Mapped[str] = mapped_column(String, nullable=False)
    total_value: Mapped[str] = mapped_column(String, nullable=False)
    contract_start_date: Mapped[date] = mapped_column(Date, nullable=False)
    contract_end_date: Mapped[date] = mapped_column(Date, nullable=False)
    description: Mapped[str] = mapped_column(Text)

    category_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_categories.id"), nullable=False
    )
    contract_category: Mapped["Category"] = relationship(
        "Category", back_populates="contracts"
    )

    status_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_status.id"), nullable=False
    )
    contract_status: Mapped["Status"] = relationship(
        "Status", back_populates="contracts"
    )
    deliverables: Mapped[List["Deliverable"]] = relationship(
        "Deliverable", back_populates="contract"
    )

    # clauses: Mapped[List["MandatoryClause"]] = relationship(
    #     "MandatoryClause",
    #     secondary="t_contract_clauses",
    #     back_populates="contracts",
    # )

    clauses: Mapped[List["ContractClause"]] = relationship(
        "ContractClause",
        back_populates="contract",
        cascade="all, delete-orphan"
    )

    payment_terms: Mapped[List["PaymentTerm"]] = relationship(
        "PaymentTerm", back_populates="contract", cascade="all, delete-orphan"
    )

    signatories: Mapped[List["ContractSignatory"]] = relationship(
        "ContractSignatory", back_populates="contract", cascade="all, delete-orphan"
    )
    
    renewals: Mapped[List["Renewal"]] = relationship(
    "Renewal",
    back_populates="contract",
    cascade="all, delete-orphan"
    )
    
    contract_mandatory_clauses: Mapped[List["ContractMandatoryClause"]] = relationship(
    "ContractMandatoryClause",
    back_populates="contract",
    cascade="all, delete-orphan"
    )


