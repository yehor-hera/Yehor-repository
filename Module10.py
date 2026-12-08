#         ex. 10.1.1.
# def stars():
#     print("*" * 10)
# stars()
# stars()

#         ex. 10.1.2.
# def school_bell():
#     print("Дзвоник! Перерва 10 хвилин.")
# school_bell()

#         ex. 10.1.3.
# def menu():
#     print("1. Борщ")
#     print("2. Вареники")
#     print("3. Узвар")
# menu()

#         ex. 10.1.4.
# def count_to_five():
#     for i in range(1, 6):
#         print(i, end=" ")
#     print()
# # count_to_five()

# #         ex. 10.1.5.
# # def hello():
# #     print("Hi")
# # hello()

# #         ex. 10.2.1.
# # def greet_student(name):
# #     print(f"Вітаю, {name}! Гарного навчання.")
# # greet_student("Олі")
# # greet_student("Максима")

# #         ex. 10.2.2.
# def greet_student(name):
#     print(f"Вітаю, {name}! Гарного навчання.")
# greet_student("Олі")
# greet_student("Максима")

# #         ex. 10.2.3
# def square(n):
#     print(f"{n} у квадраті = {n ** 2}")
# square(5)
# square(12)

# #         ex. 10.2.4.
# def introduce(name, city):
#     print(f"Мене звати {name}, я з міста {city}.")
# introduce("Олена", "Львв")
# introduce("Андрій", "Київ")


# #         ex. 10.2.5.
# def print_receipt(product, price, qty):
#     total = price * qty
#     print(f"{product}: {qty} x {price} = {total} грн")
# print_receipt("Яблука", 25, 3)


# #         ex. 10.2.6.
# def table_row(n):
#     for i in range(1, 6):
#         print(n * i, end=" ")
#     print()
# table_row(3)

#         ex. 10.3.1.
# def triple(n):
#     return n * 3
# print(triple(4) + triple(5))

#         ex. 10.3.2.
# import math
# def circle_area(r):
#     return round(math.pi * r ** 2, 2)
# print(circle_area(3))

#         ex. 10.3.3.
# def full_name(first, last):
#     return f"{last} {first}"
# print(full_name("Тарас", "Шевченко"))

#         ex. 10.3.4.
# def average(a, b, c):
#     return (a + b + c) / 3
# print(average(10, 11, 12))

#         ex. 10.3.5.
# def total(price, qty):
#     return price * qty
# bill = total(25, 4) + total(30, 2)
# print(bill)

#         ex. 10.3.6.
# def uah_to_usd(uah, rate):
#     return round(uah / rate, 2)
# print(uah_to_usd(1000, 41.5))

#         ex. 10.4.1.
# def max_of_two(a, b):
#     if a > b:
#         return a
#     return b
# print(max_of_two(3, 8))

#         ex. 10.4.2.
# def ticket_price(age):
#     if age < 7:
#         return 0
#     elif age < 18:
#         return 50
#     else:
#         return 100
# print(ticket_price(5))
# print(ticket_price(12))
# print(ticket_price(30))

#         ex. 10.4.3.
# def is_vowel(letter):
#     return letter.lower() in "аеєиіїоуюя"
# print(is_vowel("О"))
# print(is_vowel("б"))

#         ex. 10.4.4.
# def rect(w, h):
#     area = w * h
#     perimeter = 2 * (w + h)
#     return area, perimeter
# area, perimeter = rect(4, 3)
# print(f"Площа: {area}, периметр: {perimeter}")

#         ex. 10.4.5.
# def first_negative(numbers):
#     for num in numbers:
#         if num < 0:
#             return num
#     return None
# print(first_negative([3, 5, -2, -7]))
# print(first_negative([1, 2]))

#         ex. 10.4.6.
# def split_name(full):
#     first, last = full.split()
#     return first, last
# first, last = split_name("Тарас Шевченко")
# print(f"Ім'я: {first}, прізвище: {last}")