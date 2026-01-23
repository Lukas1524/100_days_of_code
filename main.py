import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
car_list = []
screen = Screen()
screen.title('Cross Road')
screen.tracer(0)
screen.listen()
player = Player()
score = Scoreboard()
screen.onkey(player.move_forward,'Up')
screen.setup(width=600, height=600)
screen.update()
car_speed = 5
move_increment = 5

car = CarManager()
car_list.append(car)
game_is_on = True
score.write_level()
while game_is_on:
    time.sleep(0.1)
    loop = car.check_loop()
    if loop:
        car = car.create_car()
        car_list.append(car)
        car.move_all_cars(car_list,car_speed)
        game_is_on = car.check_collision(car_list, player)
        screen.update()
    elif player.ycor() >= 300:
        player.clear()
        player.goto(0,-280)
        player.setheading(90)
        score.update_level()
        score.write_level()
        car_speed = car.increase_car_speed(car_speed, move_increment)
        car.move_all_cars(car_list,car_speed)
        game_is_on = car.check_collision(car_list, player)
        screen.update()
    else:
        car.move_all_cars(car_list,car_speed)
        game_is_on = car.check_collision(car_list, player)
        screen.update()
score.game_over()


screen.exitonclick()

