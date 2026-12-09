import random
def povorot(arr):
    arr2 = [0] *
    for i in range(5):
        arr[i] = [0] * 5
    for i in range(5):
        for j in range(5):
            arr[i][j] = random.randint(0, 1000)

    for i in range(len(arr)-j, 1, -1):
        for j in range(len(arr)-i, 1, -1):


    return 0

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
