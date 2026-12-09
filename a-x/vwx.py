from random import randint
lst = [0] * 20
for i in range(len(lst)):
    lst[i] = randint(0, 10)
print(lst)
x = int(input())

def sdvg(lst, x): #left
    for i in range(x):
        for i in range(len(lst)-1):
            lst[i], lst[i:i-2:-1] = lst[i:i-2:-1], lst[i]
    return lst
def sdvg2(lst, x): #right
    for i in range(-x):
        for i in range(len(lst)):
            if i > 0:
                lst[-i], lst[i:-i+2:-1] = lst[i:-i+2:-1], lst[-i]
            else:
                lst[-i], lst[i] = lst[i], lst[-i]
    return lst
def sdvig(lst, x):
    if x == 0:
        return lst
    elif x>0:
        return sdvg(lst, x)
    else:
        return sdvg2(lst, x)

print(sdvig(lst, x))
