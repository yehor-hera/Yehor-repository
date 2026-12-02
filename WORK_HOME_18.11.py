#                 15.1
# class Book:
#     pass
# b = Book()
# print(type(b))

# class Car:
#     pass
# my_car = Car()
# my_car.brand = "Toyota"
# my_car.year = 2020
# print(my_car.brand)
# print(my_car.year)

# print(type(3.5))
# print(type(True))
# print(type(None))
# print(type((1, 2)))

# class Cat:
#     pass

# a = Cat()
# b = Cat()
# c = a
# print(a == b)
# print(a == c)

#               15.2

# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages

# my_book = Book("Лісова пісня", "Леся Українка", 128)

# print(f"{my_book.title} — {my_book.author}, {my_book.pages} с.")

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#         self.area = width * height


# rect = Rectangle(4, 6)

# print(f"Площа: {rect.area}")

# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grades = []

# student = Student("Оля")

# student.grades.append(10)
# student.grades.append(12)

# print(f"{student.name} {student.grades}")

# class Cup:
#     def __init__(self, volume):
#         self.volume = volume

# c = Cup(250)
# print(c.volume)

# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius
#         self.fahrenheit = celsius * 9 / 5 + 32

# temp = Temperature(25)
# print(f"{temp.celsius} {temp.fahrenheit}")

#            15.3
# class Cat:
#     def __init__(self, name):
#         self.name = name

#     def meow(self):
#         print(f"{self.name}: Мяу!")

# cat = Cat("Мурка")
# cat.meow()

