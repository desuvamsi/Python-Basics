# Movie Ticket Pricing System

# Inputs
age = int(input("Enter age: "))
day = input("Enter day of week: ").lower()
tickets = int(input("Enter number of tickets: "))

# Determine base price per ticket based on age
if age < 3:
    base_price = 0
    category = "Free"
elif 3 <= age <= 12:
    base_price = 150
    category = "Child"
elif 13 <= age <= 59:
    base_price = 300
    category = "Adult"
else:
    base_price = 200
    category = "Senior"

# Calculate total base amount
base_total = base_price * tickets

# Day-based discount
if day in ["friday", "saturday", "sunday"]:
    discount = base_total * 0.20
else:
    discount = 0

# Final calculations
price_after_discount = base_total - discount

# Display results
print("\n=== TICKET BILL ===")
print("Category:", category)
print("Base price per ticket: ₹", base_price)
print("Number of tickets:", tickets)
print("Base amount: ₹", base_total)
print("Discount: ₹", round(discount, 2))
print("Price after discount: ₹", round(price_after_discount, 2))
print("Total amount to pay: ₹", round(price_after_discount, 2))