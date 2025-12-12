from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017")
db = client["master_db"]

# DELETE USER
user_id = ObjectId("693c70c0c15106c61a5a89b9")
res = db.users.delete_one({"_id": user_id})
print("Deleted users:", res.deleted_count)

# DELETE TENANT COLLECTION
tenant = "org_acme"
if tenant in db.list_collection_names():
    db.drop_collection(tenant)
    print("Dropped tenant collection:", tenant)
else:
    print("Tenant collection not found:", tenant)

print("Cleanup complete.")
