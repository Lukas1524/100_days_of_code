from menu import menu,resources
not_enough_money = False
not_enough_resources = False
can_not_make_latte = False
can_not_make_cappuccino = False
can_not_make_espresso = False
def count_money(money):
    print('Please insert coins')
    quarters = int(input('how many quarters? '))
    money += quarters * 0.25
    dimes = int(input('how many dimes? '))
    money += dimes * 0.10
    nickles = int(input('how many nickles? '))
    money += nickles * 0.05
    pennies = int(input('how many pennies? '))
    money += pennies * 0.01
    return money
def pay(money):
    to_pay = menu[drink]['cost']
    if money >= to_pay:
        to_give_back = money - to_pay
        to_give_back = round(to_give_back, 2)
        print(f'Here is ${to_give_back} in change')
        print('Enjoy your coffee')
        return False
    else:
        print("Sorry,you didn't insert enough coins.Money refunded.")
        return True



water_left = 3000
milk_left = 2000
coffee_left = 1000
while not_enough_resources == False:
    if can_not_make_latte == True and can_not_make_espresso == True and can_not_make_cappuccino == True:
        not_enough_resources = True
    drink = input('What would you like? (espresso/latte/cappuccino): ').lower()
    not_enough_money = False
    if drink == 'report':
        print(f"water: {water_left}ml")
        print(f"milk: {milk_left}ml")
        print(f"coffee: {coffee_left}g")
        drink = input('What would you like? (espresso/latte/cappuccino): ').lower()
        while drink != 'latte' and  drink != 'cappuccino' and drink != 'espresso':
            print('Please only enter (espresso/latte/cappuccino)!')
            drink = input('What would you like? (espresso/latte/cappuccino): ').lower()
    if drink == 'off':
        break
    if drink == 'espresso':
        if water_left >= 50 and coffee_left >= 18:
            water_left = water_left - menu[drink]['ingredients']['water']
            coffee_left = coffee_left - menu[drink]['ingredients']['coffee']
            money = count_money(0)
            payment = pay(money)
            if payment == True:
                water_left = water_left + menu[drink]['ingredients']['water']
                coffee_left = coffee_left + menu[drink]['ingredients']['coffee']
        else:
            print('Sorry,there are not enough ingredients to make your espresso')
            can_not_make_espresso = True
    if drink == 'cappuccino':
        if water_left >= 250 and milk_left >= 100 and coffee_left >=  24:
            water_left = water_left - menu[drink]['ingredients']['water']
            milk_left = milk_left - menu[drink]['ingredients']['milk']
            coffee_left = coffee_left - menu[drink]['ingredients']['coffee']
            money = count_money(0)
            payment = pay(money)
            if payment == True:
                water_left = water_left + menu[drink]['ingredients']['water']
                milk_left = milk_left + menu[drink]['ingredients']['milk']
                coffee_left = coffee_left + menu[drink]['ingredients']['coffee']
        else:
            print('Sorry,there are not enough ingredients to make your cappuccino')
            can_not_make_cappuccino = True
    elif drink == 'latte':
        if water_left >= 200 and milk_left >= 150 and coffee_left >=  24:
            water_left = water_left - menu[drink]['ingredients']['water']
            milk_left = milk_left - menu[drink]['ingredients']['milk']
            coffee_left = coffee_left - menu[drink]['ingredients']['coffee']
            money = count_money(0)
            payment = pay(money)
            if payment == True:
                water_left = water_left + menu[drink]['ingredients']['water']
                milk_left = milk_left + menu[drink]['ingredients']['milk']
                coffee_left = coffee_left + menu[drink]['ingredients']['coffee']
        else:
            print('Sorry,there are not enough ingredients to make your latte')
            can_not_make_latte = True
    elif drink != 'cappuccino' and drink != 'latte' and drink != 'espresso':
        print('Sorry, you typed an invalid coffee')



if drink == 'off':
    print('The machine is off')
elif not_enough_resources == True:
    print('There are not enough resources you are not able to make any coffee')


