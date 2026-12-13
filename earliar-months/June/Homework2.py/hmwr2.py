import random

stats = {
    "guesses": [],
    "correct": 0,
    "wrong": 0,
    "longest_streak": 0
}

current_streak = 0

while True:
    guess = input("Heads or tails? ").lower()

    if guess == "quit":
        break

    flip = random.choice(["heads", "tails"])

    stats["guesses"].append(guess)

    if guess == flip:
        print(f"Correct! It was {flip}.")
        stats["correct"] += 1

        current_streak += 1

        if current_streak > stats["longest_streak"]:
            stats["longest_streak"] = current_streak
    else:
        print(f"Wrong It was {flip}.")
        stats["wrong"] += 1
        current_streak = 0

print("--- Your Stats ---")
print("Correct:", stats["correct"])
print("Wrong:", stats["wrong"])
print("Longest streak:", stats["longest_streak"])