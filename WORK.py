my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_sum = 0
odd_sum = 0
for i in my_list:
    if i % 2 == 0:
        print("Парне число",i)
        even_sum += i
    else:
        print("Непарне число",i)
        odd_sum += i
print("Сума парних чисел:", even_sum)
print("Сума непарних чисел:", odd_sum)

total = 1
for i in my_list:
    total *= i
print("Добуток всіх чисел у списку:", total)
