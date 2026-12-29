from catalog import show_catalog


def add_to_cart(products, cart):
    show_catalog(products)
    number_of_product = input(
        "Выберите номер товара для добавления в корзину: "
    ).strip()
    if not number_of_product.isdigit():
        print("Введите корректное число")
        return
    number_of_product = int(number_of_product)
    if not 1 <= number_of_product <= len(products):
        print("Товара с таким номером нет")
        return
    quantity_of_product = input(
        "Введите количество товара для добавления в корзину: "
    ).strip()
    if not quantity_of_product.isdigit():
        print("Введите корректное количество")
        return
    quantity_of_product = int(quantity_of_product)
    if quantity_of_product <= 0:
        print("Введите положительное число")
        return
    if products[number_of_product - 1]["stock"] < quantity_of_product:
        print("Такого количества товара на складе нет")
        return
    product = products[number_of_product - 1]
    for item in cart:
        if item["title"] == product["title"]:
            if item["quantity"] + quantity_of_product > product["stock"]:
                print("Количество товаров в корзине превышает количество на складе")
                return
            else:
                item["quantity"] += quantity_of_product
                print(f"Новое количество товара в корзине {item['quantity']}")
                return
    cart.append(
        {
            "title": product["title"],
            "price": product["price"],
            "quantity": quantity_of_product,
        }
    )
    print("Товар был добавлен в корзину")


def show_cart(cart):
    if not cart:
        print("Корзина пуста")
        return
    total = 0
    for index, item in enumerate(cart, start=1):
        item_total = item["price"] * item["quantity"]
        print(
            f"{index}. {item['title']} - {item['price']}руб. x {item['quantity']}шт. = {item_total}руб."
        )
        total = total + item_total
    print(f"Итого: {total}руб.")
    return total


def remove_from_cart(cart):
    if not cart:
        print('Корзина пуста')
        return
    show_cart(cart)
    number_in_cart = input('Введите номер товара, который хотите удалить из корзины: ').strip()
    if not number_in_cart.isdigit():
        print('Введите корректное число')
        return
    number_in_cart = int(number_in_cart)
    if not 1 <= number_in_cart <= len(cart):
        print('Товара с таким номером в корзине нет')
        return
    removed = cart.pop(number_in_cart - 1)
    print(f'товар {removed['title']} был удален из корзины')


def checkout(products, cart):
    if not cart:
        print('Корзина пуста')
        return
    total = show_cart(cart)
    promo = input('Введите промокод (или нажмите Enter, чтобы пропустить): ').strip().upper()
    if promo == 'SALE10':
        total = round(total * 0.9, 2)
        print(f'Новая стоимость корзины: {total}руб.')
    for item in cart:
        for product in products:
            if product['title'] == item['title']:
                product['stock'] -= item['quantity']
                break
    cart.clear()
    print(f'Итоговая стоимость заказа: {total}руб. Заказ оформлен успешно')


