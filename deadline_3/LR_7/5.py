import math

data = input("Введите выражение (число1 знак число2): ").split()

a = float(data[0])
op = data[1]
b = float(data[2]) if len(data) > 2 else 0

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b if b != 0 else "Деление на ноль")
elif op == "%":
    print(a % b)
elif op == "//":
    print(a // b)
elif op == "**":
    print(a ** b)
elif op == "%%":
    print(a * b / 100)
elif op == "/**":
    print(math.sqrt(a))
else:
    print("Неизвестная операция")
