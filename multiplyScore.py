from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")

db = client["My_database"]

collection = db["Doctors"]

docs = collection.find({})

for doc in docs:
    scorels = doc.get("Score")
    for index, value in enumerate(scorels):
       scorels[index] = value * 20
    collection.update_one({"_id" : doc.get("_id")} , {"$set" : {"Score" : scorels}})


#for (int i = 0 , i < 10 , i++)