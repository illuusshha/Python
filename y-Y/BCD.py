import turtle

t = turtle.Turtle()
t.speed(0)
t.width(3)

def draw():
    for x in range(-200, 201, 50):
        t.penup()
        t.goto(x, 200)
        t.pendown()
        t.goto(x, -200)
    for y in range(-200, 201, 50):
        t.penup()
        t.goto(-200, y)
        t.pendown()
        t.goto(200, y)
t.color("gray")
draw()
t.color("black")
for x in range(-150, 151, 50):
    for y in range(-150, 151, 50):
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.begin_fill()
        for _ in range(4):
            t.forward(10)
            t.right(90)
        t.end_fill()

turtle.done()
