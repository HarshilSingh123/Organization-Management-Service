from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
db = client["master_db"]

coll = db["organizations"]

# recreate unique index
coll.create_index("organization_name", unique=True)

print("organizations collection recreated with unique index.")
