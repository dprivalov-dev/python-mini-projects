from catalog import products, show_catalog, filter_by_category
from cart import add_to_cart, show_cart, remove_from_cart, checkout


def show_menu():
    print("1 - Показать каталог")
    print("2 - Фильтр по категории")
    print("3 - Добавить товар в корзину")
    print("4 - Показать корзину")
    print("5 - Удалить товар из корзины")
    print("6 - Оформить заказ")
    print("0 - Завершить работу")


def main():
    show_menu()
    cart = []
    while True:
        answer = input("Выберите действие: ").strip()
        if answer == "1":
            show_catalog(products)
        elif answer == "2":
            filter_by_category(products)
        elif answer == "3":
            add_to_cart(products, cart)
        elif answer == "4":
            show_cart(cart)
        elif answer == "5":
            remove_from_cart(cart)
        elif answer == "6":
            checkout(products, cart)
        elif answer == "0":
            break
        else:
            print("Такой команды нет, выберите другую команду")


if __name__ == "__main__":
    main()
