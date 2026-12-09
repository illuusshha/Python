n = int(input())
def nums_of_Fibonachi(n):
    k = 1
    l = 1
    for _ in range(2, n):
        k, l = l, l + k
    return l
print(nums_of_Fibonachi(n))
print(nums_of_Fibonachi(n)/nums_of_Fibonachi(n-1))
