rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random
choice = input('what do you choose? Type 0 for rock ,1 for paper and 2 for scissors ')
computer = ['rock','paper','scissors']
computer_choice = random.choice(computer)
if choice == '2':
    if computer_choice == 'scissors':
        print('It is a draw')
    elif computer_choice == 'paper':
        print('The computer chose paper.You won!')
    else:
        print('the computer chose rock.You loose.')
if choice == '1':
    if computer_choice == 'paper':
        print('It is a draw')
    elif computer_choice == 'rock':
        print('The computer chose rock.You won!')
    else:
        print('the computer chose scissors.You loose.')
if choice == '0':
    if computer_choice == 'rock':
        print('It is a draw')
    elif computer_choice == 'scissors':
        print('The computer chose scissors.You won!')
    else:
        print('the computer chose paper.You loose.')
