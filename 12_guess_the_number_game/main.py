from art import logo
import random


def easy_mode():
    global random_number
    attempts = 10
    for i in range(10):
        print(f"You have {attempts} attempts to guess the number.")
        guess_number = int(input("Take a guess: "))
        if guess_number == random_number:
            print(f"You got it!The number was {guess_number}")
            break
        elif guess_number > random_number:
            print("Too high")
            attempts -= 1
        else:
            print("Too low")
            attempts -= 1
    if attempts == 0:
        print(f'You lost!The number was {random_number}')

def hard_mode():
    global random_number
    attempts = 5
    for i in range(5):
        print(f'You have {attempts} attempts to guess the number')
        guess_number = int(input("Take a guess: "))
        if guess_number == random_number:
            print(f'You got it!The number was {random_number}')
            break
        elif guess_number > random_number:
            print('Too high')
            attempts -= 1
        else:
            print('Too low')
            attempts -= 1
    if attempts == 0:
        print(f'You lost the number was {random_number}')

print(logo)
print('Welcome to the Number Guessing Game!')
print("I'm thinking of a number between 1 and 100.")
level = input("Choose a difficulty. Type 'easy' or 'hard':")
random_number = random.randint(1,100)
if level == 'easy':
    easy_mode()
else:
    hard_mode()
