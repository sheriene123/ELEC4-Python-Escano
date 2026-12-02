# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P6
# Date: December 3, 2026

from functools import cache


# Base case: 0! is 1. Recursive call: find (n - 1)! and multiply by n.
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0) is 0 and F(1) is 1. Recursive calls: F(n - 1) and F(n - 2).
# Cache previously calculated terms so each term is computed only once.
@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def read_number():
    while True:
        try:
            number = int(input("Enter a whole number from 0 to 100: "))
            if 0 <= number <= 100:
                return number
        except ValueError:
            pass
        print("Invalid input. Enter a whole number from 0 to 100.")


def main():
    while True:
        print("\n===== Recursion Toolkit =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            number = read_number()
            print(f"Factorial of {number} = {factorial(number)}")
        elif choice == "2":
            number = read_number()
            print(f"Fibonacci({number}) = {fibonacci(number)}")
            print(f"First {number} terms: {[fibonacci(i) for i in range(number)]}")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
