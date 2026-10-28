print("Printing current and previous number sum in a range(10)")
previous_num = 0
for current_num in range(10):
    current_sum = current_num + previous_num
    print(f"Current Number {current_num} Previous Number {previous_num} Sum: {current_sum}")
    previous_num = current_num


print("Printing current number, previous product, and current product in range(1, 6)")
previous_product = 1
for current_num in range(1, 6):
    current_product = current_num * previous_product
    print(f"Current Number {current_num} Previous Product {previous_product} Product: {current_product}")
    previous_product = current_product