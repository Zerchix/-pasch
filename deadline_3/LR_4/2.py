numbers = [12, 45, 67, 23, 89, 34, 56, 78, 90, 15]

even_numbers = [n for n in numbers if n % 2 == 0]
greater_50 = [n for n in numbers if n > 50]

print(f"Исходный список: {numbers}")
print(f"Чётные числа: {even_numbers}")
print(f"Числа больше 50: {greater_50}")
