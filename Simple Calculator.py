# Simple CLI Calculator
# Author: Python Internship Task 1
# Description: A basic calculator that performs +, -, *, / operations

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Can't divide by zero!"
    return a / b


def calculator():
    print("=" * 35)
    print("       Simple Calculator")
    print("=" * 35)
    print("Operations:")
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (*)")
    print("  4. Division       (/)")
    print("=" * 35)

    # Keep running until the user decides to quit
    while True:

        # Get the operator from user
        operator = input("\nEnter operator (+, -, *, /) or 'q' to quit: ").strip()

        if operator == 'q':
            print("\nThanks for using the calculator. Bye!")
            break

        # Validate operator
        if operator not in ('+', '-', '*', '/'):
            print("Invalid operator! Please enter +, -, * or /")
            continue

        # Get two numbers from the user
        try:
            num1 = float(input("Enter first number  : "))
            num2 = float(input("Enter second number : "))
        except ValueError:
            print("Invalid input! Please enter numeric values only.")
            continue

        # Perform the selected operation
        if operator == '+':
            result = add(num1, num2)
        elif operator == '-':
            result = subtract(num1, num2)
        elif operator == '*':
            result = multiply(num1, num2)
        elif operator == '/':
            result = divide(num1, num2)

        # Display the result
        # Format: removes unnecessary decimals (e.g. 5.0 → 5, 5.5 → 5.5)
        if isinstance(result, str):
            print(f"\nResult: {result}")
        else:
            formatted = int(result) if result == int(result) else result
            print(f"\nResult: {num1} {operator} {num2} = {formatted}")


# Entry point
if __name__ == "__main__":
    calculator()