# Create a TO_DO List 
with open("to_do_list.txt", "w") as f:
    subjects = ["DSA", "OOP", "DBMS", "CN", "Python", "Project", "Aptitude"]
    duration = ["2hrs,1hr,30min,30min,1.5hrs,2hrs,1hr"]
    f.write(f"Topics: {subjects}\n")
    f.write(f"Duration: {duration}\n")

# Read the file back and print it's content
with open("to_do_list.txt", "r") as f:
    content = f.read()
    print(f"Reading File:\n {content}")

# Append 2 more lines to the same file (without deleting the first )
with open("to_do_list.txt", "a") as f:
    day = [1,2,3,4,5,6,7]
    f.write(f"Days: {day}\n")

# Read the fle line by line and print each line with a Line number
with open("to_do_list.txt", "r") as f:
    for index,line in enumerate(f):
        print(f"Line{index}: {line.strip()}")