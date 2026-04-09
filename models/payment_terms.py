from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey, Float, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin

if TYPE_CHECKING:
    from .contracts import Contract


class PaymentTerm(Base, TimestampMixin):
    __tablename__ = "t_payment_terms"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    milestone: Mapped[str] = mapped_column(Text)
    payment_percentage: Mapped[float] = mapped_column(Float)
    payment_amount: Mapped[str] = mapped_column(String)
    payment_condition: Mapped[str] = mapped_column(Text)

    contract_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_contracts.id"), nullable=True
    )
    contract: Mapped["Contract"] = relationship(
        "Contract", back_populates="payment_terms"
    )
    type: Mapped[str] = mapped_column(String, nullable=True)
    reference_id: Mapped[str] = mapped_column(String, nullable=True)
