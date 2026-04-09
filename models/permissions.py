from typing import TYPE_CHECKING, Optional
from sqlalchemy import String, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid
from datetime import datetime

class Permission(Base, TimestampMixin):
    __tablename__ = "t_permissions"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )

    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    authority_levels: Mapped[list["AuthorityLevel"]] = relationship(
        "AuthorityLevel",
        secondary="t_authority_level_permissions",
        back_populates="permissions",
    )