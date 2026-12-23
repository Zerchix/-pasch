import string

word_stats = {}

while True:
    line = input()
    if line == "":
        break

    cleaned = line.lower().translate(
        str.maketrans("", "", string.punctuation)
    )

    for word in cleaned.split():
        word_stats[word] = word_stats.get(word, 0) + 1

print(f"Статистика слов: {word_stats}")
