from typing import List, TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin
from datetime import datetime

if TYPE_CHECKING:
    from .users import User


class Role(Base, TimestampMixin):
    __tablename__ = "t_roles"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    role: Mapped[str] = mapped_column(String)
    
    users: Mapped[List["User"]] = relationship(
        "User",
        secondary= "t_user_roles",
        back_populates= "roles"
    )

    # users: Mapped[List["User"]] = relationship("User", back_populates="role")
