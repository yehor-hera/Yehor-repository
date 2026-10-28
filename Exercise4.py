def remove_chars(word, n):
       return word[n:]
print(remove_chars("pynative", 4))
print(remove_chars("pynative", 2))


def check_first_last(number_list):
    print(f"Вхідний список: {number_list}")
    first_item = number_list[0]
    last_item = number_list[-1]
    if first_item == last_item:
        return True
    else:
        return False
numbers_x = [10, 20, 30, 40, 10]
print(f"Результат: {check_first_last(numbers_x)}")
numbers_y = [75, 65, 35, 75, 30]
print(f"Результат: {check_first_last(numbers_y)}")