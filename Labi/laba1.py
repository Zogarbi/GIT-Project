import sys
import math

x = int(sys.argv[1])
y = int(sys.argv[2])
z = int(sys.argv[3])

A = (2 * x + 4) / (5 * math.exp(y + z)) - (1/4) * math.sin(y)**2
print("А=", A)

B = (x + 3 * abs(x + y) + x**2) / (abs(x * y)**2 + x**2)
print("B=", B)

C = (math.sqrt(abs(x * y)) / (math.exp(x) + z)) + x * math.exp(2 * x / (y + z))
print("C=", C)

sum = (x + y + z) / 3
print("Середнє арифметичне", sum)

sum2 = x + y + z
print("Сума", sum2)

sum3 = x*y*z
print("Добуток", sum3)

sum4 = math.sqrt(x * y * z)
print("Середнє геометричне", sum4)

