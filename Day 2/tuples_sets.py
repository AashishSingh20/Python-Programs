point = (10,20)
coordinates = (1,2,3,4)

print(point[0], point[1])
print(f"Length: {len(coordinates)}")

# Tuples are immutable
try:
    point[0] = 90
except Exception as e:
    print("Error: ",e)

# Tuple packing and unpacking
x,y = point
print(f"x: {x}, y: {y}")

''' ******************************** 
                SETS 
    ********************************
'''
# Perform Union, Intersection and difference on the given set
student_ids = {10,20,30,30,40,50}
print(student_ids)

batch_a = {"Rahul", "Karan", "Manish"}
batch_b = {"Kshitij", "Varun", "Rahul"}

print(f"Union of all students: {batch_a | batch_b}")
print(f"Intersection of all students: {batch_a & batch_b}")
print(f"Difference (only in batch_a): {batch_a - batch_b}")

# Print unique values from the list 
list = [1,4,2,2,6,6,7]
unique_val = set(list)
print(f"Unique Values: {unique_val}")