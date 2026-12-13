##1. Piggy Bank: You start with 0 coins in a variable called coins. Use a while loop to add 2 coins at a time, and print how many coins you have each time. Stop when you have 20 or more coins, then print "I'm rich!"
coins = 0 

while coins < 20:  
    coins += 2
    print(f"You have {coins} coins")

print("I'm rich")



#2. Guess My Number: Make a variable secret = 7 and a variable guess = 0. Use a while loop that keeps asking guess = int(input("Guess my number: ")) until the guess equals the secret. When they match, print "You got it!"

