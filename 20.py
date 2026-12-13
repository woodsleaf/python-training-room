# 20
# print small number from user input n nymbers.
small = 9999
while True:
    num = int(input("Введите число: "))
    if num < small:
        small = num
    print(f"Вы ввели: {num}, теперь small = {small}")
