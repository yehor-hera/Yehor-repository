        # ex. 8.1.1.
# seasons = ("зима", "весна", "літо", "осінь")
# print(seasons)
# print(len(seasons))

        # ex. 8.1.2.
# favorite_movie = ("Інтерстеллар",)
# print(favorite_movie)
# print(type(favorite_movie))

        # ex. 8.1.3.
# prices = (120, 85, 240, 60)
# print(prices[0])
# print(prices[-1])
# print(max(prices))
# print(sum(prices))

        # ex. 8.1.4.
# grades = (9, 11, 7, 12, 11, 11)
# print("Кількість 11:", grades.count(11))
# print("Позиція першої 12:", grades.index(12))

        # ex. 8.1.5.
# route = ("Київ", "Житомир", "Рівне", "Львів")
# for index, city in enumerate(route, start=1):
#     print(f"{index}. {city}")

            # ex. 8.2.1.
# rgb = (255, 128, 0)
# new_rgb = (rgb[0], 200, *rgb[2:])
# print(new_rgb)

            # ex. 8.2.2.
# team = ("Андрій", "Марія")
# updated_team = team + ("Тарас",)
# print(updated_team)

            # ex. 8.2.3.
# temps = (12, 8, 15, 10)
# sorted_temps = tuple(sorted(temps))
# print(sorted_temps)

            # ex. 8.2.5.
# products = ("хліб", "сир", "молоко")
# temp_list = list(products)
# temp_list.remove("сир")
# updated_products = tuple(temp_list)
# print(updated_products)

            # ex. 8.3.1.
# city = ("Одеса", "Чорне море", 1794)
# name, sea, founded = city
# print(f"{name}: {sea}, засн. {founded}")

            # ex. 8.3.2.
# left = "ліво"
# right = "право"
# left, right = right, left
# print(left, right)

            # ex. 8.3.3.
# basket = [("хліб", 28), ("молоко", 42), ("сир", 95)]
# for item, price in basket:
#     print(f"{item}: {price} грн")

            # ex. 8.3.4.
# basket = [("хліб", 28), ("молоко", 42), ("сир", 95)]
# total = 0
# for item, price in basket:
#     total += price
# print(f"Разом: {total} грн")

            # ex. 8.3.5.
# room = (8, 5)
# width, length = room
# area = width * length
# perimeter = 2 * (width + length)
# print(f"Площа: {area} кв. м")
# print(f"Периметр: {perimeter} м")

            # ex. 8.3.6.
# a = 1
# b = 2
# c = 3
# a, b, c = b, c, a
# print(a, b, c)

            # ex. 8.4.1.
days = 45
weeks, rem_days = divmod(days, 7)
print(f"{weeks} тижнів і {rem_days} дні")