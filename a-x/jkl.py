
def Square(a,b,c):          #ax2+by+c=0
    discriminant = b**2-(4*a*c)
    if a == 0 and b != 0:
        y = -c / b
        print(y)
    elif a == 0 and b == 0 and c != 0:
        print(" no no no")
    elif a == 0 and b == 0 and c == 0:
        print("yes, 0 = 0, x = luboe")
    else:
        if discriminant < 0:
            print("Square root does not exist")
        elif discriminant >= 0:
            x1 = (-b+discriminant**0.5)/(2*a)
            x2 = (-b-discriminant**0.5)/(2*a)
            print("Square root is",x1,x2)
    return 0
a,b,c = int(input()),int(input()),int(input())
Square(a,b,c)