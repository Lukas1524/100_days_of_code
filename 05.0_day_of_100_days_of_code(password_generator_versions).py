import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator!')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

choice1 = random.sample(letters,nr_letters)
choice2 = random.sample(symbols,nr_symbols)
choice3 = random.sample(numbers,nr_numbers)
password = choice1 + choice2 + choice3
final_password = ''.join(password)
print(final_password)

#hard way of doing it
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

choice1 = random.sample(letters,nr_letters)
choice2 = random.sample(symbols,nr_symbols)
choice3 = random.sample(numbers,nr_numbers)
password = choice1 + choice2 + choice3
random.shuffle(password)
final_password = ''.join(password)
print(final_password )

#trying code with for loop
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

password = ''
for i in range(nr_letters):
    password += random.choice(letters)

for i in range(nr_symbols):
    password += random.choice(symbols)

for i in range(nr_numbers):
    password += random.choice(numbers)
print(password)



#My own practise
print('My own practise')
names =['jo','Lu','bong','dary','bloody','Hell','bony','abda']
names1 = ['hoj','gul','rul','rej','eye','gald','bold','stir']
names2 = ['hola','gdula','ruzl','rejold','eyegolg','-gald','soebold','kinstir']
answer = int(input('tell me how many names should I create'))
for i in range(answer):
    choice = random.choice(names)
    choice1 = random.choice(names1)
    choice2 = random.choice(names2)
    final_name = choice + choice1 + choice2
    print(final_name)

#trying easy version again
import random
print('trying easy version again')
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

password = ''
for i in range(nr_letters):
    letter = random.choice(letters)
    password = password + letter
for i in range(nr_symbols):
    letter = random.choice(symbols)
    password = password + letter
for i in range(nr_numbers):
    letter = random.choice(numbers)
    password = password + letter
print(password)

#trying the hard version again
import random
print('trying hard version again')
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

letter1 = ''
symbol1 = ''
number1 = ''
for i in range(nr_letters):
    letter2 = random.choice(letters)
    letter1 = letter1 + letter2
print(letter1)



for i in range(nr_symbols):
    symbol2 = random.choice(symbols)
    symbol1 = symbol1 + symbol2



for i in range(nr_numbers):
    number2 = random.choice(numbers)
    number1 = number1 + number2
final_password = list(letter1 +symbol1  + number1)
random.shuffle(final_password)
final_password  = ''.join(final_password)
print(final_password)

#final code which worked
import random
print('trying hard version again')
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))

my_list = []
for i in range(nr_letters):
  choice1 = random.choice(letters)
  my_list.append(choice1)
for i in range(nr_symbols):
  choice2 = random.choice(symbols)
  my_list.append(choice2)
for i in range(nr_numbers):
  choice3 = random.choice(numbers)
  my_list.append(choice3)
random.shuffle(my_list)
final_password = ''.join(my_list)
print(final_password)

print('second code')
import random
print('trying hard version again')
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('Welcome to the PyPassword Generator! ')
nr_letters = int(input('How many letters would you like in your password '))
nr_symbols = int(input('How many symbols would you like '))
nr_numbers = int(input('How many numbers would you like '))
password = ''
for i in range(nr_letters):
  choice = random.choice(letters)
  password = password + choice

for i in range(nr_symbols):
  choice = random.choice(symbols)
  password = password + choice

for i in range(nr_numbers):
  choice = random.choice(numbers)
  password = password + choice
print(password)
