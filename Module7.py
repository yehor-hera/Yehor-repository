        # ex. 7.1.1.
# cities = ["Вінниця", "Львів", "Одеса", "Харків", "Дніпро"]

# print("Список міст:", cities)
# print("Кількість міст:", len(cities))

        # ex. 7.1.2.
# cities = ["Київ", "Львів", "Одеса", "Харків", "Дніпро"]

# print("Перше місто:", cities[0])
# print("Останнє місто:", cities[-1])

        # ex. 7.1.3.
# grades = [7, 10, 12, 9, 11, 8]

# print("Перші три оцінки:", grades[:3])
# print("Останні дві оцінки:", grades[-2:])

        # ex. 7.1.4.
# numbers = list(range(10, 51, 10))
# print(numbers)

        # ex. 7.1.5.
# winter_months = ["грудень", "січень", "лютий"]

# reversed_months = winter_months[::-1]
# print(reversed_months)

        # ex. 7.1.6.
# players = ["Оля", "Тарас", "Іра", "Марко", "Яна", "Денис", "Віка", "Богдан"]
# team_1 = players[::2]
# team_2 = players[1::2]
# print("Перша команда:", team_1)
# print("Друга команда:", team_2)

        # ex. 7.2.1.
# menu = ["кава", "чай", "сік"]
# menu[1] = "какао"
# print(menu)

        # ex. 7.2.2.
# shopping_list = []
# shopping_list.append("хліб")
# shopping_list.append("масло")
# shopping_list.append("сир")
# print("Список покупок:", shopping_list)
# print("Кількість товарів:", len(shopping_list))

        # ex. 7.2.3.
# queue = ["Іван", "Ніна", "Олег"]
# queue.insert(0, "Терміновий")
# print(queue)

        # ex. 7.2.4.
# playlist = ["Інтро", "Хіт", "Балада", "Фінал"]
# playlist.remove("Балада")
# last_track = playlist.pop()
# print("Видалений останній трек:", last_track)
# print("Плейлист:", playlist)

        # ex. 7.2.5.
# grades = []
# for i in range(1, 5):
#     grade = int(input(f"Оцінка {i}: "))
#     grades.append(grade)
# print(grades)

        # ex. 7.2.6.
tasks = ["пошта", "аптека"]
more_tasks = ["банк", "ринок"]
tasks.extend(more_tasks)
done_task = tasks.pop(0)
print("Виконано:", done_task)
print("Залишилось:", tasks)