from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.hideturtle()
        self.score_name()
        self.player_score = 0
        self.computer_score = 0
        self.update()


    def score_name(self):
        self.goto(0, 250)
        self.write(arg='SCORES', align='center', font=('Courier', 30, 'bold'))

    # this function end_game performs the function as the file end-game.
    def update(self):
        self.clear()
        self.goto(x=-30, y=210)
        self.write(self.computer_score, align='center', font=('Courier', 40, 'bold'))
        self.goto(x=30, y=210)
        self.write(self.player_score, align='center', font=('Courier', 40, 'bold'))


    def player_scores(self):
        self.player_score += 1
        self.update()

    def computer_scores(self):
        self.computer_score += 1
        self.update()

