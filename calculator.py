"""
Simple Calculator
Version : 1.0.0
Author  : Danang Siseka

A simple command-line calculator that supports:
- Addition
- Subtraction
- Multiplication
- Division
"""

def display_menu():
    
    print("\n========== SIMPLE CALCULATOR ==========")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")


def get_number(prompt):
    
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def calculate(choice, num1, num2):
    

    if choice == "1":
        return num1 + num2, "+"

    if choice == "2":
        return num1 - num2, "-"

    if choice == "3":
        return num1 * num2, "*"

    if choice == "4":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2, "/"

    return None, None


def main():
    

    print("Welcome to Simple Calculator!")

    while True:
        display_menu()

        choice = input("\nChoose an option (1-5): ")

        if choice == "5":
            print("\nThank you for using Simple Calculator!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid menu selection.")
            continue

        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")

        try:
            result, operator = calculate(choice, num1, num2)

            print("\n========== RESULT ==========")
            print(f"{num1} {operator} {num2} = {result}")

        except ZeroDivisionError as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()