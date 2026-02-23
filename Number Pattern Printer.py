# Number Pattern Printer

print("Choose Pattern:")
print("1. Increasing Numbers")
print("2. Repeated Numbers")
print("3. Reverse Triangle")
print("4. Pyramid Pattern")

choice = int(input("Enter pattern choice (1-4): "))
n = int(input("Enter height: "))

print()  # blank line

# Pattern 1
if choice == 1:
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

# Pattern 2
elif choice == 2:
    for i in range(1, n + 1):
        for j in range(i):
            print(i, end=" ")
        print()

# Pattern 3
elif choice == 3:
    for i in range(n, 0, -1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()

# Pattern 4
elif choice == 4:
    for i in range(1, n + 1):
        # spaces
        print(" " * (n - i), end="")
        # increasing numbers
        for j in range(1, i + 1):
            print(j, end="")
        # decreasing numbers
        for j in range(i - 1, 0, -1):
            print(j, end="")
        print()

else:
    print("Invalid pattern choice!")