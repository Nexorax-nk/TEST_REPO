def add(a, b):
    """Return the sum of a and b."""
    return a + b

if __name__ == "__main__":
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print(f"Result: {add(a, b)}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")
