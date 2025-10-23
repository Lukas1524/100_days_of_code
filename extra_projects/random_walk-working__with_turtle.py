import random
import turtle as t
random_list = [0,90,180,270]
turtle = t.Turtle()
turtle.speed(0)
turtle.width(10)
t.colormode(255)
for i in range(500):
    turtle.color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    turtle.setheading(random.choice(random_list))
    turtle.fd(20)

screen = t.Screen()
screen.exitonclick()



