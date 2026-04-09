from typing import TYPE_CHECKING, List, Optional
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from .categories import Category
    from .status import Status
    from .users import User
    from .contracts import Contract
    from .contract_clauses import ContractClause


class MandatoryClause(Base, TimestampMixin):
    __tablename__ = "t_mandatory_clauses"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    clause_name: Mapped[str] = mapped_column(Text, index=True)
    description: Mapped[str] = mapped_column(Text)
    clause_content: Mapped[str] = mapped_column(Text)
    category_id: Mapped[str] = mapped_column(String, ForeignKey("t_categories.id"))
    status_id: Mapped[str] = mapped_column(String, ForeignKey("t_status.id"))

    category: Mapped["Category"] = relationship(
        "Category", back_populates="mandatory_clauses"
    )
    status: Mapped["Status"] = relationship(
        "Status", back_populates="mandatory_clauses"
    )
    
    approval_user_id: Mapped[str] = mapped_column(String, ForeignKey("t_users.id"), nullable=True)
    approval_user: Mapped["User"] = relationship(
        "User", back_populates="mandatory_clauses"
    )

    # contracts: Mapped[List["Contract"]] = relationship(
    #     "Contract", secondary="t_contract_clauses", back_populates="clauses"
    # )

    contracts: Mapped[List["ContractClause"]] = relationship(
        "ContractClause",
        back_populates="clause",
    )
    type: Mapped[str] = mapped_column(String, nullable=True, default="default")
    reference_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
