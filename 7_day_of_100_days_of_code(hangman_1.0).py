import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
word_list = ['monkey','garlic','ronaldo','messi','neymar','school']

chosen_word = random.choice(word_list)


placeholder = ''
for i in range(len(chosen_word)):
    placeholder += '_'
print(placeholder)

display = []
for i in range(len(chosen_word)):
  display.append('_')

index = 5
game_over = False
lives = 6
while '_' in display:
  guess = input('take a guess:')
  if guess in chosen_word:
    for i in range(len(chosen_word)):
      if chosen_word[i] == guess:
        display[i] = guess
    print(''.join(display))
    if '_' not in display:
      print('You win')
      break
  else:
    print(''.join(display))
    lives = lives - 1
    print(stages[index])
    index = index - 1
    if lives == 0:
      print('You lost')
      break


