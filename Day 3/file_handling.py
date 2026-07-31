# Writing to a File
with open("test.txt", "w") as f:
    f.write("Python\n")
    f.write("Topics: Data Structure, OOP, File Handling\n")

print("File Written Successfully")

# Reading from a file
with open("test.txt", "r") as f:
    content = f.read()
    print(f"File Content:\n {content}")

# Reading Line by line
with open("test.txt", "r") as f:
    for line in f:
        print("Line:", line.strip())

# Appending to a file >> Just adds new things to the end, doesn't overwrite
with open("test.txt", "a") as f:
    f.write("Student: Aashish \n")

with open("test.txt", "r") as f:
    content = f.read()
    print(f"After Appending:\n {content}")

# Handling missing values safely
try:
    with open("missing_file.txt", "r") as f:
        content = f.read()
        print(f"File Content:\n {content}")
except FileNotFoundError:
    print("File Not found, create it")

