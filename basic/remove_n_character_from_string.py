# Write a Python code to remove characters from a string from 0 to n and return a new string.
from dataclasses import replace
#string[start: stop] - slicing


def remove_chars (world: str, n: int) :
    world = world[n: ]
    return world

print("Removing characters from a string")
print(remove_chars("pynative", 4))
# output 'tive' first four characters are remove

print(remove_chars("pynative", 2))