import math

def calculate_A(x, y, z):
    return (2*x + 4) / (5 * math.exp(y + z)) - (1/4) * math.sin(y)**2

def calculate_B(x, y):
    numerator = x + 3 * abs(x + y) + x**2
    denominator = (abs(x * y))**2 + x**2
    return numerator / denominator

def calculate_C(x, y, z):
    term1 = math.sqrt(x * y) / (math.exp(x) + z)
    term2 = x * math.exp((2*x) / (y + z))
    return term1 + term2

if __name__ == "__main__":
    x = float(input("Enter x: "))
    y = float(input("Enter y: "))
    z = float(input("Enter z: "))
    
    A = calculate_A(x, y, z)
    B = calculate_B(x, y)
    C = calculate_C(x, y, z)
    
    print(f"A = {A}")
    print(f"B = {B}")
    print(f"C = {C}")
