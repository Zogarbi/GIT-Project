students = {
    "KH123": {"name": "Ivan", "surname": "Petrenko", "year": 2, "grades": [4, 5, 3]},
    "KH124": {"name": "Oksana", "surname": "Ivanova", "year": 1, "grades": [5, 5, 4]},
    "KH125": {"name": "Andrii", "surname": "Petrenko", "year": 3, "grades": [3, 4, 4]},
    "KH126": {"name": "Olha", "surname": "Shevchenko", "year": 2, "grades": [5, 5, 5]},
}
print(students.values())
surname_count = {}
for s in students.values():
    surname = s["surname"]
    surname_count[surname] = surname_count.get(surname, 0) + 1

for surname, count in surname_count.items():
    if count > 1:
        print(f"Прізвище: {surname}, Кількість: {count}")
        for sid, data in students.items():
            if data["surname"] == surname:
                print(f"  ID: {sid}, Ім'я: {data['name']}, Рік: {data['year']}, Оцінки: {data['grades']}")
