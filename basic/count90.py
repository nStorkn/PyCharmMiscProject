#Find the number of occurrences of a substring in a string
# Write a Python code to find how often the substring “Emma” appears in the given string.
from itertools import count

str_x = "Emma is good developer. Emma is a writer"

for i in str_x :
    result = str_x.count("Emma")

print("Emma appeared ", result, "times")

