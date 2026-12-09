from random import randint
lst1 = [0] * (randint(1, 20))
len1 = len(lst1)
lst2 = [0] * (randint(1, 20))
len2 = len(lst2)


for i in range(len1):
    lst1[i] = randint(0, 20)
lst1.sort()
print(lst1)
for i in range(len2):
    lst2[i] = randint(0, 20)
lst2.sort()
print(lst2)
lst_all = [0] * (len1+len2)
print(lst_all)

def match2(lst_all, lst1, lst2):
    i = 0 #для lst1
    x = 0 #для lst2
    j = 0 #для lst_all
    while i < len1 and x < len2:
        if lst1[i] <= lst2[x]:
            lst_all[j] = lst1[i]
            i += 1
        elif lst1[i] > lst2[x]:
            lst_all[j] = lst2[x]
            x += 1
        j+=1
    while i >= len1 and x <= len2:
        lst_all[j::] = lst2[x::]
        return lst_all
    while i > len1 and x > len2:
        return lst_all
    while i <= len1 and x >= len2:
        lst_all[j::] = lst1[i::]
        return lst_all

print(match2(lst_all, lst1, lst2))


""" for j in range(len(lst_all)):
    if i < len1 and x < len2:
        if lst1[i] <= lst2[x]:
            lst_all[j] = lst1[i]
            i += 1
        elif lst1[i] > lst2[x]:
            lst_all[j] = lst2[x]
            x += 1
    elif i >= len1 and x <= len2:
        lst_all[j::] = lst2[x::]
        return lst_all
    elif i > len1 and x > len2:
        return lst_all
    elif i <= len1 and x >= len2:
        lst_all[j::] = lst1[i::]
        return lst_all """