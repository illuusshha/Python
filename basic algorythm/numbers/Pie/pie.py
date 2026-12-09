import random
def pie():
    count = 0
    countall = 0
    for i in range(1000000000):
        x = random.uniform(0.0, 1.0)
        y = random.uniform(0.0, 1.0)
        countall += 1
        if x*x + y*y <= 1:
            count += 1
    return 4*(count/countall)

print(pie())

