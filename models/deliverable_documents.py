from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid

if TYPE_CHECKING:
    from .deliverables import Deliverable


class DeliverableDocument(Base, TimestampMixin):
    __tablename__ = "t_deliverable_documents"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uuid.uuid4)
    document_path: Mapped[str] = mapped_column(String, nullable=False)
    deliverable_id: Mapped[str] = mapped_column(String, ForeignKey("t_deliverables.id"))
    deliverable: Mapped["Deliverable"] = relationship(
        "Deliverable", back_populates="documents"
    )
