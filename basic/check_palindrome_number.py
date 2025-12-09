# Write a Python code to check if the given number is a palindrome.
# A palindrome number reads the same forwards and backward. For example, 545 is a palindrome number.
from importlib.util import source_hash

print("Input number to check if its palindrome: ")
x = input()
text = str(x)

def reverse_string(s):
    reversed_string = ''
    for c in s:
        reversed_string = c + reversed_string
    return reversed_string


if reverse_string(text) != text:
    print(f"Original number {text}")
    print("No. given number is not palindrome number")
else :
    print(f"Original number {text}")
    print("Yes. given number is  palindrome number")

