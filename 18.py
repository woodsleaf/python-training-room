secret_password = "python123"

while True:
    user_input = input("Введите пароль: ")
    if user_input == secret_password:
        print("Доступ разрешён!")
        break
    print("Неверный пароль, попробуйте снова.")