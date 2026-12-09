from collections import *
s=input()
def is_valid_skobki(s):
    skobki = ["(", "[", "{"]
    skobki2 = [")", "]", "}"]
    lst = []
    if len(s) == 1:
        return False
    for i in s:
        if i in skobki:
            lst.append(i)
        elif i in skobki2:
            if len(lst) == 0:
                return False
            elif lst[-1] != skobki[skobki2.index(i)]:
                return False
            else:
                lst.pop()
    if len(lst) == 0:
        return True
    else:
        return False
print(is_valid_skobki(s))


