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