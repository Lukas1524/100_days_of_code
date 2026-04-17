from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json



letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
def create_password():
    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)


    password_list_1 = [random.choice(letters) for i in range(nr_letters)]
    password_list_2 = [random.choice(symbols) for i in range(nr_symbols)]
    password_list_3 = [random.choice(numbers) for i in range(nr_numbers)]
    password_list = password_list_1 + password_list_2 + password_list_3
    random.shuffle(password_list)
    password = ''.join(password_list)
    Password_entry.delete(0,END)
    Password_entry.insert(0,password)
    pyperclip.copy(password)

def write_into_password_file(web_text,email_text,password_text):
    with open('password_file.txt', 'a') as password_file:
        password_file.write(f'{web_text} I {email_text} I {password_text}\n')


def save():
    web_text = website_entry.get()
    email_text = Email_entry.get()
    password_text = Password_entry.get()

    if web_text == ''  or  password_text == '':
        messagebox.showinfo(title = 'Oops',message = 'Please do not leave any of the fields empty')
    else:
        write_into_password_file(web_text,email_text,password_text)
        website_entry.delete(0,END)
        Password_entry.delete(0, END)



YELLOW = "#f7f5dd"

window = Tk()
window.title('password manager')
window.config(padx = 50,pady=50)
canvas = Canvas(width = 200,height = 200)
image = PhotoImage(file = 'logo.png')
canvas.create_image(100,100,image = image)
canvas.grid(column = 1,row = 0)

website_label = Label(text = 'Website:')
website_label.grid(column = 0,row = 1)

Email_label = Label(text = 'Email/Username:')
Email_label.grid(column = 0,row = 2)

Password_label = Label(text = 'Password:')
Password_label.grid(column = 0,row = 3)

website_entry = Entry(width = 52)
website_entry.grid(column = 1,row = 1,columnspan = 2,sticky='w')
website_entry.focus()

Email_entry = Entry(width = 52)
Email_entry.grid(column = 1,row = 2,columnspan = 2,sticky='w')
Email_entry.insert(0,'lukprogrammer@gmail.com')

Password_entry = Entry(width = 32)
Password_entry.grid(column = 1,row = 3,sticky='w')


generate_password = Button(text = 'Generate Password',command = create_password)
generate_password.grid(column = 2,row = 3,sticky='w')
add_button = Button(text = 'Add',width = 45,command = save)
add_button.grid(column = 1,row = 4,columnspan = 2)
window.mainloop()