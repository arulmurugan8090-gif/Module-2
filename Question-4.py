# Looping (Patterns) - Pascal's Triangle Generator in Python
from math import factorial

rows = int(input("Enter number of rows: "))

for n in range(rows):
    print(" " * (rows - n), end="")
    for k in range(n + 1):
        val = factorial(n) // (factorial(k) * factorial(n - k))
        print(val, end=" ")
    print()
