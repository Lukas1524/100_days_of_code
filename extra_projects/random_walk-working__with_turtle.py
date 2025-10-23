from turtle import Turtle,Screen,colormode
import random
random_list = [0,90,180,270]
t = Turtle()
t.speed(0)
t.width(10)
for i in range(500):
    colormode(255)
    t.color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    t.setheading(random.choice(random_list))
    t.fd(20)

screen = Screen()

screen.exitonclick()


