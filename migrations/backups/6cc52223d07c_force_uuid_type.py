"""force_uuid_type

Revision ID: 6cc52223d07c
Revises: 3cd3ea84feb6
Create Date: 2026-02-12 16:13:03.469012

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "6cc52223d07c"
down_revision: Union[str, Sequence[str], None] = "3cd3ea84feb6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Drop the primary key constraint (Postgres requires this before changing PK type)
    # op.execute("ALTER TABLE posts DROP CONSTRAINT IF EXISTS posts_pkey CASCADE")

    # 2. Change type and convert data (even if empty)
    # op.execute("ALTER TABLE posts ALTER COLUMN id TYPE VARCHAR USING id::VARCHAR")

    # 3. Remove the SERIAL sequence default if it exists
    # op.execute("ALTER TABLE posts ALTER COLUMN id DROP DEFAULT")

    # 4. Re-add the primary key constraint
    # op.execute("ALTER TABLE posts ADD PRIMARY KEY (id)")
    pass


def downgrade() -> None:
    # op.execute("ALTER TABLE posts DROP CONSTRAINT IF EXISTS posts_pkey CASCADE")
    # Conversion back to int might fail if UUID strings are present
    # op.execute("ALTER TABLE posts ALTER COLUMN id TYPE INTEGER USING id::INTEGER")
    # op.execute("ALTER TABLE posts ADD PRIMARY KEY (id)")
    pass
