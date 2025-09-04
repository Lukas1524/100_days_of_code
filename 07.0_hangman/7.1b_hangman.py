import random
from hangman_art import  stages,logo
from hangman_words import  word_list
print(logo)
lives = 6
chosen_word = random.choice(word_list)
display = []
for i in range(len(chosen_word )):
    display.append('_')
print("Word to guess: " + ''.join(display))
game_over = False
correct_letters = []
wrong_letters = []
used_letters = []
while not game_over:
    print(f"****************************<{lives} >/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()
    if guess in used_letters:
        print('you already entered this letter')
        continue
    else:
        used_letters.append(guess)
    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word [i]== guess:
                display[i]= guess
                correct_letters.append(guess)
        print("Word to guess: " + ''.join(display))
    if guess not in chosen_word:
        lives -= 1
        wrong_letters.append(guess)
        print('The letters which you guessed and were wrong were:' + ''.join(wrong_letters))
        print(display)
        print(stages[lives])
        if lives == 0:
            game_over = True
            print('The word you were trying to guess was: ' + chosen_word )
            print("***********************YOU LOSE**********************")
    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")
