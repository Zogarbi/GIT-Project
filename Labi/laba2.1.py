import math

# Введення x та обчислення y
x = float(input("x = "))

if x < -1:
    # Перевірка, щоб не було ділення на нуль і sqrt не отримав від'ємне
    val = math.sin(x) / math.exp(x + math.pi)
    if val < 0:
        print("Неможливо обчислити sqrt від від’ємного числа.")
        y = None
    else:
        y = math.pi + math.sqrt(val)
elif x < 0:
    y = math.cos(x)**2 + 1.2e-6
else:
    if x + 1 <= 0:
        print("Неможливо обчислити логарифм від непозитивного числа.")
        y = None
    else:
        y = math.sin(x)**2 * x**3 + x * math.log(x + 1)

if y is not None:
    print("y =", y)

# Введення даних прямокутників (x, y, ширина w, висота h)
r1 = list(map(float, input("Прямокутник 1 (x y w h): ").split()))
r2 = list(map(float, input("Прямокутник 2 (x y w h): ").split()))

# Перевірка чи r1 повністю всередині r2
inside = (r1[0] >= r2[0] and r1[1] >= r2[1] and
          r1[0] + r1[2] <= r2[0] + r2[2] and r1[1] + r1[3] <= r2[1] + r2[3])

# Перевірка чи прямокутники перетинаються
intersect = not (r1[0] + r1[2] <= r2[0] or r1[0] >= r2[0] + r2[2] or
                 r1[1] + r1[3] <= r2[1] or r1[1] >= r2[1] + r2[3])

print("Всередині?", inside)
print("Перетинаються?", intersect)

# Введення трьох сторін трикутника
a, b, c = map(float, input("Введіть 3 сторони трикутника ").split())

# Перевірка існування трикутника
if a + b > c and a + c > b and b + c > a:
    print("Трикутник можливий")
else:
    print("Не вийде трикутник")


