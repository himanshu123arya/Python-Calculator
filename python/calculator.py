import math

def add(x, y):
    """Return the sum of x and y."""
    return x + y

def subtract(x, y):
    """Return the difference of x and y."""
    return x - y

def multiply(x, y):
    """Return the product of x and y."""
    return x * y

def divide(x, y):
    """Return the division of x by y."""
    try:
        return x / y
    except ZeroDivisionError:
        return "Error: Division by zero!"

def modulus(x, y):
    """Return the modulus of x and y."""
    try:
        return x % y
    except ZeroDivisionError:
        return "Error: Division by zero!"

def exponent(x, y):
    """Return x raised to the power y."""
    return x ** y

def floor_division(x, y):
    """Return the floor division of x by y."""
    try:
        return x // y
    except ZeroDivisionError:
        return "Error: Division by zero!"

def square_root(x):
    """Return the square root of x."""
    try:
        if x < 0:
            return "Error: Cannot take square root of negative number!"
        return math.sqrt(x)
    except ValueError:
        return "Error: Invalid input!"

def factorial(x):
    """Return the factorial of x."""
    try:
        if x < 0 or not float(x).is_integer():
            return "Error: Factorial is only defined for non-negative integers!"
        return math.factorial(int(x))
    except ValueError:
        return "Error: Invalid input!"

def sin(x):
    """Return the sine of x (in degrees)."""
    return math.sin(math.radians(x))

def cos(x):
    """Return the cosine of x (in degrees)."""
    return math.cos(math.radians(x))

def tan(x):
    """Return the tangent of x (in degrees)."""
    return math.tan(math.radians(x))

def logarithm(x, base=10):
    """Return the logarithm of x to the given base."""
    try:
        if x <= 0:
            return "Error: Logarithm only defined for positive numbers!"
        return math.log(x, base)
    except ValueError:
        return "Error: Invalid input!"

def percentage(x, y):
    """Return x percent of y."""
    return (x / 100) * y

def get_number(prompt):
    """Get a valid float from user input."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a number.")

def calculator_menu():
    print("\n--- Python Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    print("6. Exponent")
    print("7. Floor Division")
    print("8. Square Root")
    print("9. Factorial")
    print("10. Sine")
    print("11. Cosine")
    print("12. Tangent")
    print("13. Logarithm")
    print("14. Percentage")
    print("0. Exit")

def main():
    while True:
        calculator_menu()
        choice = input("Select an operation (0-14): ")
        if choice == '0':
            print("Thank you for using the calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4', '5', '6', '7', '14']:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == '1':
                result = add(num1, num2)
            elif choice == '2':
                result = subtract(num1, num2)
            elif choice == '3':
                result = multiply(num1, num2)
            elif choice == '4':
                result = divide(num1, num2)
            elif choice == '5':
                result = modulus(num1, num2)
            elif choice == '6':
                result = exponent(num1, num2)
            elif choice == '7':
                result = floor_division(num1, num2)
            elif choice == '14':
                result = percentage(num1, num2)
        elif choice in ['8', '9', '10', '11', '12', '13']:
            num = get_number("Enter number: ")
            if choice == '8':
                result = square_root(num)
            elif choice == '9':
                result = factorial(num)
            elif choice == '10':
                result = sin(num)
            elif choice == '11':
                result = cos(num)
            elif choice == '12':
                result = tan(num)
            elif choice == '13':
                base = input("Enter base (default 10): ")
                if base.strip() == "":
                    base = 10
                else:
                    try:
                        base = float(base)
                    except ValueError:
                        print("Invalid base! Using default base 10.")
                        base = 10
                result = logarithm(num, base)
        else:
            print("Invalid choice! Please select a valid operation.")
            continue

        print(f"Result: {result}")

        cont = input("Do you want to perform another calculation? (y/n): ").lower()
        if cont != 'y':
            print("Thank you for using the calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
