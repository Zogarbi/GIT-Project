import random

# 1-2: Найбільший елемент і його індекси
lst = [3, 7, 2, 9, 4]
print("[1-2]", max(lst), lst.index(max(lst)), max(enumerate(lst), key=lambda x: x[1])[0])

# 3: Сума елементів вектора
print("[3]", sum([1.2, 3.5, 4.1, 2.3]))

# 4-5: Матриця: мінімум + симетрія
N = 3
m = [[random.uniform(-10, 10) for _ in range(N)] for _ in range(N)]
print("[4-5] min:", min(min(r) for r in m), "sym:", all(m[i][j] == m[j][i] for i in range(N) for j in range(N)))
[print(r) for r in m]

# 6: Квадрати до мін. від’ємного
a = [0.5, 0.3, -0.2, 0.6]
i = next((i for i, x in enumerate(a) if x < 0), -1)
print("[6]", [x**2 if j < i else x for j, x in enumerate(a)] if i != -1 else a)

# 7: Якщо не спадає — замінити від’ємні на 99
b = [5, 3, -2, 7, 1, -5]
print("[7]", [99 if x < 0 else x for x in b] if any(b[i] <= b[i+1] for i in range(len(b)-1)) else b)

# 8: Від’ємні спочатку
c = [3, -2, 5, -7, 0, 4, -1]
print("[8]", [x for x in c if x < 0] + [x for x in c if x >= 0])

# 9: random demo
random.seed()
d = [1, 2, 3, 4, 5]
random.shuffle(d)
print("[9]", random.random(), random.randint(1, 10), random.uniform(1.0, 5.0), d)

