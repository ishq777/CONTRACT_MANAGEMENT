from typing import TYPE_CHECKING, Optional, List
from sqlalchemy import String, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
from common.core_models import TimestampMixin
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from .roles import Role
    from .authority_levels import AuthorityLevel
    from .signatures import Signature
    from .mandatory_clauses import MandatoryClause


class User(Base, TimestampMixin):
    __tablename__ = "t_users"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )
    username: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    password: Mapped[str] = mapped_column(String)
    # role_id: Mapped[str] = mapped_column(String, ForeignKey("t_roles.id"))
    # role: Mapped["Role"] = relationship("Role", back_populates="users")
    
    roles: Mapped[List["Role"]] = relationship(
        "Role",
        secondary= "t_user_roles",
        back_populates= "users"
    )
    
    job_role: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    department: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    authority_level_id: Mapped[str] = mapped_column(
        String, ForeignKey("t_authority_levels.id"), nullable=True
    )
    authority_level: Mapped["AuthorityLevel"] = relationship(
        "AuthorityLevel", back_populates="users"
    )
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=True)

    mandatory_clauses: Mapped[List["MandatoryClause"]] = relationship(
        "MandatoryClause", back_populates="approval_user"
    )
    signature: Mapped["Signature"] = relationship("Signature", back_populates="user")
