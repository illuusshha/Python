import random

def rotate_45(mas):
    mas2 = [0]*(len(mas)*2+1)
    for i in range(len(mas2)):
        mas2[i] = [0]*(len(mas2)*2+1)
    list_var = []
    curr_vars = []
    for k in range(len(mas)+len(mas2)-1):
        for i in range(len(mas)):
            for j in range(len(mas)):
                if i + j == k and k<=len(mas):
                    curr_vars.append(mas[i][j])
                elif i + j == len(mas)+k%len(mas)+1 and k>len(mas):
                    curr_vars.append(mas[i][j])
        list_var+=curr_vars[::-1]
        curr_vars = []
    print(list_var)
    for k in range(len(mas)):
        if k == 0:
            mas2[0][len(mas2)//2] = list_var[0]
            list_var.pop(0)
        elif (k+1)%2!=0: #к четное числа нет
            for l in range(k+1):
                mas2[k][len(mas2)//2-1-k+l*2+1] = list_var[0]
                list_var.pop(0)
        elif (k+1)%2==0: #к нечетное числа да
            for l in range(k+1):
                mas2[k][len(mas2)//2-k+2*l] = list_var[0]
                list_var.pop(0)
    print(list_var)
    for k in range(len(mas),0,-1):
        if (k+1)%2!=0: #к четное числа нет
            for l in range(k-1,0,-1):
                mas2[k][len(mas2)//2-1+k-l*2-1] = list_var[0]
                list_var.pop(0)

        elif (k+1)%2==0: #к нечетное числа да
            for l in range(k-1,0,-1):
                mas2[k][len(mas2)//2+k-2*l] = list_var[0]
                list_var.pop(0)

    for i in range(len(mas2)):
        for j in range(len(mas2)):
            print('%4d' % mas2[i][j], end=" ")
        print()
    return mas2




arr = [0]*5
for i in range(5):
    arr[i] = [0] * 5
for i in range(5):
    for j in range(5):
        arr[i][j] = random.randint(10, 100 )
        print('%4d' % arr[i][j], end = " ")
    print()
print()
print(rotate_45(arr))