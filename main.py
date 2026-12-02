from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["My_database"]

class doctor:
    def __init__(self , name : str, age : int , speciality : str):
        self.name = name
        self.age = age
        self.speciality = speciality

class patient:
    def __init__(self , name : str , age : int , assigned_doctor : list = None):
        self.name = name
        self.age = age
        self.assigned_doctor = assigned_doctor


def createAndInsert(collection_name : str , item : doctor | patient):


    doc = vars(item).copy() #vars turns class to dictionary/json , copy is so that id doesnt mutate the class


    collection = db[collection_name]

    #automatically creates the collection specified b4
    document = collection.insert_one(doc)

    return "created new doctor at " + str(document.inserted_id)

def deletedoc(collection_name : str ,query):
    collection = db[collection_name]
    collection.find_one_and_delete(query)



def updateDoc(collection_name : str, filter = {} , operation = {}):
    collection = db[collection_name]
    collection.update_many(filter, operation)

def updateScore(collection_name : str):
    collection = db[collection_name]

    filter1 = {"_id": "1"}
    filter2 = {"_id": {"$ne": "1"}}

    doc1 = collection.find_one(filter1)
    doc2_ls = collection.find(filter2)

    ls: list = doc1.get("Score")
    ls.insert(3, 5)
    collection.update_one(filter1, {"$set": {"Score": ls}})

    collection.update_many(filter2, {"$push":
                                         {"Score":
                                              {"$each": 6,
                                               "$position": 4
                                               }
                                          }
                                     }
                           )


def multiplyScore(collection_name : str , factor : int):
    collection = db[collection_name]

    docs = collection.find({})

    for doc in docs:
        scorels = doc.get("Score")
        for index, value in enumerate(scorels):
            scorels[index] = value * factor
        collection.update_one({"_id": doc.get("_id")}, {"$set": {"Score": scorels}})

    #OR
#     collection.update_many(
#     {"Score":{"$exists":True}},
#     {"$mul":{"Score.$[]":20}}
# )

def insert_related_patient(collection_name : str , pat : patient):
    collection = db[collection_name]

    document = vars(pat).copy()


    doc = collection.insert_one(document)

    print("created new patient at " + str(doc.inserted_id))


def aggregate():
    pipeline = [
        {
            "$lookup": {
                "from": "Patients",
                "localField": "_id",
                "foreignField": "assigned_doctor",
                "as": "patients"
            }
        }
    ]

    result = list(db.Doctors.aggregate(pipeline))
    for i in result:
        print(i)


#part 1
#1-------------
# createAndInsert("Doctors" , doctor("ahmed" , 30 , "neurology"))
# createAndInsert("Doctors" , doctor("mohamed" , 32 , "psychology"))
# createAndInsert("Doctors" , doctor("adham" , 40 , "physiology"))
# createAndInsert("Patients" , patient("walid" , 15))
# createAndInsert("Patients" , patient("yousef" , 20))
# createAndInsert("Patients" , patient("hassan" , 21))
#2-------------
# deletedoc("Doctors" ,{"speciality" : "neurology"})
#3-------------
# updateDoc("Doctors" , operation={"$set" : {"Score" : [1 , 9 , 12 , 90]}})
#4-------------
# updateScore("Doctors")
#5-------------
# multiplyScore("Doctors" , 20)
#part 2

#1----------
# insert_related_patient("Patients" , patient("karim" , 20 , ObjectId("6b0f11cb37c19b66b736787c")))

#OR

# createAndInsert("Patients" , patient("safwat" , 20 , ObjectId("6b0f11cb37c19b66b736787c")))

#2-----------

# aggregate()


