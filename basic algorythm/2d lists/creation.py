import random
arr = [[0]*5]*5
for i in range(len(arr)):
    for j in range(len(arr)):
        arr[i][j] = random.randint(0, 10000 )
        print('%5d' % arr[i][j], end = " ")
    print()
