        # ex. 11.1.1.
# def multiply(*nums):
#     total = 1
#     for n in nums:
#         total *= n
#     return total
# print(multiply(2, 3, 4))
# print(multiply())

        # ex. 11.1.2.
# def count_args(*args):
#     return len(args)
# print(count_args("a", 1, True))

        # ex. 11.1.3.
# def shopping_list(*items):
#     lines = [f"{i}. {item}" for i, item in enumerate(items, start=1)]
#     print(", ".join(lines))
# shopping_list("хліб", "молоко", "яйця")

        # ex. 11.1.4.
# def max_temp(city, *temps):
#     highest = max(temps)
#     print(f"{city}: максимум {highest}")
# max_temp("Київ", 3, 7, -1, 5)

        # ex. 11.1.5.
# def join_words(*words, sep=" "):
#     return sep.join(words)
# print(join_words("я", "люблю", "Python"))
# print(join_words("2026", "11", "12", sep="-"))

        # ex. 11.2.1.
# def print_settings(**settings):
#     for key, value in settings.items():
#         print(f"{key} = {value}")
# print_settings(theme="темна", font=14)

        # ex. 11.2.2.
def rect_area(w, h):
    return w * h
sizes = [4, 6]
print(rect_area(*sizes))

        # ex. 11.2.3.
