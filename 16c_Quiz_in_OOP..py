from data import question_data
from question_model import Question
from quiz_brain import QuizBrain
import random
question_bank = []
random.shuffle(question_data)
for question in question_data:
    text = question['text']
    answer = question['answer']
    question = Question(text,answer)
    question_bank.append(question)
Question_object = QuizBrain(question_bank)
still_has_questions = True
while still_has_questions:
    answer_from_the_user = Question_object.next_question()
    Question_object.check_answer(answer_from_the_user)
    still_has_questions = Question_object.still_has_questions()
Question_object.quiz_result()






