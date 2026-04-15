# MAKE THE TURTLE MOVE WHILE THE KEY IS PRESSED

from turtle import Screen
from crossy import Crossy
from car import Car
from scoreboard import Scoreboard
import time
import random

SLEEP_TIME = 0.1

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.title("CrossyRoad")

scoreboard = Scoreboard()
crossy = Crossy()

car_list = []

screen.listen()
#when I call the function here I don't need to use ()
#if I do the function will be called immediately and onkey won't work
screen.onkey(crossy.move_up, "Up")

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(SLEEP_TIME)

    # 1 in 6 chance to spawn a car
    if random.randint(1, 4) == 1:
        new_car = Car()
        car_list.append(new_car)

    #moves every car in the list
    for car in car_list:
        car.move_left()

    #when the car exits the screen it gets deleted
    for car in car_list:
        if car.xcor() < -320:
            car_list.remove(car)

    if crossy.ycor() >= 300:
        SLEEP_TIME *= 0.9
        crossy.reset_position()
        scoreboard.next_level()
        screen.update()

    for car in car_list:
        if crossy.distance(car) < 24:
            game_is_on = False
            scoreboard.game_over()

screen.exitonclick()