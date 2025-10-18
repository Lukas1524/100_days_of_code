class QuizBrain:
    def __init__(self,question_bank):
        self.question_number = 0
        self.question_list = question_bank
        self.score = 0
    def still_has_questions(self):
        if self.question_number == len(self.question_list):
            return False
        else:
            return True

    def next_question(self):
         return input(f'Q.{self.question_number + 1}:{self.question_list[self.question_number].text}(True/False) ').capitalize()

    def check_answer(self,answer_from_the_user):
        if answer_from_the_user == self.question_list[self.question_number].answer:
            self.score += 1
            print('Your answer is correct!')
            print(f'The correct answer was:{self.question_list[self.question_number].answer}')
            self.question_number += 1
            print(f'Your score is {self.score}/{len(self.question_list)}')
            print('\n'* 1)
        else:
            print('Your answer is wrong!')
            print(f'The correct answer was:{self.question_list[self.question_number].answer}')
            self.question_number += 1
            print(f'Your score is {self.score}/{len(self.question_list)}')
            print('\n' * 1)

    def quiz_result(self):
        print('You have completed the quiz!')
        print(f'Your final score was:{self.score}/{len(self.question_list)}')










