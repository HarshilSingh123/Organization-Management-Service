from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")
db = c["master_db"]

print("Indexes on organizations:")
print(list(db.organizations.list_indexes()))
