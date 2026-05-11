
text = input("Введіть текст: ")

words = text.split()

word_count = len(words)

shortest_word = min(words, key=len) if words else ""

print("Кількість слів у тексті:", word_count)
print("Найкоротше слово:", shortest_word)
