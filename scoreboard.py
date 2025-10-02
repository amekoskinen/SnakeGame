from turtle import Turtle

with open("data.txt") as file:
    HIGHSCORE = int(file.read())


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = HIGHSCORE
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto (0,260)
        self.update_scoreboard()
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.update_highscore()
        self.score = 0
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score} High Score: {self.high_score}", align="center", font=('Verdana', 18, 'normal'))
    def refresh(self):
        self.score += 1
        self.update_scoreboard()
    def update_highscore(self):
        with open("data.txt", mode="w") as file:
            file.write(str(self.high_score))