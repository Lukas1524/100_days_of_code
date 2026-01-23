import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


from turtle import Turtle
class CarManager(Turtle):

    def __init__(self):
        super().__init__()
        self.up()
        self.shape('square')
        self.shapesize(stretch_wid=1,stretch_len=2)
        self.y = random.randint(-250,250)
        self.x = 320
        self.goto(self.x,self.y)
        self.color(random.choice(COLORS))
        self.loop_number = 0

    @staticmethod
    def move_all_cars(car_list,car_speed):
        for car in car_list:
            car.goto(car.xcor() - car_speed ,car.ycor())

    def check_loop(self):
        self.loop_number += 1
        if self.loop_number != 6:
            return False
        self.loop_number = 0
        return True
    @staticmethod
    def create_car():
        car = CarManager()
        return car

    @staticmethod
    def check_collision(car_list,player):
        for car in car_list:
            if player.distance(car) <= 20:
                return False
            else:
                continue
        return True

    @staticmethod
    def increase_car_speed(car_speed, move_increment):
        car_speed += move_increment
        return car_speed










