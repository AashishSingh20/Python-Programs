# Create a tuple with your (latitude, longitude) and unpack it into two variables
coordinates = ("48.8584° N", "2.2945° E")
latitude,longitude = coordinates
print(f"Lattitude: {latitude}, Longitude: {longitude}")

# Set of 5 Fruits, then add 2 more and remove 1
fruits = {"Mango", "Kiwi", "Banana", "Orange", "Pinneapple"}
print(fruits)

fruits.add("Apple")
fruits.add("Papaya")
print(fruits)

fruits.remove("Kiwi")
print(fruits)

# Two Sets of students who attended Day 1 and Day 2, find who attended BOTH days
Day_1_students = {"Ankit", "Raj", "Ankush", "Rahul", "Vicky", "Karan"}
Day_2_Students = {"Rahul", "Karan", "Nakul", "Charan", "Raju", "Lalit"}

print(f"Students present on both days: {Day_1_students & Day_2_Students}")

# Remove duplicates from this list using a set : [10,20,20,30,10,40]
list = [10,20,20,30,10,40]
unique_val = set(list)
print(f"Unique Values: {unique_val}")