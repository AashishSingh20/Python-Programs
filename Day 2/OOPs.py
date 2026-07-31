# Defining a Class
class Student:
    def __init__(self,name, course):
        print(f"[Constructor called] Creating student: {name}")
        self.name = name
        self.course = course

    def introduce(self):
        return f"Hi, I am {self.name} learning {self.course}"

    def topic_relevance(self,topic):
        return topic.lower() in self.course.lower()
    
    def __del__(self):
        print(f"[Destructor called] Student object for {self.name} is being destroyed")

# Creating Objects
s1 = Student("Aditya", "Python")
s2 = Student("Rohan", "Machine Learning")

print(s1.introduce())
print(s2.introduce())

print(s1.name, "is learning", s1.course)
print(s2.topic_relevance("python"))



'''   
    *********************************
           Inheritance
    *********************************
'''

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show_details(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(f"{self.name} is studying {self.course}")

student = Student("Aashish",20,"Machine Learning")
student.show_details()
student.study()


class Vehicle:
    def __init__(self,brand,speed):
        self.brand = self.brand
        self.speed = self.speed

    def show_details(self):
        print(f"Brand: {self.brand}, Speed: {self.speed}")

class Car(Vehicle):
    def __init__(self,brand,speed,model,type):
        super.__init__(brand,speed)
        self.model = model
        self.type = type

    def car_info(self):
        print(f"Rahul has bought {self.brand} {self.model} {type} which runs at {self.speed}km/h")

class Bike(Vehicle):
    def __init__(self,brand,speed,model,type):
        super.__init__(brand,speed)
        self.model = model
        self.type = type

    def bike_info(self):
        print(f"Rahul has bought {self.brand} {self.model} {type} which runs at {self.speed}km/h")


car = Car("Audi", "")