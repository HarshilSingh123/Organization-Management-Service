from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
db = client["master_db"]

if "organizations" in db.list_collection_names():
    db.drop_collection("organizations")
    print("Dropped organizations collection.")
else:
    print("organizations collection not found.")
