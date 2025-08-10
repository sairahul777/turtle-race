import random
import turtle
from turtle import Turtle,Screen
screen=Screen()
screen.setup(width=500,height=400)
user_input=screen.textinput(title="make your bet", prompt="which turtle will win the race? enter a color: ")
colors=["yellow","blue","green","coral","black","purple"]
y_pos=[-75,-50,-25,0,25,50]
all_turtles=[]

for turtle_index in range(6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_pos[turtle_index])
    all_turtles.append(new_turtle)

if user_input:
    is_race_on=True

while is_race_on:

    for turtle in all_turtles:
     if turtle.xcor()>230:
         is_race_on=False
         win_color=turtle.pencolor()
         if win_color==user_input:
             print(f"you have won! the {win_color} turtle is the winner")
         else:
             print(f"you have lost! the {win_color} turtle is the winner")
     rand_dist=random.randint(0,10)
     turtle.forward(rand_dist)




screen.exitonclick()