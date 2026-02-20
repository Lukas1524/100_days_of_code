from tkinter import *
window = Tk()
window.minsize(100,100)
window.title('Mile to Km Converter')
input = Entry(width = 10)
input.grid(column = 1, row = 0)
answer = Label(width = 10,text = '0')
answer.grid(column = 1, row = 1)
def calculate():
    user_input = int(input.get())
    converted_number = user_input * 1.60
    answer.config(text = converted_number)
button = Button(text = 'Calculate',command = calculate)
button.grid(column = 1, row = 2)



text_1 = Label(text = 'Miles')
text_1.grid(column = 2, row = 0)
text_2 = Label(text = 'is equal to ')
text_2.grid(column = 0, row = 1)
text_3 = Label(text = 'Km')
text_3.grid(column = 2, row = 1)
window.mainloop()