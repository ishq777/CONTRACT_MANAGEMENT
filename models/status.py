from typing import List, TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin
from common.enum.module_type import ModuleType
from sqlalchemy import Enum

if TYPE_CHECKING:
    from .mandatory_clauses import MandatoryClause
    from .contracts import Contract
    from .deliverables import Deliverable
    from .contract_mandatory_clauses import ContractMandatoryClause


class Status(Base, TimestampMixin):
    __tablename__ = "t_status"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    status: Mapped[str] = mapped_column(String)
    type: Mapped[str] = mapped_column(
        Enum(
            ModuleType,
            name="module_type_enum",
            values_callable=lambda e: [i.value for i in e],
        ),
        nullable=False,
    )

    mandatory_clauses: Mapped[List["MandatoryClause"]] = relationship(
        "MandatoryClause", back_populates="status"
    )

    contract_mandatory_clauses: Mapped[List["ContractMandatoryClause"]] = relationship(
        "ContractMandatoryClause", back_populates="status"
    )

    contracts: Mapped[List["Contract"]] = relationship(
        "Contract", back_populates="contract_status"
    )

    deliverables: Mapped[List["Deliverable"]] = relationship(
        "Deliverable", back_populates="status"
    )
