class Student:
    def __init__(self,name="Ajay",age=20):
        self.name=name
        self.age=age
    def __init__(self):
        self.name="Deepak"
        self.age=18

obj=Student("Deepak",19)
print(obj.age)
