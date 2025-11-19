from turtle import Screen
from paddle import Paddle
from ball import  Ball
from scoreboard import Scoreboard
import time


screen = Screen()

screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.tracer(0)

l_paddle = Paddle((350,0))
r_paddle = Paddle((-350,0))
ball = Ball()
l_scoreboard = Scoreboard((-250,250))
r_scoreboard = Scoreboard((250,250))








screen.listen()
screen.onkey(l_paddle.up,"Up")
screen.onkey(l_paddle.down,"Down")
screen.onkey(r_paddle.up,"w")
screen.onkey(r_paddle.down,"s")


game_is_on=True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    #if ball collide with the top wall
    if ball.ycor()>280 or ball.ycor()<-280:
        ball.y_bounce()

    #if ball collide with the paddles

    if ball.distance(l_paddle)<50 and ball.xcor()>320 or ball.distance(r_paddle)<50 and ball.xcor()<-320:
        ball.x_bounce()
        ball.move_speed*=0.9

    #if ball misses right side
    if ball.xcor()>380:
        l_scoreboard.point()
        ball.refresh_x()
    # if ball missed left side
    if ball.xcor()<-380:
        r_scoreboard.point()
        ball.refresh_y()







screen.exitonclick()