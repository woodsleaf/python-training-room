n = int(input("Введите количество чисел N: "))
numbers = list(map(int, input(f"Введите {n} чисел через пробел: ").split()))

print(f"Количество нулей: {numbers.count(0)}")