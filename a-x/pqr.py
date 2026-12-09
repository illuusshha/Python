import turtle
t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")
colors = ["cyan", "skyblue", "magenta", "lime"]

for i in range(1000):
    t.color(colors[i % 4])
    t.forward(i * 3)
    t.left(90)
    t.forward(i * 3)
    t.left(90)
    t.forward(i * 3)
    t.left(90)
    t.forward(i * 3)
    t.left(181)

turtle.done()
