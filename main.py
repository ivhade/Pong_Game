from turtle import Turtle, Screen
import time
from paddle import Paddle
from ball import Ball
from line import Line
from scoreboard import Scoreboard

my_screen = Screen()
my_screen.setup(width=800, height=600)
my_screen.bgcolor('black')
my_screen.title('PONG')
my_screen.tracer(0)

computer = Paddle()
player = Paddle()
my_screen.listen()
# my_screen.onkey(paddle.up, 'Up')
# my_screen.onkey(paddle.down, 'Down')
ball = Ball()
line = Line()
scoreboard = Scoreboard()


computer.paddle1()
player.paddle2()

my_screen.onkey(player.up_player, 'Up')
my_screen.onkey(player.down_player, 'Down')

"""this function is to help calculate the scores"""

game_is = True
while game_is:
    my_screen.update()
    scoreboard.score_name()
    # to make the ball go faster, just go reduce the sleep time.
    # to make it more challenging, set the speed in ball file
    # multiply it in the x axis
    # reset it to the ball speed in update so it increases the speed gradually.
    time.sleep(ball.move_speed)

    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bouncey()
    # reduce the number so it actually makes a collision
    # i need to work on this to cover all axis
    # introduce the second bounce after the collision

    if ball.distance(player) < 100 and ball.xcor() > 340:
        ball.bouncex()
        #
        print('hey')

    if ball.distance(player) < 100 and ball.xcor() < 340:
        # player_scoreboard.player_score()
        print('hi')

    if ball.xcor() <= 0 and ball.ycor() > 0 and ball.ycor() < 200 and computer.ycor() >= 200:
        computer.down_computer()

    if ball.xcor() <= 0 and ball.ycor() > 200 and computer.ycor() < 200:
        computer.up_computer()

    if ball.xcor() <= 0 and ball.ycor() > 0 and computer.ycor() < 0:
        computer.up_computer()

    if ball.xcor() <= 0 and ball.ycor() < 0 and ball.ycor() < -200 and computer.ycor() > 0:
        computer.down_computer()

    if ball.xcor() <= 0 and ball.ycor() < 0 and ball.ycor() < -300 and computer.ycor() >= -250:
        computer.up_computer()

    if ball.xcor() <= 0 and ball.ycor() < 0 and ball.ycor() < -200 and computer.ycor() >= -100:
        computer.up_computer()

    if ball.xcor() > 380:
        ball.reset_ball()
        scoreboard.computer_scores()

    if ball.xcor() < -380:
        ball.reset_ball()
        scoreboard.player_scores()

my_screen.exitonclick()
