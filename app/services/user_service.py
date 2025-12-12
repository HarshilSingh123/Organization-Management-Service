from ..db import get_master_db
from ..core.security import hash_password, verify_password
from bson.objectid import ObjectId

class UserService:
    def __init__(self):
        self.master = get_master_db()

    def create_admin(self, email: str, password: str, organization_id: ObjectId):
        pwd_hash = hash_password(password)
        user = {
            "email": email,
            "password_hash": pwd_hash,
            "organization_id": organization_id,
            "roles": ["admin"]
        }
        res = self.master.users.insert_one(user)
        return self.master.users.find_one({"_id": res.inserted_id})

    def authenticate_admin(self, email: str, password: str):
        user = self.master.users.find_one({"email": email})
        if not user:
            return None
        if verify_password(password, user["password_hash"]):
            return user
        return None

    def update_admin(self, user_id, email=None, password=None):
        update = {}
        if email:
            update["email"] = email
        if password:
            update["password_hash"] = hash_password(password)
        if update:
            self.master.users.update_one({"_id": user_id}, {"$set": update})
            return self.master.users.find_one({"_id": user_id})
        return self.master.users.find_one({"_id": user_id})
