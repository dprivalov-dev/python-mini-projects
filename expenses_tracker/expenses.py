def add_expense(expenses):
    title_of_expense = input("Введите название траты: ").strip()
    if not title_of_expense:
        print("Название траты не может быть пустым")
        return
    category_of_expense = input("Введите категорию траты: ").strip()
    if not category_of_expense:
        print("Название категории не может быть пустым")
        return
    sum_of_expense = input("Введите сумму траты: ").strip()
    if not sum_of_expense.isdigit():
        print("Введите корректную сумму")
        return
    sum_of_expense = int(sum_of_expense)
    if not sum_of_expense > 0:
        print("Сумма не может принимать отрицательные и нулевые значения")
        return
    expenses.append(
        {
            "title": title_of_expense,
            "category": category_of_expense,
            "amount": sum_of_expense,
        }
    )
    print(
        f"Трата: {title_of_expense} с суммой: {sum_of_expense} руб. была добавлена в список расходов"
    )


def show_expense(expenses):
    if not expenses:
        print("Список расходов пуст")
        return
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['title']} ({expense['category']}) - {expense['amount']} руб."
        )


def total_expenses(expenses):
    if not expenses:
        print("Список расходов пуст")
        return
    total_sum_of_expenses = sum(expense["amount"] for expense in expenses)
    print(f"Общая сумма всех расходов: {total_sum_of_expenses} руб.")


def filter_by_category(expenses):
    if not expenses:
        print("Список расходов пуст")
        return
    title_of_category = (
        input("Введите название категории для фильтрации: ").strip().lower()
    )
    flag_of_found_category = False
    for index, expense in enumerate(expenses, start=1):
        if expense["category"].lower() == title_of_category:
            flag_of_found_category = True
            print(f"{index}. {expense['title']} - {expense['amount']} руб.")
    if not flag_of_found_category:
        print("Такой категории расходов нет в списке расходов")


def delete_expenses(expenses):
    if not expenses:
        print("Список расходов пуст")
        return
    show_expense(expenses)
    number_of_expense = input("Введите номер траты, которую хотите удалить: ").strip()
    if not number_of_expense.isdigit():
        print("Введите корректный номер траты")
        return
    number_of_expense = int(number_of_expense)
    if not 1 <= number_of_expense <= len(expenses):
        print("Такого номера траты в списке расходов нет")
        return
    removed = expenses.pop(number_of_expense - 1)
    print(f"Трата: {removed['title']} была удалена из списка расходов")
