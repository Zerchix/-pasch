text = input("Введите текст: ")
word = input("Введите слово: ")

if word in text:
    print(f"Слово '{word}' найдено {text.count(word)} раз(а)")
else:
    print(f"Слово '{word}' не найдено")
