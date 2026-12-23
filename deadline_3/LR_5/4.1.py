text = input("Введите текст: ").lower()
words = set(text.split())

print(f"Уникальные слова: {len(words)}")

long_words = {w for w in words if len(w) > 5}
print(f"Длинные слова: {long_words}")

has_keywords = "python" in words or "programming" in words
print(f"Найдены ключевые слова: {has_keywords}")
