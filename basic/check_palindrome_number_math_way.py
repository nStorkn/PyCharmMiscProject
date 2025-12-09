# Check Palindrome Number

# A palindrome number is a number that remains the same when its digits are reversed.
# In simpler terms, it reads the same forwards and backward. For example 121, 5005.
#
# Write a code to check if given number is palindrome.


def number_is_palindrome(num):
    orig_num = num
    reverse_num = 0

    while orig_num > 0:
        digit = orig_num % 10
        reverse_num = (reverse_num * 10) + digit
        orig_num = orig_num // 10

    return num == reverse_num

print("Please, insert the number to check if its's palindorme: ")
result = number_is_palindrome(int(input()))

if(result == True):
    print(f"Given number  is palindrome")
else:
    print(f"Given number is not palindrome")