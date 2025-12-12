from fastapi import FastAPI
from .api.org import router as org_router
from .api.admin import router as admin_router

app = FastAPI(title="Organization Management Service")

app.include_router(org_router, prefix="/org", tags=["org"])
app.include_router(admin_router, prefix="/admin", tags=["admin"])

@app.get('/')
def root():
    return {"message": "Organization Management Service - Wedding Company"}
