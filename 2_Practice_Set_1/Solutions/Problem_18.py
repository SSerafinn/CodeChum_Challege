print("=== Problem 18: Number Guessing Game ===")
secret = int(input("Enter secret number (1-50): "))

attempts = 0
max_attempts = 5

while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    # Check if guess is in valid range
    if guess < 1 or guess > 50:
        print("Invalid input! Must be between 1 and 50.")
        attempts -= 1  # Don't count invalid attempts
        continue
    
    if guess == secret:
        print(f"Correct! You guessed in {attempts} attempts.")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")

if attempts == max_attempts and guess != secret:
    print("Game over")