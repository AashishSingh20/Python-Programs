# Return whether the number is prime or not
def isPrime(num):
    if(num < 2):
        return False
    for i in range (2,int(num/2)+1):
        if(num%i == 0):
            return False
    return True

num = int(input("Enter a Number: "))
if(isPrime(num)):
    print(f"{num} is a Prime Number")
else:
    print(f"{num} is a composite Number")