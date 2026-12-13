sum_positive = 0

for i in range(5):
    num = int(input(f"Введите число {i + 1}: "))
    if num > 0:
        sum_positive += num

print(f"Сумма положительных чисел: {sum_positive}")