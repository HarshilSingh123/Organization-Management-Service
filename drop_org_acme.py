from pymongo import MongoClient
c = MongoClient('mongodb://localhost:27017')
db = c['master_db']
target = 'org_acme'
if target in db.list_collection_names():
    db.drop_collection(target)
    print('Dropped collection:', target)
else:
    print('Collection not found:', target)
