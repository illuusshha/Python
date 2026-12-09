def is_simple(num):
    if num == 1:
        return False
    else:
        for i in range(2, num):
            if num % i == 0:
                return False
        return True
def F_near_simple(num):
    i=1
    while True:
        if is_simple(num+i):
            return num+i
        elif is_simple(num-i):
            return num-i
        i+=1
num = int(input("number = "))
print(F_near_simple(num))