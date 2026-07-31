student = {
    "name": "Karan",
    "course": "Python",
    "marks": {88,90,85}
}

print(student["name"])
print(student.get("course"))
print(student.get("marks"))

for key in student:
    print("Key: ", key)

print(f"All Keys: {list(student.keys())}")
print(f"All Keys: {list(student.values())}")

# Nested Structure, Dictionary inside a list
