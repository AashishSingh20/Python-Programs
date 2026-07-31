# Take input from user and check if it's pos, neg or 0

num = int(input("Enter a Number: "))
if(num > 0):
    print(f"{num} is positive")
elif(num < 0):
    print(f"{num} is negative")
else:
    print("Number is Zero")


# Print Square of every number from 1 to 10

for i in range(1,11):
    print(f"{i}^(2) : {i**2}")

# Print from 10 to 1 using while loop then print "blast off"

num = 10
while(num != 0):
    print(num)
    num -= 1
print("Blast Off")

# Calculate simple Interest
def SI(principal, rate, time):
    return ((principal*rate*time)/100)

print(SI(10000,0.18,5))

''' Print a Certificate style Header using string repetition:
    ***************************
            CERTIFICATE
    ***************************
'''

