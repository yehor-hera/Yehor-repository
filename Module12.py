        # ex. 12.1.1.
# menu = {"борщ": 90, "вареники": 75}
# print(menu["борщ"])

        # ex. 12.1.2.
# days = ["Понеділок", "Вівторок", "Середа"]
# print(days[2])

        # ex. 12.1.3.
# name = "оля"
# print(name.capitalize())

        # ex. 12.1.4.
# price = "99.90"
# print(float(price) * 2)

        # ex. 12.1.5.
# def full_name(first, last):
#     return first + " " + last
# name = full_name("Оля", "Коваль")
# print(name.upper())

        # ex. 12.2.1.
# try:
#     num = float(input("Введіть число: "))
#     result = 100 / num
#     print(result)
# except ZeroDivisionError:
#     print("На нуль ділити не можна")

         # ex. 12.2.2.
# raw_weight = "12.5кг"
# try:
#     weight = float(raw_weight)
#     print(weight)
# except ValueError:
#     print("Неправильна вага")

         # ex. 12.2.3.
# codes = {"Київ": "044", "Львів": "032"}
# try:
#     print(codes["Харків"])
# except KeyError:
#     print("Місто не знайдено")

         # ex. 12.2.4.
# temps = [3, 5, 4, 7, 6, 2, 1]
# try:
#     day_index = int(input("Введіть індекс дня (0-6): "))
#     print(temps[day_index])
# except IndexError:
#     print("Такого дня немає")

         # ex. 12.2.5.
# grades = ["10", "11", "н/а", "9", ""]
# total = 0
# skipped = 0
# for item in grades:
#     try:
#         total += int(item)
#     except ValueError:
#         skipped += 1
# print(f"Сума: {total}")
# print(f"Пропущено: {skipped}")

         # ex. 12.3.1.
