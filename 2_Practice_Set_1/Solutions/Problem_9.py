print("=== Problem 9: Simple Calculator ===")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /, %): ")

if operator == '+':
    result = num1 + num2
    print(f"Result: {result:.2f}")
elif operator == '-':
    result = num1 - num2
    print(f"Result: {result:.2f}")
elif operator == '*':
    result = num1 * num2
    print(f"Result: {result:.2f}")
elif operator == '/':
    if num2 == 0:
        print("Error: Division by zero")
    else:
        result = num1 / num2
        print(f"Result: {result:.2f}")
elif operator == '%':
    if num2 == 0:
        print("Error: Division by zero")
    else:
        result = num1 % num2
        print(f"Result: {result:.2f}")
else:
    print("Invalid operator")