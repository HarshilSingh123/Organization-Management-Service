from ..db import get_master_db, get_mongo_client
from bson.objectid import ObjectId
from typing import Optional
from pymongo.errors import DuplicateKeyError

class OrgService:
    def __init__(self):
        self.master = get_master_db()
        # ensure indexes
        self.master.organizations.create_index("organization_name", unique=True)
        self.master.users.create_index("email", unique=True)

    def create_organization(self, organization_name: str, admin_email: str, admin_user_id: ObjectId):
        coll_name = f"org_{organization_name}"
        client = get_mongo_client()
        db = client[self.master.name]
        if coll_name in db.list_collection_names():
            raise DuplicateKeyError("Collection exists")
        db.create_collection(coll_name)
        org_doc = {
            "organization_name": organization_name,
            "collection_name": coll_name,
            "admin_user_id": admin_user_id,
            "created_at": None,
            "status": "active"
        }
        res = self.master.organizations.insert_one(org_doc)
        return self.master.organizations.find_one({"_id": res.inserted_id})

    def get_by_name(self, organization_name: str) -> Optional[dict]:
        return self.master.organizations.find_one({"organization_name": organization_name})

    def delete_organization(self, organization_name: str):
        org = self.get_by_name(organization_name)
        if not org:
            return False
        coll_name = org["collection_name"]
        client = get_mongo_client()
        db = client[self.master.name]
        if coll_name in db.list_collection_names():
            db.drop_collection(coll_name)
        self.master.organizations.delete_one({"_id": org["_id"]})
        # delete users belonging to org
        self.master.users.delete_many({"organization_id": org["_id"]})
        return True

    def rename_organization(self, old_name: str, new_name: str):
        # Validate unique
        if self.get_by_name(new_name):
            raise DuplicateKeyError("New organization name already exists")
        org = self.get_by_name(old_name)
        if not org:
            return None
        old_coll = org["collection_name"]
        new_coll = f"org_{new_name}"
        client = get_mongo_client()
        db = client[self.master.name]
        # create new collection and copy
        db.create_collection(new_coll)
        if old_coll in db.list_collection_names():
            # copy documents in batches
            for doc in db[old_coll].find({}):
                new_doc = doc.copy()
                new_doc.pop('_id', None)
                db[new_coll].insert_one(new_doc)
            db.drop_collection(old_coll)
        self.master.organizations.update_one({"_id": org["_id"]}, {"$set": {"organization_name": new_name, "collection_name": new_coll}})
        return self.get_by_name(new_name)
