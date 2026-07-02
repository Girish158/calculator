print("Simple Calculator")
print("Operations available: +, -, *, /, %")
print("Type 'exit' to quit the calculator")

while True:
    # First number
    user_input1 = input("Enter first number (or 'exit' to quit): ").strip()
    if user_input1.lower() == "exit":
        break

    # Convert first number
    try:
        num1 = float(user_input1)
    except ValueError:
        print("Invalid number!")
        continue

    # Operator
    operation = input("Enter operator: ").strip()
    if operation.lower() == "exit":
        break

    # Second number
    user_input2 = input("Enter second number (or 'exit' to quit): ").strip()
    if user_input2.lower() == "exit":
        break

    # Convert second number
    try:
        num2 = float(user_input2)
    except ValueError:
        print("Invalid number!")
        continue

    # Calculation
    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            continue
        result = num1 / num2

    elif operation == "%":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            continue
        result = num1 % num2

    else:
        print("Invalid operator! Use +, -, *, /, %")
        continue

    # Print result
    print(f"Result: ({num1} {operation} {num2}) = {result}\n")

print("Thank you for using the calculator. Goodbye!")