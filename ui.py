from tkinter import *
from quiz_brain import QuizBrain
import textwrap
THEME_COLOR = "#375362"
WHITE = '#FFFFFF'
class QuizInterface:

    def __init__(self,question_bank,quiz:QuizBrain):
        self.quiz = quiz
        self.window = Tk()
        self.window.title('Quizzler')
        self.window.config(padx= 20,pady= 20)
        correct_img = PhotoImage(file = 'images/true.png')
        incorrect_img = PhotoImage(file = 'images/false.png')
        self.window.config(width = 350,height = 400)
        self.canvas = Canvas(height=600,width=550,bg=THEME_COLOR)
        self.canvas.grid(row = 0,column = 0,columnspan = 2)
        self.correct_button = Button(image = correct_img,command = lambda:self.check_next_question(user_answer = 'True'))
        self.correct_button.place(x=80,y=475)
        self.incorrect_button = Button(image = incorrect_img,command=lambda:self.check_next_question(user_answer='False'))
        self.incorrect_button.place(x=395,y=475)
        self.rectangle = self.canvas.create_rectangle(75,50,500,425,fill = WHITE)
        self.score_num = 0
        self.score_label = Label(text=f'Score:{self.score_num}',fg='WHITE',font=('Ariel',20),bg = THEME_COLOR)
        self.score_label.place(x=350,y=0)
        self.question = self.canvas.create_text(280,250,text = '',font=('Ariel',15))
        self.get_next_question()


        self.window.mainloop()

    def get_next_question(self):
        self.correct_button.config(state='normal')
        self.incorrect_button.config(state='normal')
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.question,text = q_text)

    def check_next_question(self,user_answer:str):
        self.correct_button.config(state = 'disabled')
        self.incorrect_button.config(state='disabled')
        result = self.quiz.check_answer(user_answer)
        if self.quiz.still_has_questions():
            if result is True:
                self.increase_score()
                self.output_correct_result(colour= "#2ecc71" )
            else:
                self.output_correct_result(colour = "#e74c3c")
        else:
            self.output_final_message()

    def change_the_settings_back(self):
            self.canvas.itemconfig(self.rectangle, fill="#FFFFFF")
            self.get_next_question()

    def output_correct_result(self,colour):
        self.canvas.itemconfig(self.rectangle,fill = colour)
        self.window.after(2000,self.change_the_settings_back)

    def increase_score(self):
        self.score_num += 1
        self.score_label.config(text = f"Score:{self.score_num}")

    def output_final_message(self):
        final_text = f'You finished the quiz with score {self.score_num}/ 10.'
        final_message = textwrap.fill(final_text,width = 20)
        self.canvas.itemconfig(self.question, text=final_message)










