from typing import TYPE_CHECKING, List
from sqlalchemy import String, Text, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from .contracts import Contract
    from .priorities import Priority
    from .status import Status
    from .deliverable_documents import DeliverableDocument


class Deliverable(Base, TimestampMixin):
    __tablename__ = "t_deliverables"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    milestone: Mapped[str] = mapped_column(Text, index=True, nullable=False)
    deliverable: Mapped[str] = mapped_column(Text)
    due_date: Mapped[datetime] = mapped_column(Date, nullable=False)
    owner_of_action: Mapped[str] = mapped_column(String, nullable=False)
    email_id: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text)
    completion_note: Mapped[str] = mapped_column(Text, nullable=True)
    # document_path: Mapped[str] = mapped_column(String, nullable=True)

    contract_id: Mapped[str] = mapped_column(String, ForeignKey("t_contracts.id"), nullable=True)
    contract: Mapped["Contract"] = relationship(
        "Contract", back_populates="deliverables"
    )

    priority_id: Mapped[str] = mapped_column(String, ForeignKey("t_priorities.id"), nullable=True)
    priority: Mapped["Priority"] = relationship(
        "Priority", back_populates="deliverables"
    )

    status_id: Mapped[str] = mapped_column(String, ForeignKey("t_status.id"), nullable=True)
    status: Mapped["Status"] = relationship("Status", back_populates="deliverables")

    documents: Mapped[List["DeliverableDocument"]] = relationship(
        "DeliverableDocument", back_populates="deliverable"
    )
    type: Mapped[str] = mapped_column(String, nullable=True)
    reference_id: Mapped[str] = mapped_column(String, nullable=True)
