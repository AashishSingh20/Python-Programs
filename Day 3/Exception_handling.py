# Handling multiple exceptions in one block

try:
    numbers = [1,2,3]
    print(numbers[4])
except (KeyError,IndexError) as e:
    print("Key/Index Problem: ",e)

# try/ except/ else/ finally 

def divide(a,b):
    try:
        result = a/b
    except ZeroDivisionError:
        print("Number cannot be divided by 0\n")
    else:
        print(f"{a} / {b} = {int(result)}")
    finally:
        print("Division attempt finished.\n")

divide(10,5)
divide(10,0)

# Catching any exception 
try:
    data = {"name":"Aashish"}
    print(data["age"])
except Exception as e:
    print(f"Something is wrong: {type(e).__name__} -> {e}")

# raise >> manualy triggering an exception
def set_age(age):
    if age<0:
        raise ValueError("Age Cannot be Negative!")
    print(f"Age set to: {age}")

try:
    set_age(10)
    set_age(-2)
except ValueError as e:
    print(e)


# Custom Exceptions
class InsufficientBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self,amount):
        if amount > self.balance:
            raise InsufficientBalanceError(f"Cannot Withdraw {amount}, Available balance: {self.balance}")

        self.balance -= amount
        print(f"Withdraw {amount}, New Balance: {self.balance}")

account = BankAccount("Aashish",500)
try:
    account.withdraw(200)
    account.withdraw(1000)
except InsufficientBalanceError as e:
    print(f"Custom Exception caught:",e)