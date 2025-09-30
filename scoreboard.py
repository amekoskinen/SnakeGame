from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto (0,260)
        self.write(f"Score: 0", align="center", font=('Verdana', 18, 'normal'))
    def game_over(self):
        self.goto (0,0)
        self.write("GAME OVER", align="center", font=('Verdana', 18, 'normal'))

    def refresh(self):
        self.score += 1
        self.undo()
        self.write(f"Score : {self.score}", align="center", font=('Verdana', 18, 'normal'))