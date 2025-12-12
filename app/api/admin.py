from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.user_service import UserService
from ..core import security

router = APIRouter()
user_service = UserService()

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/login")
def admin_login(req: LoginRequest):
    user = user_service.authenticate_admin(req.email, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # create JWT with admin id and org id
    token = security.create_access_token(subject=str(user["_id"]), data={"org_id": str(user["organization_id"]), "email": user["email"], "roles": user.get("roles", [])})
    return {"access_token": token, "token_type": "bearer"}
