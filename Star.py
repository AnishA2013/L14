import turtle

screen = turtle.Screen()
screen.bgcolor("aqua")
screen.setup(300,400)
polygon = turtle.Turtle()

num_sides =3
side_length =100
angle = 360 / num_sides

for i in range(num_sides):
    polygon.forward(side_length)
    polygon.left(angle)

polygon.left(90)
polygon.penup()
polygon.forward(50)
polygon.right(90)
polygon.pendown()

for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

polygon.ht()   
turtle.done()