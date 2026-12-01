from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")

db = client["My_database"]

collection = db["Doctors"]


filter = {}

operation = {"$set" : {"Score" : [1 , 9 , 12 , 90]}}

collection.update_many(filter , operation)
