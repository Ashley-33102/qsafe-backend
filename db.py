# db.py
from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client["qsafe"]

profiles = db.profiles

# Helper functions
def create_profile(profile: dict):
    # ensure id exists
    profiles.insert_one(profile)
    return profile

def update_profile(query, update_dict):
    profiles.update_one(query, {"$set": update_dict})
    return profiles.find_one(query)

def append_to_list(query, field, item):
    profiles.update_one(query, {"$push": {field: item}})
    return profiles.find_one(query)

def get_profile(query):
    return profiles.find_one(query)

def find_all():
    return list(profiles.find())