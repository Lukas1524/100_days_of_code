from turtle import Turtle,Screen,colormode
from colours import colours
import random
timmy = Turtle()
coord_y = -340
colormode(255)
timmy.speed('fastest')
for _ in range(10):
    coord_y += 60
    timmy.up()
    timmy.setpos(-320, coord_y)
    timmy.down()
    for i in range(10):
        timmy.dot(20,random.choice(colours))
        timmy.up()
        timmy.fd(70)
        timmy.down()

screen = Screen()
screen.exitonclick()





