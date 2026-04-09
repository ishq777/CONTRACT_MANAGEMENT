from typing import TYPE_CHECKING
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid

if TYPE_CHECKING:
    from .contracts import Contract
    from .categories import Category
    from .status import Status


class ContractMandatoryClause(Base, TimestampMixin):
    __tablename__ = "t_contract_mandatory_clauses"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )

    contract_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_contracts.id"), nullable=False
    )

    clause_name: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text)
    clause_content: Mapped[str] = mapped_column(Text)
    category_id: Mapped[str] = mapped_column(String, ForeignKey("t_categories.id"))
    status_id: Mapped[str] = mapped_column(String, ForeignKey("t_status.id"))

    category: Mapped["Category"] = relationship(
        "Category", back_populates="contract_mandatory_clauses"
    )
    status: Mapped["Status"] = relationship(
        "Status", back_populates="contract_mandatory_clauses"
    )

    contract: Mapped["Contract"] = relationship(
        "Contract", back_populates="contract_mandatory_clauses"
    )