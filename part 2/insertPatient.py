from bson import ObjectId
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["My_database"]
Patients = db["Patients"]
Doctors = db["Doctors"]




# name = input("enter the patient's name: ")
# age = input("enter the patient's age: ")
# assigned_doctor = input("enter the assigned doctor's ID: ")
#
#
# patient1 = {
#     "name": name,
#     "age": int(age),
#     "assigned doctor" : ObjectId(assigned_doctor),
# }






# doc = Patients.insert_one(patient1)
#
# print("created new patient at " + str(doc.inserted_id))



#-------------------------------------------------------



pipeline = [
    {
        "$lookup" :{
            "from" : "Patients",
            "localField" : "_id",
            "foreignField" : "assigned_doctor",
            "as" : "patients"
        }
    }
]


result = list(db.Doctors.aggregate(pipeline))
for i in result:
    print(i)



