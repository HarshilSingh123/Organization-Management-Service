from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017")
db = client["master_db"]

org_id = ObjectId("693c6e8e6f03a90efbb783eb")

print("Deleting organization document...")
res1 = db.organizations.delete_one({"_id": org_id})
print("Deleted org count:", res1.deleted_count)

print("Deleting users referring to this org...")
res2 = db.users.delete_many({"organization_id": org_id})
print("Deleted user count:", res2.deleted_count)

tenant_collection = "org_acme"
if tenant_collection in db.list_collection_names():
    print("Dropping tenant collection:", tenant_collection)
    db.drop_collection(tenant_collection)
else:
    print("Tenant collection not found:", tenant_collection)

print("Cleanup complete.")
