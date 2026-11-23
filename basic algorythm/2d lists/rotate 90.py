import random

def rotate_45(mas):
    mas2 = [0]*(len(mas)*2+1)
    for i in range(len(mas2)):
        mas2[i] = [0]*(len(mas2)*2+1)
    list_var = []
    curr_vars = []
    for k in range(len(mas)*2):
        for i in range(len(mas)):
            for j in range(len(mas)):
                if i + j == k and k<=len(mas):
                    curr_vars.append(mas[i][j])
                elif i + j == len(mas)+k%len(mas)+1 and k>len(mas):
                    curr_vars.append(mas[i][j])
        list_var+=curr_vars[::-1]
        curr_vars = []
    print(list_var)
    for k in range(len(mas2)):
        for i in range(len(mas2)):
            for j in range(len(mas2)):
                print(list_var)
                if k%2==0 and k !=0 and k<= len(mas):
                    for l in range(k+1-l):
                        mas2[k][len(mas2)//2-k+l] = list_var[l]
                        list_var.pop(l)
                elif k%2!=0 and k<= len(mas):
                    for l in range(k+1-l):
                        mas2[k][len(mas2)//2-k//2+l] = list_var[l]
                        list_var.pop(l)
                elif k == 0 and k<= len(mas):
                    mas2[0][len(mas2)//2] = list_var[0]
    for i in range(len(mas2)):
        for j in range(len(mas2)):
            print('%3d' % mas2[i][j], end=" ")
        print()
    return mas2




arr = [0]*5
for i in range(5):
    arr[i] = [0] * 5
for i in range(5):
    for j in range(5):
        arr[i][j] = random.randint(2, 100 )
        print('%3d' % arr[i][j], end = " ")
    print()
print()
print(rotate_45(arr))