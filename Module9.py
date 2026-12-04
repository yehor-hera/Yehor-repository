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

        # ex. 9.2.4.
loot = [("зілля", 2), ("меч", 1), ("зілля", 3)]
inventory = {}
for item, qty in loot:
    inventory[item] = inventory.get(item, 0) + qty
print(inventory)

        # ex. 9.3.1.
