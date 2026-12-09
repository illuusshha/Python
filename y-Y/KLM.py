import turtle
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
t.penup()
t.goto(0, 0)
t.pendown()
colors = ["pink", "red", "green", "yellow", "lightblue", "magenta", "lightgreen"]
for i in range(1500):
    t.color(colors[i % 7])
    t.lt(90)
    t.forward(i * 2)
    t.rt(180)
    t.forward(i * 2)
    t.rt(360-1)


