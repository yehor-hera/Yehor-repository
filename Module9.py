        # ex. 9.1.1.
# capitals = {"Україна": "Київ", "Франція": "Париж", "Японія": "Токіо"}
# print(capitals["Франція"])

        # ex. 9.1.2.
# book = {
#     "title": "Кобзар",
#     "author": "Тарас Шевченко",
#     "year": 1840,
# }
# print(f"«{book['title']}», {book['author']}, {book['year']}")

        # ex. 9.1.3.
# stock = {"яблука": 50, "груші": 0}
# print(stock.get("банани", 0))

        # ex. 9.1.4.
# print(len({"a": 1, "b": 2, "a": 3}))

        # ex. 9.1.5.
# weather = {"Київ": 5, "Львів": 3, "Одеса": 9}
# city = input("Місто: ")
# temp = weather.get(city, "немає даних")
# print(f"Температура: {temp}")

        # ex. 9.2.1.
# prices = {"кава": 45, "чай": 30}
# prices["какао"] = 50  # Додаємо новий ключ і значення
# prices["кава"] = 48   # Змінюємо значення наявного ключа
# print(prices)

        # ex. 9.2.2.
# team = {
#     "воротар": "Андрій",
#     "захисник": "Богдан",
#     "нападник": "Віктор",
# }

# removed_player = team.pop("захисник")
# print(f"Видалено: {removed_player}")
# print(team)

        # ex. 9.2.3.
# lessons = {"пн": "математика", "вт": "історія"}
# if "ср" in lessons:
#     print("Є урок")
# else:
#     print("Вихідний")

        # ex. 9.2.4.
# scores = {"Оля": 120, "Марко": 95}
# scores["Марко"] += 30
# print(scores)

        # ex. 9.2.5.
# loot = [("зілля", 2), ("меч", 1), ("зілля", 3)]
# inventory = {}
# for item, qty in loot:
#     inventory[item] = inventory.get(item, 0) + qty
# print(inventory)

        # ex. 9.3.1.
# weather = {"Київ": 5, "Львів": 3, "Харків": 1}
# for city, temp in weather.items():
#     print(f"{city}: {temp}°C")

        # ex. 9.3.2.
# order = {"піца": 220, "кола": 45, "салат": 120}
# total = sum(order.values())
# print(f"Разом: {total} грн")    

        # ex. 9.3.3.
# order = {"піца": 220, "кола": 45, "салат": 120}
# print(", ".join(order.keys()))

        # ex. 9.3.4.
# marks = {"Оля": 12, "Тарас": 7, "Віра": 10, "Денис": 9}
# for name, mark in marks.items():
#     if mark >= 10:
#         print(name)

        # ex. 9.3.5.
# prices = {"ручка": 18, "зошит": 25, "олівець": 12, "гумка": 8}
# cheapest_item, cheapest_price = min(prices.items(), key=lambda item: item[1])
# print(f"Найдешевше: {cheapest_item} — {cheapest_price} грн")

        # ex. 9.3.6.
# prices = {"кава": 50, "чай": 30}
# updated_prices = {item: round(price * 1.1) for item, price in prices.items()}
# print(updated_prices)

        # ex. 9.4.1.
# word = "ананас"
# counts = {}
# for char in word:
#     counts[char] = counts.get(char, 0) + 1
# print(counts)

        # ex. 9.4.2.
# votes = ["Мавка", "Дюна", "Мавка", "Шрек", "Мавка", "Дюна"]
# counts = {}
# for movie in votes:
#     counts[movie] = counts.get(movie, 0) + 1
# print(counts)

        # ex. 9.4.3.
# marks = [8, 10, 8, 12, 10, 8]
# counts = {}
# for mark in marks:
#     counts[mark] = counts.get(mark, 0) + 1
# for mark, count in counts.items():
#     print(f"{mark}: {count}")

        # ex. 9.4.4.
# numbers = [3, 8, 5, 12, 7, 6, 1]
# counts = {"парні": 0, "непарні": 0}
# for num in numbers:
#     if num % 2 == 0:
#         counts["парні"] += 1
#     else:
#         counts["непарні"] += 1
# print(counts)

        # ex. 9.4.5.
# text = "так ні так так може ні"
# counts = {}
# for word in text.split():
#     counts[word] = counts.get(word, 0) + 1
# top_word, top_count = max(counts.items(), key=lambda item: item[1])
# print(f"Найчастіше: {top_word} ({top_count})")

        # ex. 9.4.6.
