n = int(input("Введите количество чисел N: "))
numbers = list(map(int, input(f"Введите {n} чисел через пробел: ").split()))

count_zeros = 0
for num in numbers:
    if num == 0:
        count_zeros += 1

print(f"Количество нулей: {count_zeros}")