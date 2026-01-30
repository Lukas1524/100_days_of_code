from turtle import Turtle
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
LEFT = 180
RIGHT = 0
DOWN = 270
UP =  90


class Snake:
    def __init__(self):
        self.my_snake = []
        self.create_snake()
        self.head = self.my_snake[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)
    def add_segment(self,position):
        tom = Turtle('square')
        tom.penup()
        tom.color('white')
        tom.goto(position)
        self.my_snake.append(tom)

    def extend(self):
        self.add_segment(self.my_snake[-1].position())



    def move(self):
        """This function is taking the last pieces from the snake and moves it to the position
         of the piece next to it.Later the whole snake moves and the snake updates."""
        for snake_num in range(len(self.my_snake) - 1, 0, -1):
            new_x = self.my_snake[snake_num - 1].xcor()
            new_y = self.my_snake[snake_num - 1].ycor()
            self.my_snake[snake_num].goto(new_x, new_y)
        self.my_snake[0].fd(20)

    def reset(self):
        for snake in self.my_snake:
            snake.goto(1000,1000)
        self.my_snake.clear()
        self.create_snake()
        self.head = self.my_snake[0]


#

    def right(self):
        if self.my_snake[0].heading() == UP or self.my_snake[0].heading() == DOWN:
            self.my_snake[0].right(90)
    def left(self):
        if self.my_snake[0].heading() == UP or self.my_snake[0].heading() == DOWN:
            self.my_snake[0].left(90)

    def down(self):
        if self.my_snake[0].heading() == RIGHT or self.my_snake[0].heading() == LEFT:
            self.my_snake[0].setheading(270)

    def up(self):
        if self.my_snake[0].heading() == RIGHT or self.my_snake[0].heading() == LEFT:
            self.my_snake[0].setheading(90)
