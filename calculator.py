"""
Calculator Application
Adaptive Software Engineering / Git Lab project.

Supports:
- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Power
- Interactive CLI
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulus by zero")
    return a % b

def power(a, b):
    return a ** b

def calculate(a, operator, b):
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "%": modulus,
        "**": power,
    }
    if operator not in operations:
        raise ValueError(f"Unsupported operator: {operator}")
    return operations[operator](a, b)


def main():
    print("=" * 42)
    print("          PYTHON CALCULATOR")
    print("=" * 42)
    print("Operators: +  -  *  /  %  **")
    print("Type 'q' to quit.")

    while True:
        expression = input("\nEnter expression (e.g. 12 * 5): ").strip()

        if expression.lower() == "q":
            print("Calculator closed.")
            break

        parts = expression.split()
        if len(parts) != 3:
            print("Invalid format. Use: number operator number")
            continue

        try:
            a = float(parts[0])
            operator = parts[1]
            b = float(parts[2])
            result = calculate(a, operator, b)
            print(f"Result: {result:g}")
        except (ValueError, ZeroDivisionError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
