import turtle
s = turtle.Screen()
t = turtle.Turtle()
t.speed(0)
t.goto(100,200)
s.bgcolor('black')
t.penup()
t.pensize(2)
t.pendown()
colors = ['red', 'blue', 'green', 'yellow', 'cyan', 'magenta', 'cyan']
for i in range(1000):
    t.forward(100+i+i)
    t.right(100+i%7)
    t.color(colors[i%7])