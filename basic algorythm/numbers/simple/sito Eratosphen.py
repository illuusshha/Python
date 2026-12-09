n = int(input())
matrix = [[0 for j in range(round(n ** 0.5))] for i in range(round(n **0.5))]
def resheto(n):
    nums = [True] * n
    nums[0] = False
    nums[1] = False
    for i in range(2,n):
        if nums[i]:
            for j in range(2*i,n,i):
                nums[j] = False
    return nums
def strike_num(number):
    return "".join(f"{char}\u0336" for char in str(number))
count = 0z
for i in range(round(n**0.5)):
    for j in range(round(n**0.5)):
        if resheto(n)[j]:
            matrix[i][j] = count
        else:
            matrix[i][j] = strike_num(count)
        count += 1
    print(matrix[i])
    print("")

