from turtle import Turtle

import random

COLOR_LIST = ["red", "orange", "blue", "yellow", "green", "purple"]
START_X = 320

class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.penup()
        self.color(random.choice(COLOR_LIST))
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.goto(START_X, random.randint(-240, 240))
        self.new_x = self.xcor()

    def move_left(self):
        self.new_x -= 10
        self.goto(self.new_x, self.ycor())

    def increase_speed(self):
        self.new_x -= 5
