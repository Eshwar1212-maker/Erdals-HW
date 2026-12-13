import random

secret_number = random.randint(1, 100)

attempts = 0
max_attempts = 7
score = 700

print("guess the secret number from 0 to 100 You have 7 attempts")

while attempts < max_attempts:
    guess = int(input(f"Attempt {attempts + 1}: "))

    if guess == secret_number:
        print("correct")
        print("--- results ---")
        print("Score:", score)
        break

    elif guess < secret_number:
        attempts += 1
        score -= 100
        print(f"Too low! {max_attempts - attempts} attempts left.")

    else:
        attempts += 1
        score -= 100
        print(f"Too high! {max_attempts - attempts} attempts left.")

if attempts == max_attempts and guess != secret_number:
    print(f"Out of attempts The number was {secret_number}.")
    print("--- Results ---")
    print("Score: 0")