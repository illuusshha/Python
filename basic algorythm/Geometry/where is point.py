k = int(input())
b = int(input())
x = int(input())
y = int(input())

def is_upper(k, b, x, y):
    if k*x + b > y:
        return False
    else:
        return True

print(is_upper(k, b, x, y))
