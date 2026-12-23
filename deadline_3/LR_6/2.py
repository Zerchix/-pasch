text = input("Введите произвольный текст: ")
replacements = input("Введите две строки через пробел: ").split()

old, new = replacements[0], replacements[1]
result = text.replace(old, new)
print(result)
