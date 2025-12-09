# Merge two lists using the following condition
# Given two lists of numbers, write Python code to create a new list containing odd numbers
# from the first list and even numbers from the second list.

list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]
final_list = []

for n in list1:
    if n % 2 != 0:
        final_list.append(n)

for n in list2:
    if n % 2 == 0:
        final_list.append(n)

print(f"Final list: {final_list}")