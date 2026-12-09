p = input()
def is_pali(p):
    if p == str(p)[::-1]:
        return True
    else:
        return False
print(is_pali(p))