import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
MASTER_DB = os.getenv('MASTER_DB', 'master_db')

_client = MongoClient(MONGO_URI)
master_db = _client[MASTER_DB]

def get_master_db():
    return master_db

def get_mongo_client():
    return _client
