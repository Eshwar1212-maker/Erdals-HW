Secretword = "apple"

display = ["_"] * len(Secretword)

while "_" in display:
    print(" ".join(display))

    letter = input("Guess a letter: ")

    found = False

    for i in range(len(Secretword)):
        if Secretword[i] == letter:
            display[i] = letter
            found = True

    if not found:
        print("Not in word")

print(" ".join(display))

#step 5 — Loop through the word using for i in range(len(word)). If word[i] matches the guess, set display[i] to that letter.

#Step 6 — If the guess wasn't found anywhere in the word, print "Not in the word."

#Step 7 — Print display again to show the updated board.
