FONT = ("Arial", 32, "bold")
from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.up()
        self.setpos(-280,240)
        self.level = 1

    def write_level(self):
        self.clear()
        self.write(f'Level: {self.level}',font = FONT)

    def game_over(self):
        self.goto(0,0)
        self.write('Game Over!',align= 'center',font = FONT)

    def update_level(self):
        self.level += 1

