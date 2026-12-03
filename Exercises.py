def multiplication_or_sum(num1, num2):
  product = num1 * num2
  if product <= 1000:
    return product
  else:
    return num1 + num2,
res1 = multiplication_or_sum(20, 30)
print(f"The result is {res1}")
res2 = multiplication_or_sum(40, 30)
print(f"The result is {res2}")
res3 = multiplication_or_sum(50, 20)
print(f"The result is {res3}")
res4 = multiplication_or_sum(0, 5)
print(f"The result is {res4}")


def mult_or_sum(num1, num2):
  product = num1 + num2
  if product > 100:
    return num1 - num2
  else:
    return num1 * num2
res1 = mult_or_sum(60, 50)
print(f"The result is {res1}")
res2 = mult_or_sum(10, 50)
print(f"The result is {res2}")
