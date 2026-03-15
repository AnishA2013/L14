import turtle

screen = turtle.Screen()
screen.bgcolor("orange")
screen.setup(300,400)
polygon = turtle.Turtle()

num_sides = int(input("Enter the number of sides for the polygon: "))
side_length = int(input("Enter the length of each side: "))
angle = 360 / num_sides

for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

turtle.done()