# Write a Python code to display numbers from a list divisible by 5
list1 = [10, 20, 33, 46, 55]

def divisable_by_5 (list) :
    for i in list : # range(len(list))
        if i % 5 == 0 :
            print(i)

divisable_by_5(list1)

