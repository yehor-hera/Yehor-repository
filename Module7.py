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
# tasks = ["пошта", "аптека"]
# more_tasks = ["банк", "ринок"]
# tasks.extend(more_tasks)
# done_task = tasks.pop(0)
# print("Виконано:", done_task)
# print("Залишилось:", tasks)

        # ex. 7.3.1.
# products = ["хліб", "сир", "молоко"]
# if "молоко" in products:
#     print("Молоко вже в списку")
# else:
#     print("Треба купити молоко")

        # ex. 7.3.2.
# votes = ["за", "проти", "за", "за", "утримався", "проти"]
# for_count = votes.count("за")
# against_count = votes.count("проти")
# print("Голосів «за»:", for_count)
# print("Голосів «проти»:", against_count)

        # ex. 7.3.3.
# grades = [9, 11, 7, 12, 10]
# total = sum(grades)
# average = total / len(grades)
# lowest = min(grades)
# highest = max(grades)
# print("Сума оцінок:", total)
# print("Середнє значення:", average)
# print("Найменша оцінка:", lowest)
# print("Найбільша оцінка:", highest)

        # ex. 7.3.4.
# prices = [320, 45, 999, 150, 75]
# ascending = sorted(prices)
# descending = sorted(prices, reverse=True)
# print("За зростанням:", ascending)
# print("За спаданням:", descending)

        # ex. 7.3.5.
# surnames = ["Шевченко", "Бондар", "Коваль", "Мельник"]
# sorted_surnames = sorted(surnames)
# print("Відсортований список:", sorted_surnames)
# print("Оригінальний список:", surnames)

        # ex. 7.3.6.
# prices = [89, 45, 120, 45, 300]
# min_price = min(prices)
# min_index = prices.index(min_price)
# print(f"Найдешевше: {min_price} грн, позиція {min_index}")

        # ex. 7.4.1.
# friends = ["Оля", "Тарас", "Яна"]
# for friend in friends:
#     print(f"Привіт, {friend}!")

         # ex. 7.4.2.
# temperatures = [3, 7, 5, 9, 6]
# total = 0
# for temp in temperatures:
#     total += temp
# average = total / len(temperatures)
# print(f"Середня: {average}")

         # ex. 7.4.3.
# steps = ["Закип'ятити воду", "Засипати макарони", "Варити 10 хвилин"]
# for number, step in enumerate(steps, start=1):
#     print(f"{number}. {step}")

         # ex. 7.4.4.
# grades = [7, 10, 12, 5, 11, 9]
# high_grades = []
# for grade in grades:
#     if grade >= 10:
#         high_grades.append(grade)
# print("Оцінки 10 і вище:", high_grades)

         # ex. 7.4.5.
# prices = [100, 250, 80]
# for i in range(len(prices)):
#     prices[i] = round(prices[i] * 1.1)
# print(prices)

         # ex. 7.4.6.
# words = ["кіт", "черепаха", "пес", "папуга"]
# longest_word = words[0]
# longest_number = 1
# for number, word in enumerate(words, start=1):
#     if len(word) > len(longest_word):
#         longest_word = word
#         longest_number = number
# print(f"Найдовше: {longest_word} (номер {longest_number})")

         # ex. 7.5.1.
# a = [1, 2]
# b = a.copy()
# b.append(3)
# print(a)
# print(b)

         # ex. 7.5.2.
# grades = [10, 8, 11]
# backup_grades = grades.copy()
# grades.clear()
# print("Резервна копія:", backup_grades)
# print("Оригінал:", grades)

         # ex. 7.5.3.
# x = [5, 6]
# y = x
# z = x[:]
# print(x == z, x is z, x is y)

         # ex. 7.5.4.
base_menu = ["суп", "каша"]
monday_menu = base_menu.copy()
monday_menu.append("млинці")
tuesday_menu = base_menu.copy()
tuesday_menu.append("сирники")
print("Базове меню:", base_menu)
print("Меню на понеділок:", monday_menu)
print("Меню на вівторок:", tuesday_menu)

         # ex. 7.6.1.