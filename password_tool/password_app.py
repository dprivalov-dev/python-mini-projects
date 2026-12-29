import random
import string


def show_menu():
    print("1 - Сгенерировать пароль")
    print("2 - Проверить пароль")
    print("0 - Выход")


def generate_password():
    length_of_password = input("Введите необходимую длину пароля: ")
    if not length_of_password.isdigit():
        print("Введите корректное число")
        return
    length_of_password = int(length_of_password)
    if not 1 <= length_of_password <= 32:
        print("Длина пароля выходит за пределы допустимого")
        return
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    chars = lower + upper
    answer_of_digit = input("Добавлять ли цифры в пароль? (да/нет): ").strip().lower()
    if answer_of_digit == "да":
        digits = string.digits
        chars += digits
    answer_of_symbols = (
        input("Добавлять ли спецсимволы в пароль? (да/нет): ").strip().lower()
    )
    if answer_of_symbols == "да":
        symbols = string.punctuation
        chars += symbols
    result = []
    for _ in range(length_of_password):
        result.append(random.choice(chars))
    password = "".join(result)
    print(password)


def check_password():
    password = input("Введите пароль для проверки: ")
    score = 0
    if len(password) >= 8:
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(char.isupper() for char in password):
        score += 1
    if any(char in string.punctuation for char in password):
        score += 1
    if score in (0, 1):
        print("Слабый пароль")
    elif score in (2, 3):
        print("Средний пароль")
    else:
        print("Надежный пароль")


def main():
    show_menu()
    while True:
        choice_menu = input("Выберите действие из списка: ").strip()
        if choice_menu == "1":
            generate_password()
        elif choice_menu == "2":
            check_password()
        elif choice_menu == "0":
            break
        else:
            print("Такой команды меню не существует")


if __name__ == "__main__":
    main()
