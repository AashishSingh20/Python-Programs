# 1. Create a class Car with attributes brand and model, and a method display_info() that prints "This is a <brand> <model>"

class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

car1 = Car("BMW","M5")
car2 = Car("RR","Phantom")

car1.display_info()
car2.display_info()

# 2. Add a method to the Student class above: add_marks(self, marks) that stores a list of marks, and get_average(self) that returns the average

class Student:
    def __init__(self,name):
        print(f"[Constructor called] Creating student: {name}")
        self.name = name
        self.marks = []  # Initializes an empty list to store marks

    def add_marks(self,marks):
        if isinstance(marks,list):
            self.marks.extend(marks)   # Adds multiple marks if a list is passed
        else:
            self.marks.append(marks)   # Adds a single mark

    def get_average(self):
        if not self.marks:   # Prevents crash if the student has no marks yet
            return 0
        return sum(self.marks) / len(self.marks)


student1 = Student("Karan")
student1.add_marks([56,78,94])  # Adds several values at once
student1.add_marks(99)   # Adds a single value

print(f"Marks: {student1.marks}")
print(f"Average: {student1.get_average()}")

# 3. Add a __del__ destructor to your Car class that prints  "<brand> <model> object destroyed"
class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

    def __del__ (self):
        print(f"[Destructor Called] Car Object is being Destroyed for {self.brand},{self.model} is being destroyed")

car1 = Car("BMW","M5")
car2 = Car("RR","Phantom")

car1.display_info()
car2.display_info()

# 4. Create a class Laptop with a private attribute __price, and getter/setter methods to read and update it safely

class Laptop:
    def __init__(self,name,price):
        self.name = name
        self.__price = price  # Private member

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if(new_price > 0):
            self.__price = new_price
        else:
            print("New Price is not Valid!")

laptop = Laptop("Lenovo",60000)
print("Old Price: ",laptop.get_price())

laptop.set_price(70000)
print("Updated Price: ", laptop.get_price())