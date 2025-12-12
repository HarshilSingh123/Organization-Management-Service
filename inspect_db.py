from pymongo import MongoClient
import json

client = MongoClient('mongodb://localhost:27017')
db = client['master_db']

print('--- organizations (count) ---')
orgs = list(db.organizations.find({}, {'_id':1,'organization_name':1,'status':1}))
print(len(orgs))
for o in orgs:
    o['_id'] = str(o['_id'])
print(json.dumps(orgs, indent=2))

print('\n--- users (count) ---')
users = list(db.users.find({}, {'_id':1,'email':1,'organization_id':1}))
print(len(users))
for u in users:
    u['_id'] = str(u['_id'])
    if 'organization_id' in u and u['organization_id'] is not None:
        u['organization_id'] = str(u['organization_id'])
print(json.dumps(users, indent=2))
