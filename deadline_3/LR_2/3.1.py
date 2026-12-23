text = input("Введите текст: ")

letters = 0
digits = 0
punctuation = 0
spaces = 0

punctuation_chars = ".,!?:;"

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch in punctuation_chars:
        punctuation += 1
    elif ch == " ":
        spaces += 1

print(f"букв = {letters}")
print(f"цифр = {digits}")
print(f"знаков препинания = {punctuation}")
print(f"пробелов = {spaces}")
