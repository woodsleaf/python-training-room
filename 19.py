# 19
# sum input while not input 0, after break program and print sum all input numbers.
sum = 0
while True:
    num = int(input("Введите число: "))
    if num == 0:
        break
    print("Вы ввели:", num)
    sum = sum + num
    

print(f"Цикл завершён Sum = {sum}")