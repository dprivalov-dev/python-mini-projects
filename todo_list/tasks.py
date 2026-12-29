def add_task(tasks):
    new_task = input("Введите название новой задачи: ").strip()
    if not new_task:
        print("Задача не может быть пустой")
    else:
        tasks.append({"title": new_task, "done": False})
        print("Задача добавлена")


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст")
        return
    for index, task in enumerate(tasks, start=1):
        if not task["done"]:
            print(f"{index}. [ ] {task['title']}")
        else:
            print(f"{index}. [x] {task['title']}")


def complete_task(tasks):
    if not tasks:
        print("Список задач пуст")
        return
    show_tasks(tasks)
    finish_ind = get_task_index(tasks)
    if finish_ind is None:
        return
    tasks[finish_ind]["done"] = True
    print(f"Задача {tasks[finish_ind]['title']} была выполнена")


def delete_task(tasks):
    if not tasks:
        print("Список задач пуст")
        return
    show_tasks(tasks)
    del_ind = get_task_index(tasks)
    if del_ind is None:
        return
    res = tasks.pop(del_ind)
    print(f"Задача {res['title']} была удалена")


def get_task_index(tasks):
    enter_the_index = input("Введите номер задачи: ").strip()
    if not enter_the_index.isdigit():
        print("Введите корректное число")
        return
    enter_the_index = int(enter_the_index)
    if not 1 <= enter_the_index <= len(tasks):
        print("Задачи с таким номером нет")
        return
    return enter_the_index - 1


def filter_not_finish_tasks(tasks):
    if not tasks:
        print('Список задач пуст')
        return
    print('Список невыполненных задач: ')
    for i, g in enumerate(tasks, start=1):
        if  not g['done']:
            print(f'{i}. {g['title']} не была выполнена')
    
