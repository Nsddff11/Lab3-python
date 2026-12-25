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


def update_car(data):
    model = input("Введіть назву моделі для оновлення: ").strip()
    if model not in data:
        print(f"Помилка: модель '{model}' не знайдено.")
        return
    try:
        price = float(input("Нова вартість ($): "))
        age = int(input("Новий вік (років): "))
        if price <= 0 or age < 0:
            raise ValueError("Вартість має бути > 0, а вік >= 0.")
        data[model] = (price, age)
        print(f"Дані для '{model}' оновлено.")
    except ValueError as e:
        print(f"Помилка введення: {e}")


def find_min_max_price(data):
    if not data:
        print("Словник порожній.")
        return
    min_model = min(data, key=lambda m: data[m][0])
    max_model = max(data, key=lambda m: data[m][0])
    print(f"Найдешевше авто: {min_model} — {data[min_model][0]} $ ({data[min_model][1]} р.)")
    print(f"Найдорожче авто: {max_model} — {data[max_model][0]} $ ({data[max_model][1]} р.)")


def filter_by_max_age(data):
    try:
        max_age = int(input("Введіть максимальний вік авто (років): "))
        if max_age < 0:
            raise ValueError("Вік не може бути від'ємним.")
    except ValueError as e:
        print(f"Помилка введення: {e}")
        return

    filtered = {m: v for m, v in data.items() if v[1] <= max_age}
    if not filtered:
        print(f"Автомобілів віком до {max_age} років не знайдено.")
        return
    print_all(filtered)


def average_age(data):
    if not data:
        print("Словник порожній.")
        return
    avg = sum(age for _, age in data.values()) / len(data)
    print(f"Середній вік усіх авто: {avg:.2f} р.")


def main():
    while True:
        print("\nМеню:")
        print("1 - Вивести всі записи")
        print("2 - Додати автомобіль")
        print("3 - Видалити автомобіль")
        print("4 - Вивести записи за відсортованими ключами")
        print("5 - Середня вартість авто віком > 6 років")
        print("6 - Оновити дані автомобіля")
        print("7 - Найдорожче та найдешевше авто")
        print("8 - Фільтр за максимальним віком")
        print("9 - Середній вік усіх авто")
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
        elif choice == "6":
            update_car(cars)
        elif choice == "7":
            find_min_max_price(cars)
        elif choice == "8":
            filter_by_max_age(cars)
        elif choice == "9":
            average_age(cars)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    main()