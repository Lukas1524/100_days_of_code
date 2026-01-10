from turtle import Turtle
class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.color('white')
        self.shape('square')
        self.up()
        self.shapesize(stretch_wid = 5, stretch_len = 1)
        self.setpos(position)

    def go_up(self):
        y = self.ycor()
        x = self.xcor()
        if y < 250:
            y += 20
            self.setpos(x, y)

    def go_down(self):
        y = self.ycor()
        x = self.xcor()
        if y > -250:
            y -= 20
            self.setpos(x, y)
