# Palindrome Checker Program

value = input("Enter word/number: ")

original = value
lower_value = value.lower()      # ignore case
reversed_value = lower_value[::-1]

print("\nOriginal :", original)
print("Reversed :", original[::-1])

if lower_value == reversed_value:
    print("Result  : PALINDROME")
else:
    print("Result  : NOT a Palindrome")