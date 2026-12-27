# command line calculator


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def power(a, b):
    return a**b


def remainder(a, b):
    if b == 0:
        raise ValueError("Cannot calculate remainder with zero!")
    return a % b


def main():
    print("=" * 35)
    print("       PYTHON CALCULATOR")
    print("=" * 35)

    while True:
        print("\nAvailable Operations:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Remainder")
        print("0. Exit")

        choice = input("\nChoose an operation: ").strip()

        if choice == "0":
            print("Calculator closed")
            break

        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("Invalid operation. Try again.")
            continue

        try:
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))

            if choice == "1":
                result = add(first, second)

            elif choice == "2":
                result = subtract(first, second)

            elif choice == "3":
                result = multiply(first, second)

            elif choice == "4":
                result = divide(first, second)

            elif choice == "5":
                result = power(first, second)

            elif choice == "6":
                result = remainder(first, second)

            # Display the result.
            print(f"\nResult: {result:g}")

        except ValueError as error:

            # Handle invalid numbers and calculation errors.
            print(f"Error: {error}")

        except OverflowError:
            print("Error: The result is too large.")


if __name__ == "__main__":
    main()
