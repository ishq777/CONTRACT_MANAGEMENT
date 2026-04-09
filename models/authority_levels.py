from typing import TYPE_CHECKING, List
from sqlalchemy import String, Text, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from .users import User
    from .permissions import Permission


class AuthorityLevel(Base, TimestampMixin):
    __tablename__ = "t_authority_levels"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    authority_level_name: Mapped[str] = mapped_column(Text, index=True)
    contract_limit: Mapped[str] = mapped_column(String)

    users: Mapped[List["User"]] = relationship("User", back_populates="authority_level")

    permissions: Mapped[list["Permission"]] = relationship(
        "Permission",
        secondary="t_authority_level_permissions",
        back_populates="authority_levels",
    )
