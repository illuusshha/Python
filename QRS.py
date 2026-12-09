import turtle
def go_come_back():
    t.fd(100)
    t.lt(180)
    t.fd(100)
    t.lt(180)

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
t.penup()
colors = ["red", "blue", "white", "yellow", "magenta", "cyan", "lightgreen"]
t.color(colors[0])
x = 20
leng = 18
times = int(input("How many times do you wanna go come back? "))
vetki = int(input("H "))
y = 180/vetki
if 360%vetki == 0:
    for i in range(times):
        for j in range(leng):
            t.pendown()
            t.fd(x)
            t.lt(180/2)
            for _ in range(vetki):
                go_come_back()
                t.rt(y)
            t.rt(90)
            t.fd(x)
            t.lt(160)
        x += 80
        leng = leng + 1 if i%4 == 0 else leng
        t.color(colors[i//vetki +1 -i])
else:
    y = 180/vetki
    for i in range(times):
        for j in range(leng):
            t.pendown()
            t.fd(x)
            t.lt(180/2)
            for _ in range(vetki):
                go_come_back()
                t.rt(y)
            t.rt(90)
            t.fd(x)
            t.lt(160)
            t.lt(180//vetki)
        x += 80
        leng = leng + 1 if i%4 == 0 else leng
        t.color(colors[i//vetki +1 -i])
s = input()






"""
for i in range(18):
    t.pendown()
    t.fd(x)
    t.lt(60)
    for j in range(5):
        go_come_back()
        t.rt(30)
    t.rt(90)
    t.fd(x)
    t.lt(160)
x = 20
t.color("red")
for i in range(18):
    t.pendown()
    t.fd(x)
    t.lt(60)
    for j in range(5):
        go_come_back()
        t.rt(30)
    t.rt(90)
    t.fd(x)
    t.lt(160)
s=input()
"""