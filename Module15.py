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
