from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin

if TYPE_CHECKING:
    from .users import User


class Signature(Base, TimestampMixin):
    __tablename__ = "t_signatures"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    signature_path: Mapped[str] = mapped_column(String)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("t_users.id"))
    user: Mapped["User"] = relationship("User", back_populates="signature")
