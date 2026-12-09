from random import randint
lst = [0]*20
for i in range(len(lst)):
    lst[i] = randint(-100,100)
print(lst)
for i in range (len(lst)//2):
    lst[i], lst[-i-1] = lst[-i-1], lst[i]
print(lst)