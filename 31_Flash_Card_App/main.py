from tkinter import *
from pandas import *
from random import randint

try:
    file = read_csv('words_to_learn.csv')
    print('You are using words_to_learn.csv')
except FileNotFoundError:
    file = read_csv('data/french_words.csv')
    print('You are using data/french_words.csv')

original_file = read_csv('data/french_words.csv')
original_english_list = original_file['english']
original_french_list = original_file['french']

BACKGROUND_COLOR = "#B1DDC6"
WHITE = '#FFFFFF'
BLACK = '#000000'
use_new_csv = False
def generate_random_number(french_list):
    random_number = randint(0, len(french_list) - 1)
    return random_number
def generate_english_text(random_number):
    random_english_word = english_list[random_number]
    canvas.itemconfig(language_text, text=random_english_word,fill = WHITE)
    canvas.itemconfig(language_label, text='English',fill = WHITE)

def create_new_csv(english_list,french_list):
    file = DataFrame({'english': english_list,'french':french_list})
    file.to_csv('words_to_learn.csv',index = False)


def reset_french_words():
    data = {'english': original_english_list, 'french': original_french_list}
    file = DataFrame(data)
    file.to_csv('words_to_learn.csv', index=False)


window = Tk()
english_background = PhotoImage(file = 'images/card_back.png')
french_background = PhotoImage(file = 'images/card_front.png')

english_list = list(file['english'])
french_list = list(file['french'])
random_num = generate_random_number(french_list)
print(random_num)
def is_known():
    if len(french_list) != 1:
        global random_num,english_list
        english_list.pop(random_num)
        french_list.pop(random_num)
        random_num = generate_random_number(french_list)
        set_french_settings(random_num = random_num,french_list = french_list)
        create_new_csv(english_list, french_list)
        window.after(3000, set_english_settings)
    else:
        english_list.pop(random_num)
        french_list.pop(random_num)
        english_list.extend(original_english_list)
        french_list.extend(original_french_list)
        canvas.itemconfig(language_text, text='You finished all the flashcards.', fill=BLACK)
        canvas.itemconfig(language_label, text='Well done!', fill=BLACK)
        reset_french_words()


def is_not_known():
    global random_num,english_list
    random_num = generate_random_number(french_list)
    set_french_settings(random_num,french_list)
    window.after(3000, set_english_settings)



def set_french_settings(random_num,french_list):
    random_french_word = french_list[random_num]
    canvas.itemconfig(starting_background, image=french_background)
    canvas.itemconfig(language_text, text=random_french_word, fill=BLACK)
    canvas.itemconfig(language_label, text='French', fill=BLACK)
def set_english_settings():
    canvas.itemconfig(starting_background,image = english_background)
    generate_english_text(random_num)






window.title('Flashy')
window.config(pady=50,padx = 50)
window.configure(bg = BACKGROUND_COLOR)
canvas = Canvas(height = 526,width = 800,bg = BACKGROUND_COLOR,highlightthickness=0)
starting_background = canvas.create_image(400,263,image=french_background)
language_label = canvas.create_text(380,150,text ='Ready to start?', font=('Ariel', 40, 'italic'))
language_text = canvas.create_text(380,263,text = 'Click any button', font=('Ariel', 40, 'bold'))
canvas.grid(column = 0,row = 0,columnspan = 2)

#Buttons
image2 = PhotoImage(file='images/right.png')
right_button = Button(image = image2,highlightthickness=0,command = is_known)
right_button.grid(column=1,row = 1)
image3 = PhotoImage(file='images/wrong.png')
left_button = Button(image = image3,highlightthickness=0,command = is_not_known)
left_button.grid(column=0,row = 1)

window.mainloop()



