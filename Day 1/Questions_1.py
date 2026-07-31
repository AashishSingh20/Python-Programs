# Find if the number is eve or odd
def even_odd(num):
    if(num%2 == 0):
        print(f"{num} is an even number")
    else:
        print(f"{num} is an odd number")

num = int(input("Enter a Number: "))
even_odd(num)

# Print table of any given number
number = int(input("Enter number you want table of: "))

for i in range(1,11):
    ans = number*i
    print(f"{number} X {i} = {ans}")

# Print number from 10 to 1
num = 10
while(num != 0):
    print(num)
    num -= 1

