from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color('blue')
        self.shape('circle')
        self.shapesize(1,1)
        self.setpos(0,0)
        self.penup()
    
    def move(self,y_coordinates,x_coordinates):
        x = self.xcor() + x_coordinates
        y =  self.ycor() + y_coordinates
        self.goto(x,y)
        return y_coordinates

    def check_collision_with_wall(self,y_coordinates):
        if self.ycor() >= 290 or self.ycor() <= -290:
            return - y_coordinates
        else:
            return y_coordinates

    def check_collision_with_paddles(self,x_cor):
        x_cor = -10
        return x_cor



