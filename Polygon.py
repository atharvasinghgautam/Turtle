import turtle
turtle.Screen().bgcolor("Red")
turtle.Screen().setup(300,400)
sides=8
angle=360/sides
length=70
polygon=turtle.Turtle()
for i in range(sides):
    polygon.forward(length)
    polygon.right(angle)
turtle.done()


   