# Advanced Snake Game with Levels, Obstacles, High Score, Restart

import turtle
import time
import random

# Screen setup
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game Advanced")
screen.tracer(0)

# Difficulty settings
speed = {"Easy": 0.15, "Medium": 0.1, "Hard": 0.05}
current_speed = speed["Medium"]

# Snake class
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.direction = "stop"

    def create_snake(self):
        for i in range(3):
            self.add_segment((0, -20*i))

    def add_segment(self, position):
        segment = turtle.Turtle()
        segment.shape("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def move(self):
        for i in range(len(self.segments)-1, 0, -1):
            x = self.segments[i-1].xcor()
            y = self.segments[i-1].ycor()
            self.segments[i].goto(x, y)

        if self.direction == "up":
            self.segments[0].sety(self.segments[0].ycor() + 20)
        if self.direction == "down":
            self.segments[0].sety(self.segments[0].ycor() - 20)
        if self.direction == "left":
            self.segments[0].setx(self.segments[0].xcor() - 20)
        if self.direction == "right":
            self.segments[0].setx(self.segments[0].xcor() + 20)

    def grow(self):
        self.add_segment(self.segments[-1].position())

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.direction = "stop"

# Food class
class Food(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.refresh()

    def refresh(self):
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        self.goto(x, y)

# Obstacle class
class Obstacle:
    def __init__(self):
        self.blocks = []
        for _ in range(5):
            block = turtle.Turtle()
            block.shape("square")
            block.color("red")
            block.penup()
            block.goto(random.randint(-250, 250), random.randint(-250, 250))
            self.blocks.append(block)

# Scoreboard
class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.load_high_score()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score}  High Score: {self.high_score}", align="center", font=("Arial", 16, "normal"))

    def increase(self):
        self.score += 1
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_score()

    def reset(self):
        self.save_high_score()
        self.score = 0
        self.update_score()

    def load_high_score(self):
        try:
            with open("highscore.txt") as f:
                self.high_score = int(f.read())
        except:
            self.high_score = 0

    def save_high_score(self):
        with open("highscore.txt", "w") as f:
            f.write(str(self.high_score))

# Create objects
snake = Snake()
food = Food()
obstacles = Obstacle()
scoreboard = Scoreboard()

# Controls
def go_up():
    if snake.direction != "down":
        snake.direction = "up"

def go_down():
    if snake.direction != "up":
        snake.direction = "down"

def go_left():
    if snake.direction != "right":
        snake.direction = "left"

def go_right():
    if snake.direction != "left":
        snake.direction = "right"

def restart():
    snake.reset()
    scoreboard.reset()

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")
screen.onkey(restart, "r")

# Game loop
running = True
while running:
    screen.update()
    time.sleep(current_speed)
    snake.move()

    # Food collision
    if snake.segments[0].distance(food) < 15:
        food.refresh()
        snake.grow()
        scoreboard.increase()

    # Wall collision
    head = snake.segments[0]
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        snake.reset()
        scoreboard.reset()

    # Self collision
    for segment in snake.segments[1:]:
        if head.distance(segment) < 10:
            snake.reset()
            scoreboard.reset()

    # Obstacle collision
    for block in obstacles.blocks:
        if head.distance(block) < 15:
            snake.reset()
            scoreboard.reset()

screen.mainloop()
