from turtle import Turtle,Screen,colormode
import random
t = Turtle()
t.shape('turtle')
t.speed(0)
def form_new_shape(angel):
    colormode(255)
    t.color((random.randint(0,255),random.randint(0,255),random.randint(0,255)))
    for x in range(angel):
        angel_for_shape = 360/angel
        t.forward(100)
        t.right(angel_for_shape)
for i in range(9):
    if i <= 2:
        continue
    else:
        form_new_shape(i)
screen = Screen()
screen.exitonclick()

