import turtle
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.color("white")
t.goto(0,0)
t.speed(0)
vetka = int(input())
vetka2 = int(input())
for i in range(100):
    if vetka %2 == 0:
        if i<vetka/2:
            t.lt(180 / vetka)
            t.fd(180)
            for j in range(vetka2):
                if vetka2 % 2 == 0:
                    if j < vetka2 / 2:
                        t.lt(180 / vetka2)
                        t.fd(90)
                        t.lt(180/vetka2)
                        t.penup()
                        t.bk(90)
                        t.rt(180/vetka2)
                        t.rt(180/vetka2-j)
    t.bk(180)
    t.rt(180/vetka)
    t.rt(180/vetka)
    t.pendown()


