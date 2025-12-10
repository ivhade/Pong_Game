from turtle import Turtle, Screen


# my_screen = Screen()
# my_screen.setup(width=800, height=800)
# my_screen.bgcolor('black')
#

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('square')
        self.penup()
        self.color('white')
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.computer_x = -380
        self. player_x = 380

    def paddle1(self):
        self.goto(self.computer_x, y=0)

    def paddle2(self):
        self.goto(self.player_x, y=0)


    def up_computer(self):
        if self.ycor() < 225:
            self.goto(self.computer_x, y=self.ycor() + 100)

    def down_computer(self):
        if self.ycor() > -225:
            self.goto(self.computer_x, y=self.ycor() - 100)

    def up_player(self):
        if self.ycor() < 225:
            self.goto(self.player_x, y=self.ycor() + 40)

    def down_player(self):
        if self.ycor() > -225:
            self.goto(self.player_x,  y=self.ycor() - 40)

    # def crea

    # def move(self):

# paddle2 = Paddle()
# paddle = Paddle()
# paddle.paddle1()
# paddle2.paddle2()

# my_screen.exitonclick()
