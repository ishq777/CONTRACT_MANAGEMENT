from fastapi import Request, HTTPException, status
from common.database import SessionLocal


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_user_context(request: Request):
    user = getattr(request.state, "user", None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User context not found"
        )
    return user


# class RoleChecker:
#     def __init__(self, allowed_roles: list):
#         self.allowed_roles = allowed_roles

#     def __call__(self, request: Request):
#         user = get_user_context(request)
#         user_role = user.get("role")

#         if user_role not in self.allowed_roles:
#             raise HTTPException(
#                 status_code=status.HTTP_403_FORBIDDEN,
#                 detail="You do not have permission to access this resource",
#             )
#         return True


class RoleChecker:
    def __init__(self, allowed_roles: list[str]):
        self.allowed_roles = set(allowed_roles)

    def __call__(self, request: Request):
        user = get_user_context(request)

        roles_data = user.get("role") or user.get("roles", [])

        role_names = set()
        if isinstance(roles_data, str):
            role_names.add(roles_data)
        elif isinstance(roles_data, list):
            for role in roles_data:
                if isinstance(role, str):
                    role_names.add(role)
                elif isinstance(role, dict) and "role" in role:
                    role_names.add(role["role"])

        if not role_names.intersection(self.allowed_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource",
            )

        return True
