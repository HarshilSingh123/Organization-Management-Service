from pymongo import MongoClient
client = MongoClient('mongodb://localhost:27017')
db = client['master_db']

print("Before cleanup, count:", db.organizations.count_documents({}))
print("Deleting organizations with status == 'creating' ...")
res = db.organizations.delete_many({"status": "creating"})
print("Deleted count:", res.deleted_count)
print("After cleanup, count:", db.organizations.count_documents({}))
