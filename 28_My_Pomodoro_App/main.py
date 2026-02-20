from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
CHECKMARK = '✔'
reps = 0
checkmarks_list = []
timer = None




# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer1)
    canvas.itemconfig(timer2,text = '00:00')
    timer_label.config(text = 'Timer',fg = GREEN)
    check_mark.config(text = '')
    global reps
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    if reps == 1 or reps == 3 or reps == 5:
        count_down(short_break_sec)
        timer_label.config(text = 'short break',fg = PINK)
    elif reps  == 8:
        count_down(long_break_sec)
        timer_label.config(text = 'long break',fg = RED)
    elif reps % 2 == 0:
        count_down(work_sec)
        timer_label.config(text = 'work time',fg = GREEN)
    reps += 1
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global reps
    global timer1
    count_min  = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f'0{count_sec}'
        if count != 0:
            timer1 = window.after(1000, count_down, count - 1)
        else:
            start_timer()
            if reps % 2 == 0:
                checkmarks_list.append(CHECKMARK)
                check_mark.config(text = ''.join(checkmarks_list))
    else:
        timer1 = window.after(1000, count_down, count - 1)
    canvas.itemconfig(timer2, text=f'{count_min}:{count_sec}')






# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title('Pomodoro timer!')
window.config(padx = 100,pady = 50,bg =YELLOW)

canvas = Canvas(width = 200,height = 224,bg = YELLOW, highlightthickness= 0)
tomato_img = PhotoImage(file = 'tomato.png')
canvas.create_image(103,112,image = tomato_img)
timer2 = canvas.create_text(103,130,text='00:00',fill = 'white',font =(FONT_NAME,35,'bold'))
canvas.grid(column=2,row=2)

timer_label = Label(text = 'Timer',font = ('arial',35,'normal'),fg = GREEN,bg=YELLOW, highlightthickness= 0)
timer_label.grid(column = 2,row = 1)

start_button = Button(text = 'Start',command = start_timer)
start_button.grid(column = 1,row = 3)

reset_button = Button(text = 'reset',command=reset_timer)
reset_button.grid(column =3,row = 3)

check_mark = Label(font = (GREEN,25,'normal'),fg= GREEN)
check_mark.grid(column = 2,row = 4)


window.mainloop()