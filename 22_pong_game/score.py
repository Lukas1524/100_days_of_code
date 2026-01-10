from turtle import Turtle
ALIGNMENT = 'center'
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.left_score = 0
        self.right_score = 0
        self.color('white')
        self.hideturtle()
        self.up()
        self.goto(0,260)
    
    def write_score(self):
        self.clear()
        self.write(f'{self.left_score}   :   {self.right_score}',align = ALIGNMENT,move = False,font = ('Arial',30,'normal'))

    def increase_right_score(self):
        self.right_score += 1

    def increase_left_score(self):
        self.left_score += 1
    def check_game_over(self):
        if self.right_score == 5:
            self.write_score()
            self.goto(0, 0)
            self.write('Left paddle loses! Game Over!', align=ALIGNMENT, move=False,font=('Arial', 30, 'normal'))
            return False
        elif self.left_score == 5:
            self.write_score()
            self.goto(0, 0)
            self.write('Right paddle loses! Game Over!', align=ALIGNMENT, move=False,font=('Arial', 30, 'normal'))
            return False
        else:
            return True

