s = input()
def is_valid(s):
    skobki = ["(","{","["]
    skobki2 = [")","}","]"]
    lst = []
    if len(s) == 0:
        return True
    if len(s) == 1:
        return False
    for i in range(len(s)):
        if s[i] in skobki:
            lst.append(s[i])
        elif s[i] in skobki2:
            if len(lst) == 0:
                return False
            elif lst[-1] != skobki[skobki2.index(s[i])]:
                return False
            else:
                lst.pop()
    if len(lst) == 0:
        return True
    else:
        return False
print(is_valid(s))