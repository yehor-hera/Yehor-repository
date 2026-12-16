        # ex. 16.1.1.
# class Person:
#     def __init__(self, name):
#         self.name = name
#     def greet(self):
#         print(f"Привіт, я {self.name}")
# class Student(Person):
#     def __init__(self, name):
#         super().__init__(name)
#     def study(self, subject):
#         print(f"{self.name} вчить {subject}")
# s = Student("Оля")
# s.greet()
# s.study("математику")

        # ex. 16.1.2.
# class Device:
#     def __init__(self, name):
#         self.name = name
#     def turn_on(self):
#         print(f"{self.name}: увімкнено")
# class Phone(Device):
#     def call(self, number):
#         print(f"{self.name}: телефоную на {number}")
# class Laptop(Device):
#     def code(self):
#         print(f"{self.name}: пишу код")
# phone = Phone("Телефон")
# laptop = Laptop("Ноутбук")
# phone.turn_on()
# phone.call("0501237898")
# laptop.turn_on()
# laptop.code()

        # ex. 16.1.4.
# class WrongAge(Exception):
#     pass
# def check_age(age):
#     if age < 0 or age > 120:
#         raise WrongAge(f"Некоректний вік: {age}. Допустимий діапазон: 0–120.")
#     return f"Вік {age} коректний."
# for value in [25, -3, 200]:
#     try:
#         result = check_age(value)
#         print(result)
#     except WrongAge as e:
#         print(f"Помилка: {e}")

        # ex. 16.2.1.
# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def speak(self):
#         print(f"{self.name} видає звук")
# class Bird(Animal):
#     def speak(self):
#         print(f"{self.name}: Цвірінь!")
# animal = Animal("Звір")
# bird = Bird("Кеша")
# animal.speak()
# bird.speak()

        # ex. 16.2.2.
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def __str__(self):
#         return f"{self.name}, {self.age} р."
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.grade = grade
#     def __str__(self):
#         return f"{self.name}, {self.age} р., {self.grade} клас"
# s = Student("Оля", 15, 9)
# print(s)

        # ex. 16.2.3.
# class Person:
#     def __init__(self, name):
#         self.name = name
#     def info(self):
#         return f"Ім'я: {self.name}"
# class Teacher(Person):
#     def __init__(self, name, subject):
#         super().__init__(name)
#         self.subject = subject
#     def info(self):
#         return f"{super().info()}, предмет: {self.subject}"
# t = Teacher("Ірина", "історія")
# print(t.info())

        # ex. 16.2.4.
# class Pet:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# class Cat(Pet):
#     def __init__(self, name, age, color):
#         super().__init__(name, age)
#         self.color = color
# c = Cat("Мурка", 2, "сіра")
# print(c.name, c.age, c.color)

        # ex. 16.2.5.
class Customer:
    def price(self, amount):
        return amount
class VipCustomer(Customer):
    def price(self, amount):
        base_price = super().price(amount)
        return base_price * 0.85
regular = Customer()
vip = VipCustomer()
print(regular.price(1000))
print(vip.price(1000))

        # ex. 16.3.1.