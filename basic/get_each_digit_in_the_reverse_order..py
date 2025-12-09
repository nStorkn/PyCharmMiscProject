# Get each digit from a number in the reverse order.

# slice (cięcia)
# s[start:stop:step]

# start → od którego indeksu zaczynamy (domyślnie początek, czyli 0)
# stop → na którym indeksie kończymy (domyślnie koniec stringa)
# step → co ile znaków skaczemy (domyślnie 1)

# [::-1]
# start → puste → weź od początku
# stop → puste → idź do końca
# step = -1 → idź od końca do początku, czyli odwróć kolejność


# 1st try slice
# Nie działa na liczbach ujemnych

number = int(input())

reversed_str = str(number)[::-1]

# dla minusowej wartości aby dziąłało pomin pierwszy znak jaki jes
# if number < 0:
#     reversed_int = int('-' + reversed_str[:1]) # Exclude the last character which is '-'
# else:
#     reversed_int = int(reversed_str)
#
# print(f"Reversed Number: {reversed_int}")

# 2# try list
# number = list(input())
#
# reversed_str = list(number)
# reversed_str.reverse()
#
#
# print(reversed_str)

# 3# try  Mathematical Approach
# print("Give number to reverse order: ")
# num = int(input())
#
# while (num > 0 ):
#     digit = num % 10
#     num = num // 10
#     print(digit, end= " ")
#

