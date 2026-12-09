
def dividers(num):
    i = 2
    lst = []
    while i != num+1:
        if num % i == 0:
            lst.append(i)
            num //= i
            i-=1
        if num == 1:
            return lst
        i+=1
num = int(input())
print(dividers(num))