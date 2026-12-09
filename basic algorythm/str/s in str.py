str = input()
s = input()
"""
count = 0
if s in str:
    for i in range(len(str)):
        if str[i:len(s)+i] == s:
            count += 1
            str = str[len(s)+i-1::]
print(count)
"""
print(str.count(s))