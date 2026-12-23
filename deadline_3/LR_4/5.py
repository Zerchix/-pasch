import string
from collections import Counter

print("Введите текст (пустая строка — завершение):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines)
cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
words = cleaned.split()

longest = max(words, key=len)
shortest = min(words, key=len)
avg_length = sum(len(w) for w in words) / len(words)
top_5 = Counter(words).most_common(5)

print(f"\nСамое длинное слово: {longest}")
print(f"Самое короткое слово: {shortest}")
print(f"Средняя длина: {avg_length:.1f}")
print(f"Топ-5 слов: {top_5}")
