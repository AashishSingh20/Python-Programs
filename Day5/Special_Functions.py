# lambda -> an unamed function
square = lambda x:x**2
print(square(3))

# map applies a function to every element in the list
numbers = [1,2,3,4,5,6,7,8]
squared = list(map(lambda x:x**2, numbers))
print(f"Squared: {squared}")

# filter keeps only items where the function returns True
evens = list(filter(lambda x:x%2==0, numbers))
print(f"Evens: {evens}")

# Comprehension with condition(filter while building)
students_marks = [56,32,88,39,64]
passing = [m for m in students_marks if m>=40]
print("Passing:",passing)

# Comprehension wth if/else(transfor, not filter)
labels = ["Pass" if m >= 40 else "Fail" for m in students_marks]
print("Labels:", labels)

# Dict comprehension
name_lengths = {name: len(name) for name in ["Aashish","Karan","Nakul","Raj","Om"]}
print("Dict Comprehension: ", name_lengths)

# Dict comprehension with condition
long_names = {name: length for name, length in name_lengths.items() if length>4}
print("Long Names Only: ",long_names)