import turtle

# Part 1: Getting Started

# Set up for the screen-the window

wn = turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("green")
wn.setup(width=600, height=600)
wn.tracer(0) # Turns off the screen update

# Part 2: The snake head

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color('black')
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Main game loop
while True:
    wn.update()


wn.mainloop()