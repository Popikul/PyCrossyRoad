from turtle import Turtle

X_START = 0
Y_START = -280

class Crossy(Turtle):
    def __init__(self):
        super().__init__()

        self.shape("turtle")
        self.penup()
        self.goto(X_START, Y_START)
        self.left(90)

    def move_up(self):
        self.forward(10)

    def reset_position(self):
        self.goto(X_START, Y_START)