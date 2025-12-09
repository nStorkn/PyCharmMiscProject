# Print a downward half-pyramid pattern of stars

#range(start, stop[, steps] )

# * * * * *
# * * * *
# * * *
# * *
# *

print("Insert the numbers of rows: ")
rows = int(input())

for i in range(rows, 0, -1):
    for j in range(0, i):
        print("*", end=" ")
    print(" ")