a = 2.135853215
print(f"a: {a:.2f}")

text = "Hello, how are you?"

print(text.upper())   # converts every character to uppercase
print(text.lower())   # converts every character to lowercase
print(text.strip())   # Removes leading/trailing spaces
print(text.strip().replace("how","who"))  # Replaces "how" with "who"

print(text.split(","))  # Splits the words with "," and others with not
print(".".join(["2026","06","09"]))
print(text.strip().find("are"))  # Gets us 


# Take a sentance and print only the first 10 characters using slicing
# Reverse your name using slicing
# Use f string to print "Day 2 covers X Topics" (X = a number)
# Take a comma seperated string of 3 city names and split() it into a 