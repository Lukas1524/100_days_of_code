from turtle import Turtle,Screen
import random
is_race_on = False
screen = Screen()
screen.setup(500,400)
user_guess = screen.textinput(title = 'Make your bet',prompt = 'Which turtle will win the race? Enter a colour: '.lower())
colours = ['red','orange','yellow','green','blue','purple']
list_of_turtles = []
turtle_colour = -100
for turtle_index in range(0,6):
    Tom = Turtle(shape = 'turtle')
    list_of_turtles.append(Tom)
    Tom.color(colours[turtle_index])
    Tom.up()
    Tom.goto(-240,turtle_colour)
    turtle_colour += 30

if user_guess:
    is_race_on = True

while is_race_on:
    for turtle in list_of_turtles:
        if turtle.xcor() > 230:
            winning_colour = turtle.pencolor()
            if winning_colour == user_guess:
                print(f'You win, the {turtle.pencolor()} turtle wins')
                is_race_on = False
            else:
                print(f'You lose, the {turtle.pencolor()} turtle wins')
                is_race_on = False
        random_number = random.randint(0,10)
        turtle.forward(random_number)
screen.exitonclick()

