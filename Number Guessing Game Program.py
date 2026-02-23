import random

best_score = None   # To store minimum attempts used

while True:
    secret_number = random.randint(1, 100)
    attempts = 7
    used_attempts = 0

    print("\n NUMBER GUESSING GAME ")
    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it.\n")

    while attempts > 0:
        guess = int(input("Enter your guess: "))
        used_attempts += 1
        attempts -= 1

        if guess == secret_number:
            print(f" Congratulations! You guessed the number in {used_attempts} attempts.")

            if best_score is None or used_attempts < best_score:
                best_score = used_attempts
                print(" New BEST SCORE!")

            break

        elif guess < secret_number:
            print("Too LOW ")
        else:
            print("Too HIGH ")

        # BONUS: Close hint (within 5)
        if abs(guess - secret_number) <= 5:
            print(" Hint: You are VERY close!")

        print(f"Attempts remaining: {attempts}\n")

    else:
        print(f"Game Over! The number was: {secret_number}")

    # Show best score
    if best_score is not None:
        print(f" Best Score (minimum attempts): {best_score}")

    # Play again?
    choice = input("\nDo you want to play again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing ")
        break