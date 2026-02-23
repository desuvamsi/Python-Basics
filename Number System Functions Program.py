# Number System Functions Program

def factorial(n):
    if n < 0:
        return "Not defined for negative numbers"
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    if n < 0:
        return "Invalid input"
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def sum_of_digits(n):
    total = 0
    n = abs(n)
    while n > 0:
        total += n % 10
        n //= 10
    return total


def reverse_number(n):
    rev = 0
    num = abs(n)
    while num > 0:
        rev = rev * 10 + num % 10
        num //= 10
    return rev if n >= 0 else -rev


def is_armstrong(n):
    num = abs(n)
    digits = len(str(num))
    total = 0
    temp = num
    while temp > 0:
        total += (temp % 10) ** digits
        temp //= 10
    return total == num


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def is_perfect_number(n):
    if n <= 0:
        return False
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total == n


def math_menu():
    while True:
        print("\n===== NUMBER SYSTEM MENU =====")
        print("1. Factorial")
        print("2. Prime Check")
        print("3. Fibonacci")
        print("4. Sum of Digits")
        print("5. Reverse Number")
        print("6. Armstrong Check")
        print("7. GCD")
        print("8. LCM")
        print("9. Perfect Number Check")
        print("10. Exit")

        choice = input("Enter your choice (1-10): ")

        if choice == "10":
            print("Program exited. Thank you ")
            break

        elif choice == "1":
            n = int(input("Enter a number: "))
            print("Factorial:", factorial(n))

        elif choice == "2":
            n = int(input("Enter a number: "))
            print("Prime:", is_prime(n))

        elif choice == "3":
            n = int(input("Enter n value: "))
            print("Fibonacci number:", fibonacci(n))

        elif choice == "4":
            n = int(input("Enter a number: "))
            print("Sum of digits:", sum_of_digits(n))

        elif choice == "5":
            n = int(input("Enter a number: "))
            print("Reversed number:", reverse_number(n))

        elif choice == "6":
            n = int(input("Enter a number: "))
            print("Armstrong:", is_armstrong(n))

        elif choice == "7":
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("GCD:", gcd(a, b))

        elif choice == "8":
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("LCM:", lcm(a, b))

        elif choice == "9":
            n = int(input("Enter a number: "))
            print("Perfect Number:", is_perfect_number(n))

        else:
            print("Invalid choice! Try again.")


# Main call
math_menu()