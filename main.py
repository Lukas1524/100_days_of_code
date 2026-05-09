from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from ui import QuizInterface
import textwrap

question_bank = []
index = 0
for i in range(10):
    question_text = question_data['results'][index]['question']
    question_text = textwrap.fill(question_text,width = 20)
    question_answer = question_data['results'][index]["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)
    index += 1

quiz = QuizBrain(question_bank,index)
quiz_ui = QuizInterface(question_bank,quiz)




