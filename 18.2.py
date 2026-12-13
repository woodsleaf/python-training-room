secret_password = "python123"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    user_input = input("Введите пароль: ")
    attempts += 1
    
    if user_input == secret_password:
        print("Доступ разрешён!")
        break
    
    print(f"Неверный пароль. Осталось попыток: {max_attempts - attempts}")
else:
    print("Превышено количество попыток. Доступ заблокирован.")