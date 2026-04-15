from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()

        self.level  = 0
        self.hideturtle()
        self.penup()
        self.goto(-200, 250)
        self.write(f"Level: {self.level}", align="center", font=("Courier", 20, "normal"))


    def next_level(self):
        self.level += 1
        self.clear()
        self.write(f"Level: {self.level}", align="center", font=("Courier", 20, "normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write(f"Game Over!", align="center", font=("Courier", 20, "normal"))