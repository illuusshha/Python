n = int(input())
sum = 0
for i in range (len(str(n))):
    sum += n%10
    n = int(n/10)
print(sum)
