from typing import TYPE_CHECKING, List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid

if TYPE_CHECKING:
    from .deliverables import Deliverable


class Priority(Base, TimestampMixin):
    __tablename__ = "t_priorities"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    priority: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)

    deliverables: Mapped[List["Deliverable"]] = relationship(
        "Deliverable", back_populates="priority"
    )
    
