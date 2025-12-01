from turtle import Turtle, Screen
import random

colors = ["red", "green", "black", "blue", "purple", "gold"]
all_turtle = []
my_y = -100

screen = Screen()
screen.setup(width=700, height=600)

user_guess = screen.textinput(title="Turtle Game", prompt="Which turtle will win the race? Enter a color: ")

is_on_race = False
if user_guess:
    is_on_race = True

# Create turtles
for _ in range(5):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[_])
    new_turtle.penup()
    new_turtle.goto(x=-330, y=my_y)
    all_turtle.append(new_turtle)
    my_y += 50

# Start race
while is_on_race:
    for item in all_turtle:

        # Move turtle first
        auhasard = random.randint(0, 10)
        item.forward(auhasard)

        # Check if it won
        if item.xcor() > 330:  # Petit ajustement pour le bord
            is_on_race = False
            winnercolor = item.pencolor()

            if winnercolor == user_guess:
                print(f"You WIN! The {winnercolor} turtle is the winner ")
            else:
                print(f"You LOSE! The {winnercolor} turtle won ")

screen.exitonclick()
