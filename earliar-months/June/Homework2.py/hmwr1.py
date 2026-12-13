import random

stats = {"guesses": [], "total_attempts": 0, "found": False}

word_list = ["apple", "banana", "orange", "strawberry","grape", "peach", "pear", "mango","pineapple", "kiwi", "papaya", "dragon fruit"]


secret_word = random.choice(word_list)

while True:
    guessword = input("Guess random word (or type quit): ")

    if guessword == "quit":
        break

    stats["guesses"].append(guessword)
    stats["total_attempts"] += 1

    if guessword == secret_word:
        print("Correct! You guessed the word.")
        stats["found"] = True
        break
    elif len(guessword) > len(secret_word):
        print("Your word guess was too long")
    elif len(guessword) < len(secret_word):
        print("Your word guess was too short")
    else:
        print("Close")

print("--- Your Stats ---")

print("Total attempts:", stats["total_attempts"])
print("Your guesses:", stats["guesses"])
print("Found:", stats["found"])
        