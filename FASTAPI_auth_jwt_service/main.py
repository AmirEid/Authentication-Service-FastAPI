from fastapi import FastAPI
from .core.connection import create_db_and_tables
import uvicorn
from .api.routers.account_control import router as account_control_router
from .api.routers.register import router as register_router
from .api.routers.login import router as login_router
from .core.config import app_config
from .core import settings

app = FastAPI(**app_config)
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(login_router, prefix="/auth", tags=["auth"])
app.include_router(register_router, prefix="/register", tags=["register"])
app.include_router(account_control_router, prefix="/account", tags=["account"])

if __name__ == "__main__":
    uvicorn.run("FASTAPI_auth_jwt_service.main:app", host="127.0.0.1", port=9000, reload=True)