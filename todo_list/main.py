from tasks import add_task, show_tasks, complete_task, delete_task, filter_not_finish_tasks


def show_menu():
    print("1 - Показать задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить выполненной")
    print("4 - Удалить задачу")
    print('5 - Показать невыполненные задачи')
    print("0 - Выход")


def main():
    show_menu()
    tasks = []
    while True:
        choice_command = input("Выберите действие от 0 до 5: ").strip()
        if choice_command == "0":
            print("До встречи!")
            break
        elif choice_command == "1":
            show_tasks(tasks)
        elif choice_command == "2":
            add_task(tasks)
        elif choice_command == "3":
            complete_task(tasks)
        elif choice_command == "4":
            delete_task(tasks)
        elif choice_command == '5':
            filter_not_finish_tasks(tasks)
        else:
            print("Такой команды нет")


if __name__ == "__main__":
    main()
