print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

total_to_pay = (bill / people) * (1 + tip / 100)
print(f'each of you has to pay {round(total_to_pay, 2)}')



