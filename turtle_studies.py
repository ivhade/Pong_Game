from turtle import Turtle, Screen

my_screen = Screen()
s = Turtle()
s.shape("compound")
poly1 = ((0, 0), (10, -5), (0, 10), (-10, -5))
s.addcomponent(poly1, "red", "blue")
poly2 = ((0, 0), (10, -5), (-10, -5))
s.addcomponent(poly2, "blue", "red")

my_screen.exitonclick()
