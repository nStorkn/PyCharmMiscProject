# Write a code to return True if the list’s first and last numbers are the same.
# If the numbers are different, return False.

def check_equality_of_numbers(numbers_x) :
    if numbers_x[0] != numbers_x[-1]:
        return False
    else :
        return True

numbers_x = [10, 20, 30, 40, 10]

result = check_equality_of_numbers(numbers_x)
print(result)
