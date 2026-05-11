def count_even_numbers(file_name):
    with open(file_name, "r") as file:
        content = file.read()

    numbers = content.split()
    even_count = 0

    for num in numbers:
        if int(num) % 2 == 0:
            even_count += 1

    return even_count

file_name = "data.txt"
result = count_even_numbers(file_name)
print(result)
