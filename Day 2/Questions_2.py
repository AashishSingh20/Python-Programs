# Create a list of 5 college subjects, print them using a for loop
subjects = ["Maths", "English", "Python", "Science", "History"]

for subject in subjects:
    print(f"Subject: {subject}")

# Add a new subject, remove one, then print the update list
subjects.insert(2,"DSA")
print(subjects)

# Sort a list of exam scores in descending order
scores = [10,30,61,12,90]
scores.sort(reverse = True)
print(scores)

# Use List Comprehension to create a list of even numbers from 1 to 10
even_numbers = [num for num in range(0,10) if num%2 == 0]
print(even_numbers)