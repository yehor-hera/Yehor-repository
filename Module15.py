        # ex. 15.1.1.
# class Book:
#     pass
# b = Book()
# print(type(b))

        # ex. 15.1.2.
# class Car:
#     pass
# my_car = Car()
# my_car.brand = "Toyota"
# my_car.year = 2020
# print(f"{my_car.brand} {my_car.year}")

        # ex. 15.1.3.
# print(type(3.5))
# print(type(True))
# print(type(None))
# print(type((1, 2)))

        # ex. 15.2.1.
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
# b = Book("Лісова пісня", "Леся Українка", 128)
# print(f"{b.title} — {b.author}, {b.pages} с.")

        # ex. 15.2.2.
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#         self.area = width * height
# r = Rectangle(4, 6)
# print(f"Площа: {r.area}")

        # ex. 15.2.3.
# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grades = []
# s = Student("Оля")
# s.grades.append(10)
# s.grades.append(12)
# print(f"{s.name} {s.grades}")

        # ex. 15.2.4.
# class Cup:
#     def __init__(self, volume):
#         self.volume = volume
# c = Cup(250)
# print(c.volume)

        # ex. 15.2.5.
# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius
#         self.fahrenheit = celsius * 9 / 5 + 32
# t = Temperature(25)
# print(f"{t.celsius} {t.fahrenheit}")

        # ex. 15.3.1.
# class Cat:
#     def __init__(self, name):
#         self.name = name
#     def meow(self):
#         print(f"{self.name}: Мяу!")
# c = Cat("Мурка")
# c.meow()

        # ex. 15.3.2.
# import math
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#     def area(self):
#         return round(math.pi * self.radius**2, 2)
#     def length(self):
#         return round(2 * math.pi * self.radius, 2)
# c = Circle(3)
# print(f"{c.area()} {c.length()}")

        # ex. 15.3.3.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#     def average(self):
#         return sum(self.grades) / len(self.grades)
# s = Student("Оля", [10, 8, 12])
# print(f"{s.name}: {s.average()}")

        # ex. 15.3.4.
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#     def describe(self):
#         return f"{self.width}x{self.height}: площа {self.area()}, периметр {self.perimeter()}"
# r = Rectangle(3, 7)
# print(r.describe())

        # ex. 15.3.5.
# class Greeter:
#     def __init__(self, name):
#         self.name = name
#     def greet(self, hour):
#         if hour < 12:
#             period = "Доброго ранку"
#         elif hour < 18:
#             period = "Доброго дня"
#         else:
#             period = "Доброго вечора"
#         return f"{period}, {self.name}!"
# g = Greeter("Оля")
# print(g.greet(9))
# print(g.greet(14))
# print(g.greet(20))

        # ex. 15.4.1.
# class Lamp:
#     def __init__(self):
#         self.is_on = False
#     def turn_on(self):
#         self.is_on = True
#     def turn_off(self):
#         self.is_on = False
#     def status(self):
#         if self.is_on:
#             print("Лампа увімкнена")
#         else:
#             print("Лампа вимкнена")
# lamp = Lamp()
# lamp.status()
# lamp.turn_on()
# lamp.status()
# lamp.turn_off()
# lamp.status()

        # ex. 15.4.2.
# class Wallet:
#     def __init__(self, money):
#         self.money = money
#     def add(self, amount):
#         self.money += amount
#     def spend(self, amount):
#         if amount > self.money:
#             print("Не вистачає грошей")
#         else:
#             self.money -= amount
# w = Wallet(100)
# w.add(50)
# w.spend(200)
# w.spend(120)
# print(w.money)

        # ex. 15.4.3.
# class Car:
#     def __init__(self, brand):
#         self.brand = brand
#         self.km = 0
#     def drive(self, distance):
#         self.km += distance
# car1 = Car("Toyota")
# car2 = Car("Honda")
# car1.drive(45)
# car1.drive(30)
# car2.drive(120)
# print(f"{car1.brand}: {car1.km} км")
# print(f"{car2.brand}: {car2.km} км")

        # ex. 15.4.4.
