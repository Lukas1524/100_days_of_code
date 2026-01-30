from turtle import Turtle
with open('data.txt') as data:
    data = int(data.read())

    ALIGNMENT = 'center'
    FONT = ('Arial', 18, 'normal')


    class ScoreBoard(Turtle):

        def __init__(self):
            super().__init__()
            self.high_score = data
            self.user_score = 0
            self.color('white')
            self.hideturtle()
            self.up()
            self.goto(0, 270)

        def write_the_score(self):
            self.clear()
            self.write(f'score: {self.user_score} High Score : {self.high_score}', move=False, align=ALIGNMENT, font=FONT)

        def reset(self):
            if self.user_score > self.high_score:
                self.high_score = self.user_score
                with open('data.txt',mode = 'w') as data:
                    data.write(str(self.high_score))
                    print(f'This is self.high_score:{self.high_score}')
            self.user_score = 0
            self.write_the_score()



        def update_score(self):
            self.user_score += 1
            self.write_the_score()
