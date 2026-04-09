from sqlalchemy import Table, ForeignKey, Column
from common.database import Base

user_roles = Table(
    "t_user_roles",
    Base.metadata,
    Column("user_id", ForeignKey("t_users.id")),
    Column("role_id", ForeignKey("t_roles.id")),
)