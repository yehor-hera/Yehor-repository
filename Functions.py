def greet(name):
  print("Hello, " + name)
greet("Emil")


def print_student_info(*args, **kwargs):
    print("Основна інформація:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    print("\nВивчені предмети:")
    for subject in args:
        print(f"- {subject}")
print_student_info("Math", "Physics", "History", name="Anna", age=20, city="Lviv")