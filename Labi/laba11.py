import random

def input_vector(): return list(map(int, input("Введіть числа через пробіл: ").split()))
def fill_vector_random(n, a, b): return [random.randint(a, b) for _ in range(n)]
def read_vector_from_file(filename): return list(map(int, open(filename).read().split()))
def min_max_vector(v): return min(v), max(v)

def longest_increasing_subseq(v):
    best, curr = [], []
    for i in v:
        if not curr or i > curr[-1]: curr.append(i)
        else:
            if len(curr) > len(best): best = curr
            curr = [i]
    if len(curr) > len(best): best = curr
    print("Найдовша зростаюча послідовність:", best)
    return best

def write_vector_to_file(v, filename): open(filename, 'w').write(' '.join(map(str, v)))

if __name__ == "__main__":
    choice = input("1 - Ввести вручну\n2 - Згенерувати випадковий\n3 - Зчитати з файлу\nВаш вибір: ")
    if choice == '1':
        vec = input_vector()
    elif choice == '2':
        n, a, b = map(int, input("Кількість, мінімум, максимум через пробіл: ").split())
        vec = fill_vector_random(n, a, b)
    elif choice == '3':
        vec = read_vector_from_file(input("Ім'я файлу: "))
    else:
        print("Невірний вибір.")
        exit()

    print("Ваш вектор:", vec)
    print(f"Мінімум: {min(vec)}, Максимум: {max(vec)}")

    subseq = longest_increasing_subseq(vec)

    write_vector_to_file(subseq, input("Ім'я файлу для збереження: "))
    print("Збережено у файл.")
