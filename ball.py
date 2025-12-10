from turtle import Turtle, Screen
import random


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        # self.x_computer= 380
        # self.x_player = -380
        # self.y_axis = []
        self.shape('circle')
        self.penup()
        self.color('white')
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1
        # self.get_axis()

    '''def get_axis(self):
        for numbers in range(-380, 380):
            self.y_axis.append(numbers)
'''

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bouncey(self):
        self.y_move *= -1

    def bouncex(self):
        # this basically gets the move speed to increase each time it bounces on the paddle
        self.move_speed *= 0.5
        self.x_move *= -1

    def reset_ball(self):
        self.goto(0, 0)
        # this is so that it doesn't keep increasing indefinitely
        self.move_speed = 1
        self.bouncex()

    '''def move(self):
        computer = random.choice(self.y_axis)
        player = random.choice(self.y_axis)
        self.goto(self.x_computer, computer)
        self.goto(self.x_player,player)'''
