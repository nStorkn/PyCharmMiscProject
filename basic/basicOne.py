# Calculate the multiplication and sum of two numbers
# Given two integer numbers, write a Python program to return their product only if
# the product is equal to or lower than 1000.
# Otherwise, return their sum.
from itertools import product


def multiplication_or_sum(num1: int, num2: int) -> int :
    product = num1 * num2

    if product <= 1000 :
        return product
    else:
        return num1 + num2



result = multiplication_or_sum(70,80)
print("The result is: ", result)

result = multiplication_or_sum(10,10)
print("The result is: ", result)