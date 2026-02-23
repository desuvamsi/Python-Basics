# Sum and Average Calculator

n = int(input("How many numbers? "))

total = 0
numbers = []

for i in range(1, n + 1):
    num = int(input(f"Enter number {i}: "))
    numbers.append(num)
    total += num

average = total / n

print("\nResults:")
print("Sum:", total)
print("Average:", average)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))