# Lambda Function in Python: Addition of Two Numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

f = lambda a, b: a + b
print("Sum:", f(num1, num2))
