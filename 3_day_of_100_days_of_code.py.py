print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction = input('You are at a cross road.Where do you want to go? Type "left" or "right" ')
if direction == 'right' or direction == 'Right':
    print('You fell into a hole! Game over!')
    user_choice = 'nothing'
    door = 'nothing'
else:
    user_choice = input('You came to a lake.There is an island in the middle of the lake.Type "wait" to wait for a boat.Type "swim" to swim across')

if user_choice == 'swim' or user_choice == 'Swim':
    print('A crocodile killed you! Game over!')
    door = 'nothing'
else:
    door = input('You arrive at the island unharmed.There is a house with 3 doors.One red one yellow and one blue.Which colour do you choose?')

if door == 'yellow' or door == 'Yellow':
    print('You win')
elif door == 'red' or door == 'Red' or door == 'Blue' or door == 'blue':
    print('A soldier killed you! Game over!')


