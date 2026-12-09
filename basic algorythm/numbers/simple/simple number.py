def is_simple(num):
    if num == 1:
        return False
    else:
        for i in range(2, num):
            if num % i == 0:
                return False
        return True

num = int(input("number = "))
print(is_simple(num))