'''from turtle import Turtle, Screen

a = Turtle()

my_screen = Screen()
my_screen.screensize(canvwidth=300, canvheight=300)

x = 0
y = 280




#a.shape('square')
#a.shapesize(stretch_wid=0.5, stretch_len=0.5)
a.color('black')
a.pensize(3)
a.penup()
a.goto(x, -280)
a.right(90)


while a.ycor() != 280:
    a.pendown()
    a.backward(10)
    a.penup()
    a.backward(10)


my_screen.exitonclick()
'''
import turtle

'''import random

x_axis = []
X = [-360, 360]
Y = range(360, -360)

for x in range(-360,360):

   x_axis.append(x)

print(x_axis)
'''
import random
import time
from turtle import Turtle, Screen
from ball import Ball

tom = Turtle()
tom.shape('square')
tom.shapesize(stretch_len=1, stretch_wid=5)
tom.color('white')
my_screen = Screen()
my_screen.setup(width=800, height=800)
my_screen.bgcolor('black')
my_screen.title('PONG')

tom.penup()
tom.goto(x=380, y=0)
my_screen.listen()
ball = Ball()
turtle.tracer(0)


def forward():
    tom.goto(x=380, y=tom.ycor() + 40)


def backwards():
    tom.goto(x=380, y=tom.ycor() - 40)

my_screen.onkey(key= 'Up', fun= forward)
my_screen.onkey(key= 'Down', fun= backwards)


x = []
y = []
p =[0,380]

for numbers in range(-380, 380):
    y.append(numbers)

for points in p:
    x.append(points)

game = True

while game:
    time.sleep(0.2)
    my_screen.update()
    ball_movement = random.choice(y)


    x_move = random.choice(x)
    ball.goto(x_move, ball_movement)
    if tom.distance(ball) < 50:
        print('hit')





my_screen.exitonclick()
