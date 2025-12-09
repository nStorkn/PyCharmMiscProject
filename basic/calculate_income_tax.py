# Calculate income tax
# Calculate income tax for the given income by adhering to the rules below

#Taxable Income	Rate (in %)
# First $10,000	0
# Next $10,000	10
# The remaining	20

print("Podaj przychód: ")
inc = int(input())
tax = 0

if (inc <= 10000):
    tax = 0
elif (inc <= 20000):
    tax = (inc - 10000) * 0.10
else:
    tax = (10000 * 0.10) + (inc - 20000) * 0.20


print(f"Podatek do zapłaty to:  {tax}")