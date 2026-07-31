def greet(name, greeting = "Hello"):
    return f"{greeting} {name}"

name = input("Enter your Name: ")
print(greet(name,"Hi"))


# Call one function from another function
def add(a,b):
    return a+b

def multiply(a,b):
    return a*b

def total(price, quantity, tax_rate):
    subtotal = multiply(price,quantity)
    tax = multiply(subtotal,tax_rate)
    return add(subtotal,tax)

total_rate = total(price = 2000, quantity = 5, tax_rate = 0.18)
print(total_rate)