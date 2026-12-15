        # ex. 13.1.1.
# file = open("name.txt", "w", encoding="utf-8")
# file.write("Єгор")
# file.close()
# file = open("name.txt", "r", encoding="utf-8")
# content = file.read()
# file.close()
# print(content)

        # ex. 13.1.2.
# with open("city.txt", "w", encoding="utf-8") as file:
#     file.write("Моє улюблене місто — Одеса")
# with open("city.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

        # ex. 13.1.3.
# with open("test_closed.txt", "w", encoding="utf-8") as f:
#     f.write("Привіт з Одеси!")
#     print("Усередині блоку with:", f.closed)  # Виведе: False
# print("Після блоку with:", f.closed)

        # ex. 13.1.4.
# try:
#     with open("nonexistent.txt", "r", encoding="utf-8") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("Файл не знайдено")

           # ex. 13.1.5.
# text = "Python — це просто!"
# with open("python_note.txt", "w", encoding="utf-8") as file:
#     file.write(text)
# with open("python_note.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(f"Символів: {len(content)}")

           # ex. 13.2.1.
# with open("day.txt", "w", encoding="utf-8") as file:
#     file.write("Понеділок")
# with open("day.txt", "w", encoding="utf-8") as file:
#     file.write("Вівторок")
# with open("day.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

           # ex. 13.2.2.
# with open("shop.txt", "w", encoding="utf-8") as file:
#     file.write("хліб\n")
#     file.write("сир\n")
# with open("shop.txt", "a", encoding="utf-8") as file:
#     file.write("яблука\n")
# with open("shop.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

           # ex. 13.2.3.
# for _ in range(2):
#     try:
#         with open("unique.txt", "x", encoding="utf-8") as file:
#             pass
#         print("Створено")
#     except FileExistsError:
#         print("Вже існує")

           # ex. 13.2.4.
# with open("numbers.txt", "w", encoding="utf-8") as file:
#     for num in range(1, 6):
#         file.write(str(num) + "\n")
# with open("numbers.txt", "r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

           # ex. 13.2.5.
def add_entry(text):
    with open("diary.txt", "a", encoding="utf-8") as file:
        file.write(f"- {text}\n")
add_entry("Прокинувся і випив каву")
add_entry("Попрактикував Python та роботу з файлами")
add_entry("Запланував вечірню прогулянку")
with open("diary.txt", "r", encoding="utf-8") as file:
    print(file.read())

               # ex. 13.2.6.