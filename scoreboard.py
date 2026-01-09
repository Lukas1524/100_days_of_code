from turtle import Turtle
ALIGNMENT = 'center'
FONT = ('Arial',18,'normal')
class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.user_score = 0
        self.color('white')
        self.hideturtle()
        self.up()
        self.goto(0, 270)
        

    def write_the_score(self):
        self.clear()
        self.write(f'score: {self.user_score}',move = False,align = ALIGNMENT,font = FONT)

    def game_over(self):
        self.goto(0,0)
        self.write('GAME OVER!',align = ALIGNMENT,font = FONT)
        
    def update_score(self):
        self.user_score += 1
