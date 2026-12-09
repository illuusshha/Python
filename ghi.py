from random import randint
lst = [0]*20
sum = [0]*20
for i in range(len(lst)):
    lst[i] = randint(0,20)
print(lst)
for i in range(len(lst)):
    if i == 0:
        sum[i].append(lst[i]+lst[i+1])
    elif i == 19:
        sum[i] += lst[i-1]
    else:
        sum[i] += lst[i-1] + lst[i+1]
print(sum)


