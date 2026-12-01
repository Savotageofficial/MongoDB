class doctor:
    def __init__(self , name , age , speciality):
        self.name = name
        self.age = age
        self.speciality = speciality

doc = doctor("ahmed" , 30 , "neurology")

print(vars(doc))