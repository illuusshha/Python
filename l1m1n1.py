import random
arr = [0]*5
for i in range(5):
    arr[i] = [0]*5
for i in range(5):
    for j in range(5):
        arr[i][j] = random.randint(0, 1000 )

for i in range(5):
    for j in range(5):
        print('%4d' % arr[i][j], end=" ")
    print()
print()


lst = [0] * len(arr)
for i in range(len(arr)):
    lst[i] = max(arr[i])
print(lst)
