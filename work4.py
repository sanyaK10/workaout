import random
num = random.randint(1, 500)
spr = 0
print("Я загадав число від 1 до 500.")
print("Спробуйте вгадати! (Введіть 0, щоб вийти)")
while True:
    guess = int(input("Ваш варіант: "))
    if guess == 0:
        print("Гру завершено.")
        print("Кількість спроб:", spr)
        break
    attempts += 1
    if guess < num:
        print("Загадане число більше")
    elif guess > num:
        print("Загадане число менше")
    else:
        print("Вітаю ,ви вгадали число")
        print("Кількість спроб:", spr)
        break