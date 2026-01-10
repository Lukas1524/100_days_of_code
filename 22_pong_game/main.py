from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Score
from walls import Walls
import time
screen = Screen()
screen.bgcolor('black')
screen.setup(800,600)
screen.title('Pong game!')
time_movement = 0.1

screen.tracer(0)
score = Score()
r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
walls = Walls()
score.write_score()
walls.create_walls()
screen.update()

def set_to_positions():
    time.sleep(2)
    ball.goto(0, 0)
    r_paddle.setpos(350, 0)
    l_paddle.goto(-350, 0)



screen.listen()
screen.onkey(r_paddle.go_up,'Up')
screen.onkey(r_paddle.go_down,'Down')
screen.onkey(l_paddle.go_up,'w')
screen.onkey(l_paddle.go_down,'s')
game_on = True

y_coord = 10
x_coord = 10
while game_on:
    score.write_score()
    time.sleep(time_movement)
    y_coordinates = ball.move(y_coord,x_coord)
    y_coord = ball.check_collision_with_wall(y_coordinates)
    screen.update()
    if ball.distance(r_paddle) < 50 and ball.xcor() > 330 :
        x_coord = -10
        time_movement = 0.03
    elif ball.distance(l_paddle) < 50 and ball.xcor() < -330:
        x_coord = 10
        time_movement = 0.03
    elif ball.xcor() >= 380:
        set_to_positions()
        score.increase_left_score()
        time_movement = 0.1
    elif ball.xcor() <= -390:
        set_to_positions()
        score.increase_right_score()
        time_movement = 0.1
    game_on = score.check_game_over()









screen.exitonclick()
