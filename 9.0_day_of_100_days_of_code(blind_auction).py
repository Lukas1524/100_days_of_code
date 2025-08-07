from art import logo
print(logo)
print("Welcome to the blind auction program")
silent_auction_dictionary = {}
should_continue = False
while should_continue == False:
    name = input("Tell me your name: ")
    money = int(input("How much money are you gonna give: "))
    silent_auction_dictionary[name] = money
    go_on = input("Are there any other volunteers? ").lower()
    if go_on == "no":
        should_continue = True
    else:
        print("\n" * 20)
current_name = ""
current_money = 0
for key in silent_auction_dictionary:
    if silent_auction_dictionary[key] > current_money:
        current_money = silent_auction_dictionary[key]
        current_name += key
print(f"The winner is {current_name} with {current_money}$")
