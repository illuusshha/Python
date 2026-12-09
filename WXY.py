s = input()
s1 = input()
def printer(s,s1):
    lst = ""
    if len(s)==len(s1):
        for i in range(len(s)):
            lst+=(s[i])
            lst+=(s1[i])
    elif len(s)>len(s1):
        for i in range(len(s1)):
            lst+=(s[i])
            lst+=(s1[i])
        lst+=s[len(s1)::]
    else:
        for i in range(len(s)):
            lst+=(s[i])
            lst+=(s1[i])
        lst+=s1[len(s)::]
    return lst
print(printer(s,s1))
