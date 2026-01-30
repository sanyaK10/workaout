numerosso = int(input("Скільки чисел ви хочете ввести? "))
num = int(input("Введіть число 1: "))
for i in range(1, numerosso):
    number = int(input(f"Введіть число {i + 1}: "))
    if number > num:
        num = number
print(num)