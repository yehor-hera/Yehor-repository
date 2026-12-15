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