def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

def main():
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1/2/3/4): ")
    operations = {"1": ("+", add), "2": ("-", subtract),
                  "3": ("*", multiply), "4": ("/", divide)}
    if choice not in operations:
        print("Invalid choice.")
        return

    try:
        num1 = float(input("Enter 1st number: "))
        num2 = float(input("Enter 2nd number: "))
        symbol, operation = operations[choice]
        result = operation(num1, num2)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"Result: {num1} {symbol} {num2} = {result}")


if __name__ == "__main__":
    main()