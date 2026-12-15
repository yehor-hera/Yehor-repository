        # ex. 14.1.1.
# from math import sqrt, pi
# print(sqrt(144))
# print(round(pi, 3))

        # ex. 14.1.2.
# from math import ceil, floor
# print(ceil(7.2))
# print(floor(7.8))

        # ex. 14.1.3.
# import math as m
# radius = 15
# area = round(m.pi * radius**2, 2)
# print(f"Площа піци: {area} см²")

        # ex. 14.1.4.
# import math
# print(math.sqrt(49))

# from math import sqrt
# print(sqrt(49))

        # ex. 14.1.5.
# from math import factorial as fact
# books = 6
# ways = fact(books)
# print(f"Способів: {ways}")

        # ex. 14.2.1.
# import math
# eggs = 20
# box_capacity = 6
# boxes = math.ceil(eggs / box_capacity)
# print(f"Потрібно коробок: {boxes}")

        # ex. 14.2.2.
# import math
# numerator = 45
# denominator = 60
# divisor = math.gcd(numerator, denominator)
# new_num = numerator // divisor
# new_den = denominator // divisor
# print(f"{numerator}/{denominator} = {new_num}/{new_den}")

        # ex. 14.2.3.
# import random
# random.seed(5)
# for _ in range(3):
#     print(random.randint(1, 6), end=" ")

        # ex. 14.2.4.
# import random
# random.seed(10)
# participants = ["Оля", "Петро", "Іра", "Максим", "Софія"]
# winner = random.choice(participants)
# print(f"Переможець: {winner}")

        # ex. 14.2.5.
# import random
# random.seed(3)
# for _ in range(3):
#     a = random.randint(2, 9)
#     b = random.randint(2, 9)
#     print(f"{a} x {b} = {a * b}")

        # ex. 14.2.6.
# import math
# price = 19.99
# discount = 0.10
# new_price = price * (1 - discount)
# print(math.isclose(new_price, 17.991))

        # ex. 14.3.1.
# from datetime import date
# d = date(2026, 9, 1)
# print(d.strftime("%d.%m.%Y"))

        # ex. 14.3.2.
# from datetime import date
# birth_date = date(2010, 12, 20)
# today = date(2026, 11, 12)
# age = today.year - birth_date.year
# if (today.month, today.day) < (birth_date.month, birth_date.day):
#     age -= 1
# print(f"Вік: {age}")

        # ex. 14.3.3.
# from datetime import date, timedelta
# bought_date = date(2026, 11, 12)
# shelf_life = timedelta(days=7)
# best_before = bought_date + shelf_life
# print(f"Придатне до: {best_before.strftime('%d.%m.%Y')}")