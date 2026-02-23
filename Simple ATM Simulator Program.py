# Simple ATM Simulator

balance = 10000
MIN_BALANCE = 500

while True:
    print("\nATM SIMULATOR")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Current balance: ₹", balance)

    elif choice == 2:
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")
            print("New balance: ₹", balance)
        else:
            print("Invalid deposit amount!")

    elif choice == 3:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif balance - amount < MIN_BALANCE:
            print("Insufficient balance!")
            print("Minimum balance of ₹500 must be maintained.")
        else:
            balance -= amount
            print("Withdrawal successful!")
            print("New balance: ₹", balance)

    elif choice == 4:
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid choice! Please select 1 to 4.")