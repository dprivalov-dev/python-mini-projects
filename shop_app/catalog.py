products = [
    {"title": "Клавиатура", "category": "Электроника", "price": 3500, "stock": 5},
    {"title": "Ноутбук", "category": "Электроника", "price": 60000, "stock": 3},
    {"title": "Ручка", "category": "Принадлежности", "price": 10, "stock": 50},
    {"title": "Карандаш", "category": "Принадлежности", "price": 8, "stock": 60},
    {"title": "Кофе", "category": "Напитки", "price": 600, "stock": 12},
    {"title": "Чай в пакетиках", "category": "Напитки", "price": 90, "stock": 23},
]


def show_catalog(products):
    for index, product in enumerate(products, start=1):
        print(
            f"{index}. {product['title']} ({product['category']}) - {product['price']}руб. | Остаток: {product['stock']}шт."
        )


def filter_by_category(products):
    categories = {product["category"].lower() for product in products}
    print(f"Доступные категории: {', '.join(categories)}")
    title_of_category = input("Напишите название категории: ").strip().lower()
    if title_of_category in categories:
        for index, product in enumerate(products, start=1):
            if product["category"].lower() == title_of_category:
                print(
                    f"{index}. {product['title']} - {product['price']}руб. | Остаток: {product['stock']}шт."
                )
    else:
        print("Товары в этой категории не найдены")
