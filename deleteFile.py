from pymongo import MongoClient



client = MongoClient("mongodb://localhost:27017/")

db = client["My_database"]

collection = db["Doctors"]



collection.find_one_and_delete({"speciality" : "neurology"})