import random 

print("Welcome to the Number Guessing Game!")

def guess_number():
    number_to_guess = random.randint(1, 50)  # ✅ Typo fixed
    attempt = 0
    max_attempts = 3

    while attempt < max_attempts:
        try:
            guess = int(input(f"Attempt {attempt + 1}: Guess the number (between 1 and 50): "))
            attempt += 1  # ✅ Increment attempt

            if guess < number_to_guess:
                print("📉 Too low! Try again.")
            elif guess > number_to_guess:
                print("📈 Too high! Try again.")
            else:
                print(f"🏆 Congratulations! You've guessed the number {number_to_guess} correctly!")
                return  # Game ends

        except ValueError:
            print("⚠️ Invalid input! Please enter an integer.")

    print(f"❌ Game Over! The correct number was {number_to_guess}.")

# Run the game
guess_number()
