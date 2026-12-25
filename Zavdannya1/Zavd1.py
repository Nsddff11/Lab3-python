cars = {
    "Toyota Camry": (22000, 5),
    "Honda Accord": (18500, 7),
    "BMW 320i": (24000, 8),
    "Audi A4": (21000, 6),
    "Volkswagen Passat": (15500, 9),
    "Skoda Octavia": (14000, 7),
    "Mazda 6": (17000, 4),
    "Ford Focus": (11000, 10),
    "Hyundai Elantra": (16500, 3),
    "Mercedes C200": (27000, 8),
}


def print_all(data):
    if not data:
        print("Словник порожній.")
        return
    print(f"{'Модель':<22}{'Вартість ($)':<15}{'Вік (років)':<10}")
    print("-" * 47)
    for model, (price, age) in data.items():
        print(f"{model:<22}{price:<15}{age:<10}")


def add_car(data):
    model = input("Введіть назву моделі: ").strip()
    if not model:
        print("Помилка: назва не може бути порожньою.")
        return
    if model in data:
        print("Така модель уже є у словнику.")
        return
    try:
        price = float(input("Введіть вартість ($): "))
        age = int(input("Введіть вік (років): "))
        if price <= 0 or age < 0:
            raise ValueError("Вартість має бути > 0, а вік >= 0.")
        data[model] = (price, age)
        print(f"Модель '{model}' додано.")
    except ValueError as e:
        print(f"Помилка введення: {e}")


def delete_car(data):
    model = input("Введіть назву моделі для видалення: ").strip()
    try:
        del data[model]
        print(f"Модель '{model}' видалено.")
    except KeyError:
        print(f"Помилка: модель '{model}' не знайдено у словнику.")


def print_sorted(data):
    if not data:
        print("Словник порожній.")
        return
    print(f"{'Модель':<22}{'Вартість ($)':<15}{'Вік (років)':<10}")
    print("-" * 47)
    for model in sorted(data.keys()):
        price, age = data[model]
        print(f"{model:<22}{price:<15}{age:<10}")


def average_price_older_than_6(data):
    older_prices = [price for price, age in data.values() if age > 6]
    if not older_prices:
        print("Автомобілів віком понад 6 років не знайдено.")
        return
    avg = sum(older_prices) / len(older_prices)
    print(f"Кількість авто віком > 6 років: {len(older_prices)}")
    print(f"Середня вартість авто віком > 6 років: {avg:.2f} $")


def main():
    while True:
        print("\nМеню:")
        print("1 - Вивести всі записи")
        print("2 - Додати автомобіль")
        print("3 - Видалити автомобіль")
        print("4 - Вивести записи за відсортованими ключами")
        print("5 - Середня вартість авто віком > 6 років")
        print("0 - Вихід")

        choice = input("Ваш вибір: ").strip()
        if choice == "1":
            print_all(cars)
        elif choice == "2":
            add_car(cars)
        elif choice == "3":
            delete_car(cars)
        elif choice == "4":
            print_sorted(cars)
        elif choice == "5":
            average_price_older_than_6(cars)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    main()