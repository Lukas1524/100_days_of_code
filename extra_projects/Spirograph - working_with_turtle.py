import turtle as t
import random
turtle = t.Turtle()
t.colormode(255)
turtle.speed(0)
def random_colour():
    r = random.randint(0,255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r,g,b)
    return random_color
coordinates = 0
for i in range(50):
    turtle.color(random_colour())
    turtle.circle(100)
    coordinates += 8
    turtle.setheading(coordinates)
screen = t.Screen()
screen.exitonclick()




