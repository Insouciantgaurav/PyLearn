value1 = float(input("Enter first number: "))
value2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    result = value1 + value2
elif operation == "-":
    result = value1 - value2
elif operation == "*":
    result = value1 * value2
elif operation == "/":
    result = value1 / value2
else:
    result = "Invalid operation"

print("Result:", result)
