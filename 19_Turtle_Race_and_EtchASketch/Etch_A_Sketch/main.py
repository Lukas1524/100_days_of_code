from turtle import Turtle,Screen
t = Turtle()
move = 10
def forward():
    t.fd(move)
def backward():
    t.backward(move)
def turn_left():
    t.left(move)
def turn_right():
    t.right(move)
def clear_screen():
    t.clear()
    t.up()
    t.setpos(0, 0)
    t.down()
    t.setheading(0)
screen = Screen()
screen.listen()
screen.onkey(key = 's',fun=backward)
screen.onkey(key = 'w',fun=forward)
screen.onkey(key = 'd',fun=turn_right)
screen.onkey(key = 'a',fun=turn_left)
screen.onkey(key = 'c',fun=clear_screen)

screen.exitonclick()

