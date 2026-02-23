# PRIME NUMBER CHECKER

# ---------- FUNCTION TO CHECK PRIME ----------
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# ---------- PART 1: SINGLE NUMBER ----------
num = int(input("Enter a number: "))

if is_prime(num):
    print(f"{num} is a PRIME number")
else:
    print(f"{num} is NOT a prime number")


# ---------- PART 2: RANGE OF NUMBERS ----------
start = int(input("\nEnter start range: "))
end = int(input("Enter end range: "))

print("Prime numbers:", end=" ")

first = True
for n in range(start, end + 1):
    if is_prime(n):
        if not first:
            print(", ", end="")
        print(n, end="")
        first = False
