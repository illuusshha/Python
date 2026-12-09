moneta = int(input("кол-во монет всего: "))
if moneta <= 0:
    print("так нельзя")
elif moneta > 0 and moneta < 3:
    print("беру все монеты")
else:
    while moneta > 0:
        if moneta % 3 == 0:
            x = int(input("твой ход: "))
            moneta -= x
            if x == 1:
                print("всего монет:", moneta,  "    мой ход, беру две монеты")
                moneta -= 2
                print("теперь монет: ", moneta)
            if x == 2:
                print("мой ход, беру одну монету")
                moneta -= 1
                print("теперь монет: ", moneta)
            elif x != 1 and x != 2 and x != 0:
                print("так ходить нельзя")
        elif moneta % 3 == 2:
            print("мой ход, беру две монеты")
            moneta -= 2
            print("всего монет: ", moneta)
        elif moneta % 3 == 1:
            print("мой ход, беру одну монету")
            moneta -= 1
            print ("всего монет: ", moneta)
print("Я выиграл")