from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.setup(width = 600,height = 600)
screen.bgcolor('black')
screen.tracer(0)
screen.title('My Snake Game!')
my_snake = []

snake = Snake()
food = Food()
score = ScoreBoard()

screen.listen()
screen.onkey(snake.up,'Up')
screen.onkey(snake.down,'Down')
screen.onkey(snake.left,'Left')
screen.onkey(snake.right,'Right')

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    score.write_the_score()
    if snake.my_snake[0].distance(food) <= 15:
        food.refresh()
        snake.extend()
        score.update_score()
    # detect collision with the wall
    if snake.my_snake[0].xcor() > 280 or snake.my_snake[0].xcor() < -280 or snake.my_snake[0].ycor() > 280 or snake.my_snake[0].ycor() < -280:
        game_is_on = False
        score.game_over()
    # detect collision with the tail
    # if the head collides with any segment in the tail than its game over
    for segment in snake.my_snake[1:]:
        if snake.my_snake[0].distance(segment) < 10:
            game_is_on = False
            score.game_over()
screen.exitonclick()
