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
# days = 45
# weeks, rem_days = divmod(days, 7)
# print(f"{weeks} тижнів і {rem_days} дні")

            # ex. 8.4.2.
# total_kopecks = 1375
# hryvnias, kopecks = divmod(total_kopecks, 100)
# print(f"{hryvnias} грн {kopecks} коп.")

            # ex. 8.4.3.
# grades = [(10, "Марко"), (12, "Віра"), (8, "Денис")]
# sorted_grades = sorted(grades, reverse=True)
# for score, name in sorted_grades:
#     print(f"{name} — {score}")

               # ex. 8.4.4.
# matches = [("Динамо", 3), ("Шахтар", 1), ("Карпати", 2)]
# best_team = ""
# max_goals = -1
# for team, goals in matches:
#     if goals > max_goals:
#         max_goals = goals
#         best_team = team
# print(f"Найбільше голів: {best_team} ({max_goals})") 

               # ex. 8.4.5.
# busy = {(0, 0), (2, 3), (4, 1)}
# cells_to_check = [(2, 3), (1, 1)]
# for cell in cells_to_check:
#     status = "Зайнято" if cell in busy else "Вільно"
#     print(f"{cell}: {status}")

               # ex. 8.5.1.
# numbers = [5, 3, 5, 1, 3, 5, 8]
# unique_numbers = set(numbers)
# count = len(unique_numbers)
# print(count)

               # ex. 8.5.2.
# cities = ["Харків", "Дніпро", "Харків", "Полтава", "Дніпро"]
# sorted_unique_cities = sorted(set(cities))
# print(sorted_unique_cities)

               # ex. 8.5.3.
# word = "паляниця"
# total_letters = len(word)
# unique_letters = len(set(word))
# print(f"Усього літер: {total_letters}")
# print(f"Різних літер: {unique_letters}")
# if unique_letters < total_letters:
#     print("Є повтори")
# else:
#     print("Без повторів")

               # ex. 8.5.4.
# members = {"Оля", "Марко", "Віра"}
# print("Марко" in members)
# print("Денис" in members) 
# 
#                # ex. 8.5.5.
# genres = ["драма", "комедія", "драма", "жахи", "комедія"]
# unique_sorted_genres = sorted(set(genres))
# for number, genre in enumerate(unique_sorted_genres, start=1):
#     print(f"{number}. {genre}")

            # ex. 8.6.1.
# skills = set()
# skills.add("Python")
# skills.add("Git")
# skills.add("Python")
# print(len(skills))

            # ex. 8.6.2.
# products = {"молоко", "яйця", "борошно", "цукор"}
# products.remove("яйця")
# sorted_products = sorted(products)
# print(sorted_products)

            # ex. 8.6.3.
# products = {"молоко", "яйця", "борошно", "цукор"}
# products.discard("сіль")
# print(len(products))

            # ex. 8.6.4.
# grades = set()
# for _ in range(4):
#     score = int(input("Оцінка: "))
#     grades.add(score)
# print(f"Різних оцінок: {len(grades)}")

            # ex. 8.6.5.
# numbers = [3, 1, 3, 2, 1, 4]
# seen = set()
# unique_ordered = []
# for num in numbers:
#     if num not in seen:
#         seen.add(num)
#         unique_ordered.append(num)
# print(unique_ordered)

            # ex. 8.7.1.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# common_movies = sorted(ana & ivan)
# print(common_movies)

            # ex. 8.7.2.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# only_ana = ana - ivan
# print(sorted(only_ana))

            # ex. 8.7.3.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# all_movies = sorted(ana | ivan)
# print(all_movies)

            # ex. 8.7.4.
# basket1 = ["яблука", "груші", "сливи"]
# basket2 = ["сливи", "яблука", "груші", "яблука"]
# print(set(basket1) == set(basket2))

            # ex. 8.7.5.
# correct = {1, 3, 4}
# chosen = {1, 2, 4}
# guessed = sorted(correct & chosen) 
# extra = sorted(chosen - correct)
# missed = sorted(correct - chosen)
# print(f"Вгадав: {guessed}")
# print(f"Обрав зайве: {extra}")
# print(f"Пропустив: {missed}")

            # ex. 8.7.6.
# target_word = "літо"
# source_word = "політика"
# print(set(target_word) <= set(source_word))