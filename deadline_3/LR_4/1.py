grades = []

for _ in range(5):
    grades.append(int(input("Введите оценку (1-5): ")))

print(f"Текущие оценки: {grades}")

grades.pop(0)
grades.pop()

average = sum(grades) / len(grades)
print(f"Средний балл: {average}")
print(f"Итоговые оценки: {grades}")