# expenses = [("пн", 120), ("вт", 80), ("пн", 45), ("ср", 200), ("вт", 20)]
# totals = {}
# for day, amount in expenses:
#     totals[day] = totals.get(day, 0) + amount
# print(totals)

        # ex. 9.5.1.
# shop = {"name": "Продуктовий", "products": ["хліб", "молоко", "сир"]}
# second_product = shop["products"][1]
# products_count = len(shop["products"])
# print(f"Другий товар: {second_product}")
# print(f"Кількість товарів: {products_count}")

        # ex. 9.5.2.
# prices = {
#     "біля дому": {"молоко": 45, "хліб": 30},
#     "супермаркет": {"молоко": 41, "хліб": 28},
# }
# for shop_name, items in prices.items():
#     milk_price = items["молоко"]
#     print(f"{shop_name}: молоко {milk_price} грн")

           # ex. 9.5.3. 
# journal = {"Оля": {"математика": 12, "історія": 10}}
# journal["Віра"] = {"математика": 11, "історія": 12}
# print(journal["Віра"]["історія"])

           # ex. 9.5.4.
# products = [
#     {"name": "Навушники", "in_stock": True},
#     {"name": "Мишка", "in_stock": False},
#     {"name": "Клавіатура", "in_stock": True},
# for item in products:
#     if item["in_stock"]:
#         print(item["name"])

              # ex. 9.5.5.
# cart = [
#     {"name": "Зошит", "price": 25, "qty": 4},
#     {"name": "Ручка", "price": 18, "qty": 3},
#     {"name": "Рюкзак", "price": 650, "qty": 1},
# # ]
# total = sum(item["price"] * item["qty"] for item in cart)
# print(f"Разом: {total} грн")

              # ex. 9.5.6.
# marks = {"Оля": [10, 12, 11], "Тарас": [9, 8, 10]}
# for student, scores in marks.items():
#     avg = sum(scores) / len(scores)
#     print(f"{student}: {avg}")

              # ex. 9.6.1.
# cubes = {n: n ** 3 for n in range(1, 5)}
# print(cubes)

              # ex. 9.6.2.
# cities = ["Київ", "Львів", "Ужгород"]
# name_lengths = {city: len(city) for city in cities}
# print(name_lengths)

              # ex. 9.6.3.
# items = {"навушники": 450, "чохол": 90, "кабель": 120, "плівка": 60}
# cheap_items = {name: price for name, price in items.items() if price < 100}
# print(cheap_items)

              # ex. 9.6.4.
# grades = {"Тарас": 9, "Анна": 12, "Мирон": 10}
# for name in sorted(grades):
#     print(f"{name} {grades[name]}")

              # ex. 9.6.5.
# standings = {"Динамо": 25, "Шахтар": 28, "Зоря": 19, "Дніпро": 22}
# ranked = sorted(standings.items(), key=lambda item: item[1], reverse=True)
# for place, (team, points) in enumerate(ranked, start=1):
#     print(f"{place}. {team} — {points}")

              # ex. 9.6.6.
# prices_eur = {"кава": 2.5, "сендвіч": 4.0}
# rate = 44
# prices_uah = {item: round(price * rate) for item, price in prices_eur.items()}
# print(prices_uah)

              # ex. 9.7.1.
# profile = {"name": "Тарас", "age": 16}
# profile.update({"age": 17, "city": "Дніпро"})
# print(profile)

              # ex. 9.7.2.
# first = {"lang": "en"}
# second = {}
# first.setdefault("lang", "uk")
# second.setdefault("lang", "uk")
# print(first)
# print(second)

              # ex. 9.7.3.
# cart = {"яблука": 2, "банани": 3}
# cart_copy = cart.copy()
# cart_copy["яблука"] = 5
# print("Оригінал:", cart)
# print("Копія:", cart_copy)

              # ex. 9.7.4.
# words = ["сон", "день", "ніч", "ранок", "вечір", "обід"]
# grouped = {}
# for word in words:
#     grouped.setdefault(len(word), []).append(word)
# print(grouped)

              # ex. 9.7.5.
# shop1 = {"хліб": 40, "молоко": 25}
# shop2 = {"молоко": 30, "сир": 12}
# total_sales = shop1.copy()
# for item, qty in shop2.items():
#     total_sales[item] = total_sales.get(item, 0) + qty
# print("Загальні продажі:", total_sales)
# print("shop1 без змін:", shop1)