from random import randint
secret = randint(1, 100)
guess = int(input("Угадайте число от 1 до 100: "))
while guess != secret:
    if guess > secret:
        print("Меньше")
    else:
        print("Больше")
    guess = int(input("Попробуйте снова: "))
print("Угадал")
