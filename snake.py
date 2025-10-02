from turtle import Turtle

MOVE_DISTANCE = 20

class Snake:
    def __init__(self):
        self.snakes= []
        self.start_x = 0
        self.create_snake()

    def create_snake(self):
        for i in range(3):
            new_snake = Turtle("square")
            new_snake.color("white")
            new_snake.penup()
            new_snake.goto(self.start_x, 0)
            self.start_x -= 20
            self.snakes.append(new_snake)

    def move(self):
        for i in range(len(self.snakes) - 1, 0, -1):
            new_x = self.snakes[i - 1].xcor()
            new_y = self.snakes[i - 1].ycor()
            self.snakes[i].goto(new_x, new_y)
        self.snakes[0].forward(MOVE_DISTANCE)

    def up(self):
        if self.snakes[0].heading() != 270:
            self.snakes[0].setheading(90)

    def left(self):
        if self.snakes[0].heading() != 0:
            self.snakes[0].setheading(180)

    def down(self):
        if self.snakes[0].heading() != 90:
            self.snakes[0].setheading(270)

    def right(self):
        if self.snakes[0].heading() != 180:
            self.snakes[0].setheading(0)
    def add_snake(self, position):
        new_snake = Turtle("square")
        new_snake.color("white")
        new_snake.penup()
        new_snake.goto(position)
        self.snakes.append(new_snake)
    def extend(self):
        self.add_snake(self.snakes[-1].position())
    def reset(self):
        for snake in self.snakes:
            snake.goto(1000,1000)
        self.snakes.clear()
        self.create_snake()

