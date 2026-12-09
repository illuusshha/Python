def print_num(num):
    if num == 1:
        return 1
    else:
        return num + print_num(num-1)
num = int(input())
print(print_num(num))