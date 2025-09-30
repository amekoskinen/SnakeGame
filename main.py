from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("SNAKE GAME")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.snakes[0].distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.refresh()
    if snake.snakes[0].xcor()>280 or snake.snakes[0].xcor()<-280 or snake.snakes[0].ycor() >280 or snake.snakes[0].ycor() <-280  :
        scoreboard.game_over()
        game_is_on = False
    for i in range(1,len(snake.snakes)):
        if snake.snakes[0].distance(snake.snakes[i]) < 10:
            game_is_on = False
            scoreboard.game_over()






















screen.exitonclick()