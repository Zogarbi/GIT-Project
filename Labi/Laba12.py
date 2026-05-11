def input_matrix(n):
    print(f"Введіть елементи матриці {n}x{n}:")
    return [[int(input(f"Елемент [{i+1},{j+1}]: ")) for j in range(n)] for i in range(n)]

def print_matrix(matrix):
    print("Матриця:")
    for row in matrix:
        print(' '.join(map(str, row)))

def multiply_matrix_by_number(matrix, num):
    return [[el * num for el in row] for row in matrix]

def multiply_row_by_number(matrix, i, a):
    matrix[i] = [el * a for el in matrix[i]]
    return matrix

def max_in_row(matrix, i):
    return max(matrix[i])

# --- Основна програма ---
if __name__ == "__main__":
    n = int(input("Введіть розмір квадратної матриці (n): "))
    matrix = input_matrix(n)

    print_matrix(matrix)

    num = int(input("\nВведіть число для множення всієї матриці: "))
    new_matrix = multiply_matrix_by_number(matrix, num)
    print("\nМатриця після множення на число:")
    print_matrix(new_matrix)

    i = int(input(f"\nВведіть номер рядка (0 до {n-1}) для множення: "))
    a = int(input("Введіть число для множення рядка: "))
    matrix = multiply_row_by_number(matrix, i, a)
    print(f"\nМатриця після множення рядка {i} на {a}:")
    print_matrix(matrix)

    max_el = max_in_row(matrix, i)
    print(f"\nНайбільший елемент у рядку {i}: {max_el}")
