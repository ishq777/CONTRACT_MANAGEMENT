import uvicorn
import os
from fastapi import FastAPI
from common.database import engine, Base
from injection.container import container
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.security import HTTPBearer
from fastapi import Depends
from middlewares.auth_middleware import AuthMiddleware
from middlewares.response_interceptor import ResponseInterceptor
from common.error_handlers import add_exception_handlers


from routes import (
    mandatory_clause_router,
    status_router,
    category_router,
    roles_router,
    auth_router,
    users_router,
    schedule_authority_router,
    signature_router,
    template_router,
    contract_router,
    priority_router,
    deliverable_router,
)


Base.metadata.create_all(bind=engine)

security = HTTPBearer(auto_error=False)

app = FastAPI(
    title="SCM API Gateway",
    description="Smart Contract Management API Gateway",
    version="1.0.0",
    dependencies=[Depends(security)],
    swagger_ui_parameters={"persistAuthorization": True},
)


app.mount("/public", StaticFiles(directory="public"), name="public")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


add_exception_handlers(app)
app.add_middleware(ResponseInterceptor)
# app.add_middleware(AuthMiddleware)

app.include_router(
    mandatory_clause_router,
    prefix="/api/v1/mandatory-clauses",
    tags=["Mandatory Clause"],
)
app.include_router(status_router, prefix="/api/v1/status", tags=["Status"])
app.include_router(category_router, prefix="/api/v1/category", tags=["Category"])
app.include_router(roles_router, prefix="/api/v1/roles", tags=["Role"])
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(users_router, prefix="/api/v1/users", tags=["User"])
app.include_router(
    schedule_authority_router,
    prefix="/api/v1/schedule-authority",
    tags=["Schedule Authority"],
)
app.include_router(
    signature_router,
    prefix="/api/v1/signature",
    tags=["Signature"],
)
app.include_router(
    template_router,
    prefix="/api/v1/template",
    tags=["Template"],
)
app.include_router(
    contract_router,
    prefix="/api/v1/contract",
    tags=["Contract"],
)
app.include_router(
    priority_router,
    prefix="/api/v1/priority",
    tags=["Priority"],
)
app.include_router(
    deliverable_router,
    prefix="/api/v1/deliverable",
    tags=["Deliverable"],
)



@app.get("/")
def root():
    return {
        "message": "The SCM API Gateway is running on a single port!",
        "docs": "/docs",
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )

#uvicorn main:app --reload