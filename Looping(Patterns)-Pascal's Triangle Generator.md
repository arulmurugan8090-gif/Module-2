# 🔺 Looping(Patterns)-Pascal's Triangle Generator in Python

This project demonstrates a simple Python program to generate **Pascal’s Triangle**, where the number of rows is provided by the user.

---

## 🎯 Aim

To write a Python program that generates **Pascal's Triangle** using numbers. The number of rows is accepted from the user.

---

## 🧠 Algorithm

1. Start the program.
2. Input the number of rows from the user.
3. Loop from 0 to the number of rows.
4. For each row:
   - Print appropriate spaces to shape the triangle.
   - Compute values using the formula:  
     \[
     C(n, k) = \frac{n!}{k!(n-k)!}
     \]
5. Print all rows of Pascal’s Triangle.
6. End the program.

---

## 🧪 Program

Program file: [`Question-4.py`](./Question-4.py)

```python
# Looping (Patterns) - Pascal's Triangle Generator in Python
from math import factorial

rows = int(input("Enter number of rows: "))

for n in range(rows):
    print(" " * (rows - n), end="")
    for k in range(n + 1):
        val = factorial(n) // (factorial(k) * factorial(n - k))
        print(val, end=" ")
    print()
```

## Sample Output

![Question-4 Output](./screenshots/Question-4.png)

## Result

Thus, the Python program to generate Pascal's Triangle was written, executed, and verified successfully.
