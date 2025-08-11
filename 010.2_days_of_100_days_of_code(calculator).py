from art import logo
print(logo)
def add(first_number, second_number):
    return first_number + second_number
def subtract(first_number, second_number):
    return first_number - second_number
def divide(first_number, second_number):
    return first_number / second_number
def multiply(first_number, second_number):
    return first_number * second_number
def add_with_final_number(final_number, second_number):
    return final_number + second_number
def subtract_with_final_number(final_number, second_number):
    return final_number - second_number
def divide_with_final_number(final_number, second_number):
    return final_number / second_number
def multiply_with_final_number(final_number, second_number):
    return final_number * second_number
should_continue = False
keys = {"+": "add", "-": "subtract", "/": "divide", "*": "multiply"}
while should_continue == False:
    first_number = float(input("Type the first number: "))
    symbol = input("enter the action: ")
    second_number = float(input("Type the second number: "))
    if keys[symbol] == "add":
        final_number = add(first_number, second_number)
        print(f'{first_number} {symbol} {second_number} = {final_number}')
    elif keys[symbol] == "subtract":
        final_number = subtract(first_number, second_number)
        print(f'{first_number} {symbol} {second_number} = {final_number}')
    elif keys[symbol] == "divide":
        final_number = divide(first_number, second_number)
        print(f'{first_number} {symbol} {second_number} = {final_number}')
    else:
        final_number = multiply(first_number, second_number)
        print(f'{first_number} {symbol} {second_number} = {final_number}')
    go_on = input("would you still like to continue counting with the number? ").lower()
    go = False
    while go == False:
        if go_on == "yes":
            symbol = input('enter the symbol: ')
            second_number = float(input("enter the second number: "))
            if keys[symbol] == "add":
                the_final_number = add_with_final_number(final_number, second_number)
                print(f"{final_number} {symbol} {second_number} = {the_final_number}")


            elif keys[symbol] == "subtract":
                the_final_number = subtract_with_final_number(final_number, second_number)
                print(f"{final_number} {symbol} {second_number} = {the_final_number}")


            elif keys[symbol] == "divide":
                the_final_number = divide_with_final_number(final_number, second_number)
                print(f"{final_number} {symbol} {second_number} = {the_final_number}")

            else:
                the_final_number = multiply_with_final_number(final_number, second_number)
                print(f"{final_number} {symbol} {second_number} = {the_final_number}")
            final_number = the_final_number
            go_on = input("would you still like to continue counting with the number? ").lower()
            if go_on == "no":
                go = True



