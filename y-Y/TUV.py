slovar = {}
for i in range(8):
    s = input()
    if s in slovar:
        slovar[s] += 1
    else:
        slovar[s] = 1
for i in slovar:
    print(i, ":", slovar[i])