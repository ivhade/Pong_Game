from turtle import Turtle

X = 0
Y = -260
Y2 = 260


class Line(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color('white')
        self.speed('fastest')
        self.pensize(3)
        self.penup()
        self.goto(X, Y)
        self.right(90)
        self.create_line()

    def create_line(self):
        while self.ycor() != Y2:

            self.pendown()
            self.speed('fastest')
            self.backward(10)
            self.penup()
            self.backward(10)

