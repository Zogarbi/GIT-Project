import math

a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))
x_start = float(input("Введіть початок інтервалу x: "))
x_end = float(input("Введіть кінець інтервалу x: "))
step = float(input("Введіть крок: "))

x = x_start
values = []

while x <= x_end:
    if x < 5 and c != 0:
        F = -a * x**2 - b
    elif x > 5 and c == 0:
        F = (x - a) / x
    else:
        F = -x / c

    values.append(F)
    print(f"x = {x:.2f}, F(x) = {F:.4f}")
    x += step

average_F = sum(values) / len(values)

max_F = max(values)
average_deviation = sum([abs(max_F - val) for val in values]) / len(values)

print(f"\nСереднє значення функції F: {average_F:.4f}")
print(f"Середнє відхилення від максимального значення: {average_deviation:.4f}")

