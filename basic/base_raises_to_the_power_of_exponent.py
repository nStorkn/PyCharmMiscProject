# Get an int value of base raises to the power of exponent

# Write a function called exponent(base, exp)
# that returns an int value of base raises to the power of exp.

# Note here exp is a non-negative integer, and the base is an integer.

print("Please insert base number: ")
base = int(input())

print("Please insert exponent number: ")
exp = int(input())

while(exp < 0):
    if (exp < 0):
        print("Exponent cannot be the minus number in this case, please insert number that is plus number")
        exp= int(input())

def exponent(base, exp):
    num = exp
    result = 1
    while (num > 0):
        result = result * base
        num = num - 1
    print(f"{base} raises to the power of {exp} is {result}")

exponent(base, exp)
