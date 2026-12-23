count = int(input("Сколько чисел вы хотите ввести? "))
numbers = []

for i in range(1, count + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

max_num = max(numbers)
min_num = min(numbers)
avg = sum(numbers) / len(numbers)
above_avg = sum(1 for x in numbers if x > avg)

print("\nРезультаты:")
print(f"Максимальное: {max_num:g}")
print(f"Минимальное: {min_num:g}")
print(f"Среднее: {avg}")
print(f"Чисел больше среднего: {above_avg}")
