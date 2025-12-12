from fastapi import APIRouter, HTTPException, Depends, Header
from pydantic import BaseModel, Field
from ..services.org_service import OrgService
from ..services.user_service import UserService
from ..core import security
from bson.objectid import ObjectId

router = APIRouter()
org_service = OrgService()
user_service = UserService()

class CreateOrgRequest(BaseModel):
    organization_name: str = Field(..., min_length=1)
    email: str
    password: str

@router.post("/create")
def create_org(req: CreateOrgRequest):
    # normalize organization name
    org_name = req.organization_name.strip().lower()
    if org_service.get_by_name(org_name):
        raise HTTPException(status_code=400, detail="Organization already exists")
    # create placeholder org_doc to get id for user-> we'll create org after user insertion
    tmp = {"organization_name": org_name, "collection_name": f"org_{org_name}", "status":"creating"}
    tmp_id = org_service.master.organizations.insert_one(tmp).inserted_id
    user = user_service.create_admin(req.email, req.password, tmp_id)
    # now create collection and finalize org doc
    org = org_service.create_organization(org_name, req.email, user["_id"])
    # update created_at
    org_service.master.organizations.update_one({"_id": org["_id"]}, {"$set": {"created_at": __import__('datetime').datetime.utcnow()}})
    org = org_service.get_by_name(org_name)
    # return metadata
    return {
        "organization_name": org["organization_name"],
        "collection_name": org["collection_name"],
        "admin": {"id": str(user['_id']), "email": user['email']}
    }

@router.get("/get")
def get_org(organization_name: str):
    org = org_service.get_by_name(organization_name.strip().lower())
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return {
        "organization_name": org["organization_name"],
        "collection_name": org["collection_name"],
        "status": org.get("status", "active")
    }

class UpdateOrgRequest(BaseModel):
    organization_name: str
    new_organization_name: str = None
    email: str = None
    password: str = None

@router.put("/update")
def update_org(req: UpdateOrgRequest):
    org_name = req.organization_name.strip().lower()
    org = org_service.get_by_name(org_name)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    # handle rename
    if req.new_organization_name:
        new_name = req.new_organization_name.strip().lower()
        try:
            updated = org_service.rename_organization(org_name, new_name)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
        org = updated
    # handle admin update
    if req.email or req.password:
        user_id = org.get("admin_user_id")
        user_service.update_admin(user_id, email=req.email, password=req.password)
    org = org_service.get_by_name(req.new_organization_name.strip().lower() if req.new_organization_name else org_name)
    return {"organization_name": org["organization_name"], "collection_name": org["collection_name"]}

class DeleteOrgRequest(BaseModel):
    organization_name: str

def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization")
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Invalid auth scheme")
    try:
        payload = security.decode_token(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload

@router.delete("/delete")
def delete_org(req: DeleteOrgRequest, token_payload: dict = Depends(get_current_user)):
    org_name = req.organization_name.strip().lower()
    org = org_service.get_by_name(org_name)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    # ensure token org matches
    token_org_id = token_payload.get("org_id")
    if token_org_id is None or str(token_org_id) != str(org["_id"]):
        raise HTTPException(status_code=403, detail="Not authorized to delete this organization")
    ok = org_service.delete_organization(org_name)
    if not ok:
        raise HTTPException(status_code=500, detail="Deletion failed")
    return {"detail": "Organization deleted"}
