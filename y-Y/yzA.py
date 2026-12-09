import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
t.width(2)

for i in range(1500):
    t.color("cyan" if i % 2 == 0 else "magenta")
    t.circle(i * 2, 90)
    t.left(90)
    t.forward(i)

turtle.done()
