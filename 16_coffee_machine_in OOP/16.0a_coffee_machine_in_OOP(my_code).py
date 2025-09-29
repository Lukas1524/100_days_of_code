from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
menu = Menu()
make_coffee = CoffeeMaker()
money = MoneyMachine()
options = menu.get_items()
while 5 > 3:
    drink = input(f'What drink would you like to get {options}? ').lower()
    if drink == 'report':
        make_coffee.report()
        money.report()
        drink = input(f'What drink would you like to get {options}? ').lower()
    drink = menu.find_drink(drink)
    can_make = make_coffee.is_resource_sufficient(drink)
    if can_make == True:
        payment = money.make_payment(drink.cost)
        if payment:
            make_coffee.make_coffee(drink)












