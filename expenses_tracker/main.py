from expenses import (
    add_expense,
    show_expense,
    total_expenses,
    delete_expenses,
    filter_by_category,
)


def show_menu():
    print("1 - Добавить трату")
    print("2 - Показать все траты")
    print("3 - Общая сумма расходов")
    print("4 - Фильтр по категориям")
    print("5 - Удалить трату")
    print("0 - Выход")


def main():
    show_menu()
    expenses = []
    while True:
        command = input("Выберите команду из меню: ").strip().lower()
        if command == "1":
            add_expense(expenses)
        elif command == "2":
            show_expense(expenses)
        elif command == "3":
            total_expenses(expenses)
        elif command == "4":
            filter_by_category(expenses)
        elif command == "5":
            delete_expenses(expenses)
        elif command == "0":
            print("Программа завершила работу")
            return
        else:
            print("Такой команды в меню не существует")


if __name__ == "__main__":
    main()
