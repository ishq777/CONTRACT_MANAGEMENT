from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin

if TYPE_CHECKING:
    from .contracts import Contract


class ContractSignatory(Base, TimestampMixin):
    __tablename__ = "t_contract_signatories"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String)
    organization: Mapped[str] = mapped_column(String)

    contract_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_contracts.id"), nullable=False
    )
    contract: Mapped["Contract"] = relationship(
        "Contract", back_populates="signatories"
    )
