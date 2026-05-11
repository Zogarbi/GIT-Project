import math

def s(x, e=1e-4):
    i = 1 #номер члена ряду(лічильник ітерації)
    t = 1 #початкове значення
    r = 0 #накопичувач суми ряду
    while abs(t) > e:
        t = (i**2 * x**i + 1) / (math.factorial(i) + i**2)
        r += t
        i += 1
    return r

for i in range(1, 11):
    x = math.pi * i / 10
    result = s(x)
    print(x, result)
