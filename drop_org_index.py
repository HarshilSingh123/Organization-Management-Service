from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")
db = c["master_db"]

try:
    db.organizations.drop_index("organization_name_1")
    print("Dropped organization_name_1")
except Exception as e:
    print("Error:", e)
