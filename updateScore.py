from typing import List

from bson import ObjectId
from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")

db = client["My_database"]

collection = db["Doctors"]



filter1 = {"_id" : "1"}
filter2 = {"_id" : {"$ne" : "1"}}


doc1 = collection.find_one(filter1)
doc2 = collection.find_one(filter2)


ls: List = doc1.get("Score")
ls.insert(3, 5)
collection.update_one(filter, {"$set": {"Score": ls}})


filter = {"_id" : {"$ne" : "1"}}

docs = collection.find(filter)

for i in docs:
    id = i.get("_id")
    ls : List = i.get("Score")
    ls.insert(4 , 6)
    collection.update_one({"_id" : id} , {"$set" : {"Score" : ls}})





    # filter = {"_id": ObjectId('6af7c80849cc7b23f5d1cde1')}
    #
    # doc1 = collection.find_one(filter)
    # ls : List = doc1["Score"]
    # ls.insert(3 , 5)
    # collection.update_one(filter , {"$set" : {"Score" : ls}})


# operation = {"$set" : {"Score" : [1 , 9 , 12 , 90]}}
#
# collection.update_many(filter , operation)
