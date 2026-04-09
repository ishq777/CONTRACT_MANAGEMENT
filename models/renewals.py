from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey, Date, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin
from datetime import date

if TYPE_CHECKING:
    from .contracts import Contract


class Renewal(Base, TimestampMixin):
    __tablename__ = "t_renewals"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )

    contract_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_contracts.id"), nullable=True
    )

    renewal_type: Mapped[str] = mapped_column(String, nullable=True) 

    renewal_date: Mapped[date] = mapped_column(Date, nullable=True)

    renewal_term: Mapped[str] = mapped_column(String, nullable=True)  

    days_before_renewal: Mapped[int] = mapped_column(Integer, nullable=True)

    frequency: Mapped[str] = mapped_column(String, nullable=True)  

    notification_email: Mapped[str] = mapped_column(String, nullable=True)

    contract: Mapped["Contract"] = relationship(
        "Contract", back_populates="renewals"
    )
    type: Mapped[str] = mapped_column(String, nullable=True)
    reference_id: Mapped[str] = mapped_column(String, nullable=True)
