numbers = input("Введите числа через пробел: ")
nums = list(map(int, numbers.split()))

# Предполагаем, что первое число — минимальное
min_num = nums[0]

# Проходим по остальным числам
for num in nums[1:]:
    if num < min_num:
        min_num = num

print(f"Самое маленькое число: {min_num}")