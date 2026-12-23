students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 19, 4.8),
    ("Иван", 20, 3.9),
    ("Елена", 23, 4.1),
]

print("Студенты старше 20 лет:")
for name, age, avg in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {avg}")

best = max(students, key=lambda s: s[2])
print(f"\nЛучший студент: {best[0]}, средний балл: {best[2]}")

sorted_students = sorted(students, key=lambda s: s[0])
print("\nОтсортированные по имени:")
for name, age, avg in sorted_students:
    print(f"- {name} ({age}), средний балл: {avg}")
