import turtle
turtle.color("blue")
turtle.speed(5)
turtle.pensize(5)

#negyzet
i=0
while i<4:
    turtle.forward(100)
    turtle.right(90)
    i+=1

turtle.setheading(60)
turtle.forward(100)
turtle.setheading(-60)
turtle.forward(100)

turtle.done()