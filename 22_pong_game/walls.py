from turtle import Turtle
class Walls(Turtle):
    def __init__(self):
        super().__init__()
        self.color('red')
        self.up()
        self.goto(-400, -300)
        self.width(5)

    def create_walls(self):
        for i in range(2):
            self.down()
            self.forward(800)
            self.up()
            self.left(90)
            self.fd(600)
            self.up()
            self.left(90)
