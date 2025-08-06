try:
    # Get user inputs
    num1 = float(input("Enter first number: "))
    operator = input("Enter operation (+, -, *, /): ").strip()
    num2 = float(input("Enter second number: "))
    
    # Perform calculation based on operator
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            exit()
        result = num1 / num2
    else:
        print("Error: Invalid operator. Please use +, -, *, or /.")
        exit()
    
    # Display formatted result
    print(f"{num1} {operator} {num2} = {result}")
    
except ValueError:
    print("Error: Please enter valid numbers.")