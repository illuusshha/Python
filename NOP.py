x = input()
y = input()
def are_anagrama(x, y):
    for j in x:
        for i in y:
            if j not in y or i not in x:
                return False
    return True
print(are_anagrama(x,y))