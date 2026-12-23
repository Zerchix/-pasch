fio = input("Введите ФИО через пробел: ").split()

formatted = " ".join([part.capitalize() for part in fio])
print(f"Добро пожаловать {formatted}")
