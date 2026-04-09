from sqlalchemy import Table, Column, ForeignKey
from common.database import Base

authority_level_permissions = Table(
    "t_authority_level_permissions",
    Base.metadata,
    Column("authority_level_id", ForeignKey("t_authority_levels.id")),
    Column("permission_id", ForeignKey("t_permissions.id")),
)