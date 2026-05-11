from collections import Counter

word1 = input("Введіть перше слово: ")
word2 = input("Введіть друге слово: ")

count1 = Counter(word1)
count2 = Counter(word2)

can_form = True
for letter in count2:
    if count2[letter] > count1.get(letter, 0):
        can_form = False
        break

# Виведення результату
if can_form:
    print("Можна скласти друге слово з букв першого.")
else:
    print("Не можна скласти друге слово з букв першого.")