# class Playlist:
#     def __init__(self):
#         self.songs = []
#     def add(self, song):
#         self.songs.append(song)
#     def count(self):
#         return len(self.songs)
#     def show(self):
#         for index, song in enumerate(self.songs, start=1):
#             print(f"{index}. {song}")
# p = Playlist()
# p.add("Обійми")
# p.add("Місто")
# p.add("Не йди")
# print(f"Кількість пісень: {p.count()}")
# p.show()

        # ex. 15.4.5.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#     def average(self):
#         if not self.grades:
#             return 0
#         return sum(self.grades) / len(self.grades)
# students = [
#     Student("Оля", [10, 9, 11]),
#     Student("Ніна", [12, 11]),
#     Student("Максим", [8, 10, 9]),
# ]
# best = max(students, key=lambda s: s.average())
# print(f"Найкращий: {best.name} ({best.average()})")

        # ex. 15.5.1.
# class Pizza:
#     currency = "грн"
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def show(self):
#         print(f"{self.name}: {self.price} {self.currency}")
# p = Pizza("Маргарита", 180)
# p.show()

        # ex. 15.5.2.
# class Dog:
#     count = 0
#     def __init__(self, name):
#         self.name = name
#         Dog.count += 1
# d1 = Dog("Бім")
# d2 = Dog("Рекс")
# d3 = Dog("Чарлі")
# print(f"Собак: {Dog.count}")

        # ex. 15.5.3.
# class Product:
#     vat = 20
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def price_with_vat(self):
#         return self.price * (1 + self.vat / 100)
# p = Product("Книга", 100)
# print(p.price_with_vat())

        # ex. 15.5.4.
# class Bus:
#     wheels = 6
# a = Bus()
# b = Bus()
# a.wheels = 8
# Bus.wheels = 4
# print(a.wheels, b.wheels)

        # ex. 15.5.5.
# class Basket:
#     def __init__(self):
#         self.items = []
#     def add(self, item):
#         self.items.append(item)
# a = Basket()
# b = Basket()
# a.add("хліб")
# b.add("сир")
# print(a.items)
# print(b.items)

        # ex. 15.6.1.
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def __str__(self):
#         return f"{self.name} ({self.age} р.)"
# rex = Dog("Рекс", 3)
# print(rex)

        # ex. 15.6.2.
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def __str__(self):
#         return f"{self.name} — {self.price:.2f} грн"
# milk = Product("Молоко", 42.5)
# print(milk)

        # ex. 15.6.3.
# class Clock:
#     def __init__(self, hours, minutes):
#         self.hours = hours
#         self.minutes = minutes
#     def __str__(self):
#         return f"{self.hours:02d}:{self.minutes:02d}"
# t = Clock(9, 5)
# print(t)

        # ex. 15.6.4.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#     def average(self):
#         if not self.grades:
#             return 0
#         return sum(self.grades) / len(self.grades)
#     def __str__(self):
#         avg = self.average()
#         return f"{self.name}: {len(self.grades)} оцінки, середній бал {avg:.2f}"
# s = Student("Оля", [10, 10, 11])
# print(s)

        # ex. 15.6.5.
# class Ticket:
#     def __init__(self, film, row):
#         self.film = film
#         self.row = row
#     def __str__(self):
#         return f"Квиток на «{self.film}», ряд {self.row}"
# print(Ticket("Мавка", 5))

        # ex. 15.7.1.
# class Engine:
#     def __init__(self, power):
#         self.power = power
# class Car:
#     def __init__(self, brand, engine):
#         self.brand = brand
#         self.engine = engine
# engine = Engine(150)
# car = Car("Toyota", engine)
# print(f"{car.brand}: {car.engine.power} к.с.")

        # ex. 15.7.2.
# class Book:
#     def __init__(self, title):
#         self.title = title
#     def __str__(self):
#         return self.title
# class Shelf:
#     def __init__(self):
#         self.books = []
#     def add(self, book):
#         self.books.append(book)
#     def count(self):
#         return len(self.books)
#     def show(self):
#         for book in self.books:
#             print(book)
# shelf = Shelf()
# shelf.add(Book("Кобзар"))
# shelf.add(Book("Тіні забутих предків"))
# shelf.add(Book("Місто"))
# print(f"Книжок на полиці: {shelf.count()}")
# shelf.show()