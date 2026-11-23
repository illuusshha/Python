import random
def main_diag(mas):
    for i in range(len(mas)):
        for j in range(len(mas[0])):
            if i <j:
                mas[i][j], mas[j][i] = mas[j][i], mas[i][j]
            print('%5d' % arr[i][j], end=" ")
        print()
    return 0

def support_diag(mas):
    for i in range(len(mas)):
        for j in range(len(mas[0])):
            if 5-j>i:
                mas[i][j], mas[4-i][4-j] = mas[4-j][4-i], mas[i][j]
            print('%5d' % arr[i][j], end=" ")
        print()
    return 0

arr = [0]*5
for i in range(5):
    arr[i] = [0] * 5
for i in range(5):
    for j in range(5):
        arr[i][j] = random.randint(0, 10000 )
        print('%5d' % arr[i][j], end = " ")
    print()
print()
#print(main_diag(arr))
#print()
print(support_diag(arr))
