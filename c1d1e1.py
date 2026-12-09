from random import *
s = []
for i in range(10):
    s.append(randint(1,10))
print(s)
def plusone(s):
    s = int("".join(map(str, s)))
    s += 1
    return list(map(int, str(s)))
print(plusone(s))