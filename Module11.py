        # ex. 11.1.1.
# def multiply(*nums):
#     total = 1
#     for n in nums:
#         total *= n
#     return total
# print(multiply(2, 3, 4))
# print(multiply())

        # ex. 11.1.2.
# def count_args(*args):
#     return len(args)
# print(count_args("a", 1, True))

        # ex. 11.1.3.
# def shopping_list(*items):
#     lines = [f"{i}. {item}" for i, item in enumerate(items, start=1)]
#     print(", ".join(lines))
# shopping_list("хліб", "молоко", "яйця")

        # ex. 11.1.4.
# def max_temp(city, *temps):
#     highest = max(temps)
#     print(f"{city}: максимум {highest}")
# max_temp("Київ", 3, 7, -1, 5)

        # ex. 11.1.5.
# def join_words(*words, sep=" "):
#     return sep.join(words)
# print(join_words("я", "люблю", "Python"))
# print(join_words("2026", "11", "12", sep="-"))

        # ex. 11.2.1.
# def print_settings(**settings):
#     for key, value in settings.items():
#         print(f"{key} = {value}")
# print_settings(theme="темна", font=14)

        # ex. 11.2.2.
# def rect_area(w, h):
#     return w * h
# sizes = [4, 6]
# print(rect_area(*sizes))

        # ex. 11.2.3.
# def greet(name, greeting):
#     print(f"{greeting}, {name}!")
# data = {"name": "Оля", "greeting": "Добрий вечір"}
# greet(**data)

        # ex. 11.2.4.
# def student_card(name, **grades):
#     avg = sum(grades.values()) / len(grades)
#     print(f"{name}: середній бал {avg}")
# student_card("Іра", math=11, history=9, english=10)

        # ex. 11.2.5.
# def build_url(base, **params):
#     if not params:
#         return base
#     query = "&".join(f"{key}={value}" for key, value in params.items())
#     return f"{base}?{query}"
# print(build_url("site.ua/search", q="python", page=2))

        # ex. 11.3.1.
# name = "Глобальна"
# def f():
#     name = "Локальна"
#     print(name)
# f()
# print(name)

        # ex. 11.3.2.
# numbers = [1, 2, 3]
# print(list("abc"))

        # ex. 11.3.3.
# score = 0
# def add_points(points):
#     global score
#     score += points
# add_points(10)
# add_points(25)
# add_points(5)
# print(f"Рахунок: {score}")

        # ex. 11.3.4.
# score = 0
# def add_points(score, points):
#     return score + points
# score = add_points(score, 10)
# score = add_points(score, 25)
# score = add_points(score, 5)
# print(f"Рахунок: {score}")

        # ex. 11.3.5.
# def bank():
#     balance = 0
#     def deposit(amount):
#         nonlocal balance
#         balance += amount
#     deposit(100)
#     deposit(250)
#     print(f"Баланс: {balance}")  # Баланс: 350
# bank()

        # ex. 11.4.1.
# def greet(name):
#     print(f"Привіт, {name}!")
# hello = greet
# hello("Оля")

        # ex. 11.4.2.
# triple = lambda x: x * 3
# print(triple(5))

        # ex. 11.4.3.
# rect_area = lambda w, h: w * h
# print(rect_area(3, 4))

        # ex. 11.4.4.
# def apply_twice(func, x):
#     return func(func(x))
# print(apply_twice(lambda x: x + 10, 5))
# print(apply_twice(lambda x: x * 2, 3))

        # ex. 11.4.5.
# converters = {
#     "км → м": lambda x: x * 1000,
#     "год → хв": lambda x: x * 60,
# }
# value = 3
# for label, convert in converters.items():
#     print(f"{label}: {convert(value)}")

            # ex. 11.5.1.
# words = ["яблуко", "кіт", "груша", "ок"]
# sorted_words = sorted(words, key=len)
# print(sorted_words)

            # ex. 11.5.2.
# cities = ["Київ", "Дніпро", "Запоріжжя", "Львів"]
# longest_city = max(cities, key=len)
# print(longest_city)

            # ex. 11.5.3.
# numbers = [1, 2, 3, 4]
# squares = list(map(lambda x: x ** 2, numbers))
# print(squares)

            # ex. 11.5.4.
# words = ["кава", "чай", "какао", "сік"]
# k_words = list(filter(lambda word: word.startswith("к"), words))
# print(k_words)

            # ex. 11.5.5.
# prices = {"хліб": 28, "сир": 120, "молоко": 42}
# sorted_items = sorted(prices.items(), key=lambda item: item[1])
# for name, price in sorted_items:
#     print(f"{name} — {price} грн")

            # ex. 11.5.6.
# people = [("Оля", 17), ("Тарас", 19), ("Іра", 18), ("Макс", 16)]
# adults = filter(lambda person: person[1] >= 18, people)
# sorted_adults = sorted(adults, key=lambda person: person[1])
# names = list(map(lambda person: person[0], sorted_adults))
# print(names)

            # ex. 11.6.1.
