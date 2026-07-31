# Write a funtion that takes two numbers and divides them using try except to handle ZeroDivisonError
def divide(a,b):
    try:
        ans = a/b
        print(f"{a} / {b} == {ans}")
    except ZeroDivisionError as e:
        print("Divison by Zero is not possible.")

num1 = int(input("Enter 1st number:"))
num2 = int(input("Enter 2nd number:"))
divide(num1,num2)

# Try accessing index 10 to a 3-item list inside a try/except block and print a friendly message on IndexError 
def find_index(list):
    try:
        print(list[10])
    except IndexError as e:
        print("Index out of bounds idiot")

list = [1,2,3]
find_index(list)

