def add(n1, n2):
    return n1 + n2

def subtract(n1,n2):
    return n1 - n2

def divide(n1, n2):
    return n1 / n2

def multiply(n1, n2):
    return n1 * n2
keys = {"+": "add","-":"subtract","/":"divide","*":"multiply"}
first_number = float(input("Type the first number: "))
symbol = input("enter the action: ")
second_number = float(input("Type the second number: "))
if keys[symbol] == "add":
    print(add(first_number,second_number))
elif keys[symbol] == "subtract":
    print(subtract(first_number,second_number))
elif keys[symbol] == "divide":
    print(divide(first_number,second_number))
else:
    print(multiply(first_number,second_number))
