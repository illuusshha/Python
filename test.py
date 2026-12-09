from random import randint
lst = [0] * 20
for i in range(len(lst)):
    lst[i] = randint(0, 10)
print(lst)

x = int(input())
def sdvg(lst, x): #left
    for i in range(x):
        for i in range(len(lst)-1):
            lst[i], lst[i-1] = lst[i-1], lst[i]
    return lst
print(sdvg(lst, x))