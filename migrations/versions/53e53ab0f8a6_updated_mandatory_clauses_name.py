"""updated mandatory clauses name.

Revision ID: 53e53ab0f8a6
Revises: 6a6c63578d27
Create Date: 2026-03-05 15:19:31.875166

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "53e53ab0f8a6"
down_revision: Union[str, Sequence[str], None] = "6a6c63578d27"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # Rename table
    op.rename_table("t_mandatory_clause", "t_mandatory_clauses")

    # Rename indexes if they exist
    op.execute(
        "ALTER INDEX ix_t_mandatory_clause_id RENAME TO ix_t_mandatory_clauses_id"
    )

    op.execute(
        "ALTER INDEX ix_t_mandatory_clause_clause_name RENAME TO ix_t_mandatory_clauses_clause_name"
    )


def downgrade() -> None:
    """Downgrade schema."""

    # Rename table back
    op.rename_table("t_mandatory_clauses", "t_mandatory_clause")

    # Rename indexes back
    op.execute(
        "ALTER INDEX ix_t_mandatory_clauses_id RENAME TO ix_t_mandatory_clause_id"
    )

    op.execute(
        "ALTER INDEX ix_t_mandatory_clauses_clause_name RENAME TO ix_t_mandatory_clause_clause_name"
    )
