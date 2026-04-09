from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.database import Base
import uuid
from common.core_models import TimestampMixin
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from .categories import Category

class Template(Base, TimestampMixin):
    __tablename__ = "t_templates"
    id: Mapped[str] = mapped_column(
        String, primary_key=True, index=True, default=lambda: str(uuid.uuid4())
    )

    template_name: Mapped[str] = mapped_column(Text, nullable=False)
    template_description: Mapped[str] = mapped_column(Text, nullable=False)
    template_content: Mapped[dict] = mapped_column(JSONB, nullable=True)

    category_id: Mapped[str] = mapped_column(String, ForeignKey("t_categories.id"), nullable=False)
    template_category: Mapped["Category"] = relationship(
        "Category", back_populates="templates"
    )
