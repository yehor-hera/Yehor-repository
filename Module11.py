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
# def sum_to(n):
#     if n <= 1:
#         return n
#     return n + sum_to(n - 1)
# print(sum_to(100))

            # ex. 11.6.2.
# def count_digits(n):
#     n = abs(n)
#     if n < 10:
#         return 1
#     return 1 + count_digits(n // 10)
# print(count_digits(2026))

            # ex. 11.6.3.
# def power(base, exp):
#     if exp == 0:
#         return 1
#     return base * power(base, exp - 1)
# print(power(2, 10))  # 1024
# print(power(5, 0))

            # ex. 11.6.4.
# def fib(n):
#     if n <= 0:
#         return 0
#     if n == 1:
#         return 1
#     return fib(n - 1) + fib(n - 2)
# first_10_fib = [fib(i) for i in range(10)]
# print(first_10_fib)

            # ex. 11.6.5.
# def is_palindrome(word):
#     if len(word) <= 1:
#         return True
#     if word[0] != word[-1]:
#         return False
#     return is_palindrome(word[1:-1])
# for w in ["казак", "мама", "радар"]:
#     print(f"{w}: {is_palindrome(w)}")

            # ex. 11.7.1.
# def area(w: float, h: float) -> float:
#     return w * h
# print(area(2.5, 4))

            # ex. 11.7.2.
# def is_even(n: int) -> bool:
#     return n % 2 == 0
# print(is_even(8))
# print(is_even(3))

            # ex. 11.7.3.
# def initials(full_name: str) -> str:
#     parts = full_name.split()
#     return " ".join(f"{part[0].upper()}." for part in parts)
# print(initials("Тарас Шевченко"))

            # ex. 11.7.4.
# def count_words(text: str) -> dict[str, int]:
#     counts: dict[str, int] = {}
#     for word in text.split():
#         counts[word] = counts.get(word, 0) + 1
#     return counts
# print(count_words("кіт пес кіт"))

            # ex. 11.7.5.
# def safe_divide(a: float, b: float) -> float | None:
#     if b == 0:
#         return None
#     return a / b
# print(safe_divide(10, 4))  # 2.5
# print(safe_divide(1, 0))

            # ex. 11.8.1.
# def add_grade(grade: int, grades: list[int] | None = None) -> list[int]:
#     if grades is None:
#         grades = []
#     grades.append(grade)
#     return grades
# print(add_grade(10))  # [10]
# print(add_grade(12))

            # ex. 11.8.2.
# def add_contact(
#     name: str,
#     phone: str,
#     book: dict[str, str] | None = None,
# ) -> dict[str, str]:
#     if book is None:
#         book = {}
#     book[name] = phone
#     return book
# first_book = add_contact("Олена", "+380501112233")
# second_book = add_contact("Максим", "+380674445566")
# print(first_book)   # {'Олена': '+380501112233'}
# print(second_book)