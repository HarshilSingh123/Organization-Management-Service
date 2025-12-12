from pymongo import MongoClient
c = MongoClient('mongodb://localhost:27017')
db = c['master_db']
print('Collections in master_db:')
for name in db.list_collection_names():
    print('- ', name)
